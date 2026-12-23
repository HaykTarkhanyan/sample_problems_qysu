"""Two lines that never meet: the distance between skew lines (script: linear_algebra/skew_lines/PLAN.md, version 2).
Narration: narration/skew_lines.hy.json (24 beats); drawing layer and camera: skew_lines_stage.py.

The false crossing and the question; the lines in coordinates; why they do not meet and are not parallel; three segments
(card); the shortest one is perpendicular to both lines; nothing is shorter than the gap of the shadows, and one level
segment reaches it; any two skew lines (the part along n never changes); the formula; when the lines meet; from which
side the distance is seen; takeaway; a task (card); a question for the comments.

Steps (from animations/, Python of the main checkout, every run through tools/non_essential/with_lock.py):
    tools/non_essential/check_anchors.py scenes/skew_lines_narrated.py narration/skew_lines.hy.json
    tools/non_essential/draft_narration.py narration/skew_lines.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/skew_lines_narrated.py SkewLinesNarrated
    NARRATION_DRAFT=1 SKEW_FROM=lift SKEW_TO=stop tools/render_check.py scenes/skew_lines_narrated.py SkewLinesNarrated
The whole video is rendered on Google Cloud (cloud/README.md); about 9.5 min of video.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, TAU, UP, Arc, ArcBetweenPoints, Circle, Create, FadeIn, FadeOut, Line, ReplacementTransform,
    RoundedRectangle, Transform, ValueTracker, VGroup, linear, squish_rate_func, there_and_back,
)

from _discrete import pause_icon, tex_parts  # noqa: E402
from skew_lines_stage import (  # noqa: E402
    BG, BLUE, FLOOR_BAND, INK, MUTED, ORANGE, RED, SHADOW, SHEET, TOP, Film, LiveNumber, Stage, Track, _rgb, fit, label,
    smooth, tex, unit,
)

# ---------------------------------------------------------------- the words on the screen (PLAN.md, W1 to W26)
TITLE = ("Խաչվող", "ուղիղների հեռավորությունը")                      # W3
W = {
    "front": "Դիմացից՝ կարծես հատվում են",                           # W1
    "above": "Վերևից՝ կարծես զուգահեռ են",                           # W2
    "no_y": "դիմացից y-ը չի երևում",                                 # W4
    "no_z": "վերևից z-ը չի երևում",                                  # W5
    "no_meet": "չեն հատվում",                                        # W6
    "no_parallel": "զուգահեռ չեն",                                   # W7
    "distance": "ուղիղների հեռավորությունը",                         # W8
    "why": "Ինչո՞ւ ավելի կարճը չկա",                                  # W9
    "hypotenuse": "ներքնաձիգ", "leg": "էջ",                          # W10, W11
    "both": "ուղղահայաց երկու ուղղին էլ",                            # W12
    "seg_shadow": ("հատվածը ստվերից", "կարճ չէ"),                    # W13
    "shadow_gap": ("ստվերը զուգահեռների", "հեռավորությունից", "կարճ չէ"),       # W14
    "level": "1. հորիզոնական է",                                     # W15
    "square": "2. ստվերն ուղղահայաց է",                              # W16
    "projection": ("ուղղահայաց պրոյեկցիա", "(առանց հեռանկարի)"),     # W17
    "credit": ("Վարժություն E.2.13 (մաս 2)՝ Վ. Միքայելյանի", "գծային հանրահաշվի դասախոսություններից, էջ 37"),      # W18
    # W26, the end card: it names the main example, so that the closing question is not taken for his
    "credit_end": ("Տեսանյութի հիմնական օրինակը՝ Վ. Միքայելյանի", "գծային հանրահաշվի դասախոսություններից (վարժություն E.2.13)"),
    "your_turn": "Ձեր հերթն է",                                      # W19
    "find_view": ("1. գտեք դիտման", "մի ուղղություն"),               # W20
    "compute": ("2. հաշվեք", "հեռավորությունը"),                     # W21
    "home": "Մի հարց տանը մտածելու համար",                           # W22
    "comments": "Պատասխանը գրեք մեկնաբանություններում",              # W23
    "end_1": "1. հաշվեք հեռավորությունը",                            # W21
    "end_2": "2. գտեք ուղղություն, որով այն երևում է",               # W24
    "any": "Ցանկացած երկու խաչվող ուղիղ", "ours": "Մեր օրինակը",      # W25, which lines are on the screen
    "segment": "հատված", "shadow": "ստվեր",
}
PAUSE = "Դադար տվեք և մտածեք"                                        # A98
QUESTION = "Ո՞ր հատվածն է ամենակարճը"
OPTIONS = (("ծայրերը դիմացից", "համընկնում էին"), ("A կետից՝ ուղղահայաց", "նարնջագույնին"),
           ("C կետից", "դեպի կապույտ ուղիղը"))
TAKEAWAY = ("Մեկ կողմից երևացող հատումը կարող է խաբուսիկ լինել", "Ամենակարճ հատվածն ուղղահայաց է երկու ուղղին էլ",
            ("Երբ զուգահեռ են երևում,", "միջև եղած հեռավորությունն իսկականն է"))

# ---------------------------------------------------------------- geometry (numbers: linear_algebra/skew_lines/check_numbers.py)
A, B, C, D = (np.array(v, float) for v in ((1, 3, 1), (2, 4, 3), (0, -1, -4), (2, 1, 2)))
D1, D2 = B - A, D - C
UPZ = np.array([0, 0, 1.0])


def blue(t):
    return A + t * D1


def orange(r):
    return C + r * D2


P1, P2, M = blue(2), orange(1.5), blue(-2.5)
MID = (P1 + P2) / 2
K = np.array([20, 9, 16]) / 11
N1 = np.cross(D1, D2)                                                # (2, -2, 0)
assert np.allclose(P1, [3, 5, 5]) and np.allclose(P2, [3, 2, 5]) and np.isclose((K - A) @ D2, 0)
assert np.isclose((M - C) @ D1, 0) and np.isclose((M - C) @ D2, 0) and np.isclose(np.linalg.norm(M - C), 3 / np.sqrt(2))


def level(z):
    """The horizontal segment between our lines at the height z: its blue and its orange end."""
    return blue((z - 1) / 2), orange((z + 4) / 6)


# "any two skew lines": horizontal lines in two horizontal planes, the common perpendicular stands at FOOT
TH = np.radians(-200)
RIGHT_G, AWAY_G = np.array([-np.sin(TH), np.cos(TH), 0]), np.array([-np.cos(TH), -np.sin(TH), 0])
FOOT, HIGH = np.array([2.2, 2.6, -0.5]), 3.0
DB, DO = -unit(RIGHT_G + 0.16 * AWAY_G), unit(0.42 * RIGHT_G + AWAY_G)
PART_A, PART_B = 2.9, 2.3                                            # the joining vector is PART_A d1 + PART_B d2 + HIGH up
SHEET_1, SHEET_2 = 4.5 * unit(RIGHT_G - 0.28 * AWAY_G), 3.1 * unit(0.5 * RIGHT_G + AWAY_G)      # half sides of the planes
SHEET_AT = [-SHEET_1 - SHEET_2, SHEET_1 - SHEET_2, SHEET_1 + SHEET_2, SHEET_2 - SHEET_1]

# the task and the closing question
Q1, U, Q2, V = (np.array(v, float) for v in ((9, -2, 0), (4, -3, 1), (0, -7, 2), (-2, 9, 2)))
S1, S2, NORMAL = Q1 - 2 * U, Q2 + V, np.array([-3.0, -2, 6])
assert np.allclose(S2 - S1, NORMAL) and np.isclose(NORMAL @ U, 0) and np.isclose(NORMAL @ V, 0)
R1, U2, R2, V2 = (np.array(v, float) for v in ((-3, 6, 3), (4, -3, 2), (4, -1, -7), (8, -3, 3)))

# ---------------------------------------------------------------- views (phi, theta as in _la3d.View)
LEFT_PIC = dict(phi=62, theta=-196, zoom=0.56, look=(1.3, 1.9, 0.3), at=(-2.6, 0.1), right=2.0, low=-3.6, top=3.3)
EQUAL = dict(phi=55, theta=-297, zoom=0.98, persp=0.0, look=(1.22, 1.72, 0.74), at=(-3.6, 0.25), right=0.2, low=-3.6)
FACE_1 = dict(phi=54.7356, theta=-135, zoom=0.74, persp=0.0, look=tuple(M), at=(-1.3, -1.75), right=7.05, low=-3.6)
FACE_2 = dict(phi=67.6, theta=-164.05, zoom=0.74, look=tuple((A + K + C) / 3), at=(-0.7, 0.2))
PANEL = 2.45                                                         # left edge of the formulas


# ---------------------------------------------------------------- small flat things

def words(rows, size=26, color=INK, buff=0.12):
    """One or more rows of Armenian words, left aligned."""
    rows = (rows,) if isinstance(rows, str) else rows
    return VGroup(*[label(r, size, color) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def put(mob, x, y, width=4.35):
    """Left end at x, middle at y, never wider than `width`."""
    fit(mob, width)
    return mob.move_to([x + mob.width / 2, y, 0])


def check_mark(size=38):
    return tex(r"\checkmark", size, INK)


def cross_mark(size=0.17):
    return VGroup(Line([-size, -size, 0], [size, size, 0]), Line([-size, size, 0], [size, -size, 0])).set_stroke(RED, 5)


def done(text, size=28):
    return VGroup(check_mark(), label(text, size)).arrange(RIGHT, buff=0.2)


def pulse(*mobs, s=1.16):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def plate(digit, color=INK):
    return VGroup(Circle(radius=0.23, color=color, stroke_width=3).set_fill(BG, opacity=1), tex(digit, 32, color))


def eye(width=0.72):
    """The sign for a direction of view."""
    a, b = np.array([-width / 2, 0, 0]), np.array([width / 2, 0, 0])
    lids = VGroup(ArcBetweenPoints(a, b, angle=-TAU / 4.2), ArcBetweenPoints(a, b, angle=TAU / 4.2)).set_stroke(INK, 4)
    return VGroup(lids, Circle(radius=0.12, stroke_width=0).set_fill(INK, opacity=1))


def box(w, h, color=MUTED):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2.5)


class SkewLinesNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "skew_lines"
    BEATS = ("hook", "data", "front", "skew", "parallel", "distance", "ask", "answer", "slide", "triangle", "shadow", "gap",
             "lift", "stop", "system", "general", "formula", "zero", "any", "takeaway", "task_ask", "task_view",
             "task_answer", "question")

    def construct(self):
        self.build()
        self.run_beats()
        self.wait(3.0)

    # ---------- what the picture is made of

    def build(self):
        self.panel, self.which = [], None
        self.conf = Track(self, 0.0)                                # which pair of lines is shown (see `line_now`)
        self.drop = Track(self, 0.0)                                 # `zero`: 1 = the upper line has come down
        self.height = Track(self, 2.7)                               # `hook`: the lines are drawn up to here
        self.s = s = Stage(self, phi=90, theta=-90, zoom=0.80, look=tuple(MID), at=(0, 1.15), low=-2.25)
        self.b, self.o = s.pair(lambda: self.line_now(0), lambda: self.line_now(1))
        s.reach = self.height
        s.halo.set_value(0.0)
        self.axes3 = s.gizmo().now()

        # the two marked points of the false crossing
        self.t_cross, self.apart, self.bump = 1e9, ValueTracker(0.0), ValueTracker(0.0)
        self.marks = s._add(self.draw_marks, TOP)
        self.link = s.seg(P1, P2, INK, 3.6, dashes=9)
        self.three = s.tag(tex("3", 48), MID, s.beside(P1, P2))

        # points and vectors of the example
        pts = {"A": (A, BLUE), "B": (B, BLUE), "C": (C, ORANGE), "D": (D, ORANGE), "M": (M, BLUE)}
        self.pt = {k: s.dot(p, c, 0.075, glow=0.5) for k, (p, c) in pts.items()}
        self.name = {k: s.tag(tex(k, 36, c), p, self.outside(p, c)) for k, (p, c) in pts.items()}

        # the shortest segment
        self.mc = s.seg(M, C, INK, 6.5, glow=1.0)
        self.square_m = s.right_angle(M, D1, C - M, 0.42)
        self.square_c = s.right_angle(C, D2, M - C, 0.42)

    def outside(self, p, color, gap=0.36, stage=None):
        """Offset for the name of a point of our lines: on the side away from the other line, from wherever one looks."""
        def off():
            s = stage or self.s
            other = level(p[2])[1 if color == BLUE else 0]
            return gap * float(np.tanh((s.at(p)[0] - s.at(other)[0]) / 0.12)), 0.06
        return off

    def line_now(self, i):
        """Line i (0 blue, 1 orange) as (point, direction, from, to) for the present value of `conf`: 0 our lines, 1 and 2
        two other positions, 3 the general picture, then 4 = ours, 5 = general, 6 = ours."""
        ours = ((A, D1, -7.0, 7.2), (C, D2, -1.6, 4.8))[i]
        # directions chosen so that on the way the lines stay at least 1.8 apart, are never seen from the end and turn slowly
        # on the screen (at most about 45 degrees a second in `general`)
        general = ((FOOT, DB, -20.0, 20.0), (FOOT + HIGH * (1 - self.drop()) * UPZ, -DO, -20.0, 20.0))[i]
        first = ((np.array([1.5, 2.5, 0.0]), np.array([0.9, 1.3, 0.3]), -24.0, 24.0),
                 (np.array([3.0, 1.5, 0.5]), np.array([0.4, 0.8, 1.4]), -24.0, 24.0))[i]
        second = ((np.array([2.0, 2.2, -0.6]), np.array([-0.5, 1.5, -0.2]), -24.0, 24.0),
                  (np.array([2.8, 2.6, 1.8]), np.array([-1.0, 1.0, 0.7]), -24.0, 24.0))[i]
        row = (ours, first, second, general, ours, general, ours)
        x = self.conf()
        k = min(int(x), len(row) - 2)
        f = x - k
        if f < 1e-9:
            return row[k]
        flat = [np.array([*r[0], *r[1], r[2], r[3]]) for r in row]
        slope = [(flat[1] - flat[0]), (flat[2] - flat[0]) / 2, (flat[3] - flat[1]) / 2, flat[3] - flat[2]]
        p, q = flat[k], flat[k + 1]
        v = (1 - f) * p + f * q
        if k < 3:                                                    # through the other positions without a corner
            v += f * (1 - f) * ((1 - f) * (slope[k] - (q - p)) - f * (slope[k + 1] - (q - p)))
        return v[:3], v[3:6], v[6], v[7]

    def draw_marks(self, a, _):
        x = self.renderer.time - self.t_cross
        if x < 0:
            return []
        s, on = self.s, smooth(x / 0.35)
        split = self.apart.get_value()
        glow = (0.92 + 0.9 * np.exp(-2.2 * x) + 0.12 * np.sin(2 * np.pi * x / 1.8) * smooth(x - 1) * (1 - split)
                + 0.9 * self.bump.get_value())
        order = ((P1, BLUE), (P2, ORANGE)) if N1 @ s.view.rot()[2] >= 0 else ((P2, ORANGE), (P1, BLUE))
        out = []
        for q, col in order:
            rgb = (1 - split) * np.array(_rgb(INK)) + split * np.array(_rgb(col))
            out += s.spark(q, tuple(rgb), on * a, r=0.085, glow=glow)
        return out

    # ---------- helpers

    def rows(self, *mobs):
        """Remember what stands in the panel, to clear it later."""
        self.panel += mobs
        return [FadeIn(m, shift=UP * 0.08) for m in mobs]

    def clear_panel(self, *keep):
        out = [FadeOut(m) for m in self.panel if m not in keep]
        self.panel = [m for m in self.panel if m in keep]
        return out

    def case(self, key):
        """The quiet label at the top right from `general` to `any`: "any" two skew lines, "ours" or None. In `general` it
        comes when the letters and the axes go; later the old text goes before the lines change and the new one comes when
        they have arrived."""
        out = [FadeOut(self.which)] if self.which is not None else []
        self.which = None
        if key is not None:
            self.which = label(W[key], 22, MUTED)
            self.which.move_to([6.75 - self.which.width / 2, 3.62, 0])
            out.append(FadeIn(self.which))
        return out

    def names(self, *keys, show=True):
        return [f() for k in keys for f in ((self.pt[k].show, self.name[k].show) if show else
                                            (self.pt[k].hide, self.name[k].hide))]

    def lit(self, v):
        return [g.lit.animate.set_value(v) for g in (self.b, self.o)]

    def both(self, **kw):
        return self.b.to(**kw) + self.o.to(**kw)

    # ================================================================ the hook

    def b_hook(self):
        self.beat("hook")
        s = self.s
        meet = self.cue("թվում է, թե դրանք հատվում են")
        self.height.go(P1[2], meet, speed=1.3, start=0.8)            # already moving in the first frame
        self.height.go(13.5, 2.6, delay=meet)
        heads = s._add(self.draw_heads, TOP).now()
        self.until_phrase("Նայեք այս երկու ուղղին")
        self.until_phrase("թվում է, թե դրանք հատվում են")
        self.t_cross = self.renderer.time
        self.marks.now()
        self.moving(self.t_cross, self.t_cross + 9)
        s.flash(MID)
        self.wait(0.5)
        self.play(*self.subtitle(W["front"]), run_time=0.7)

        self.until_phrase("դանդաղ պտտվենք")
        # the lines look parallel for a moment at theta = -135 whichever way one goes round: pass there at full speed
        s.fly(6.0, theta=-196, persp=0.022, drift=dict(theta=-1.0))
        s.fly(4.6, phi=62, zoom=0.60, at=(-0.3, 1.9), low=-3.6, drift=dict(phi=-0.5))
        self.play(*self.subtitle(None), run_time=0.6)
        self.play(self.link.show(), self.apart.animate.set_value(1.0), run_time=1.4)
        s.reach = None
        heads.op.set_value(0.0)
        self.until_phrase("երկու տարբեր կետ")
        self.play(self.bump.animate(rate_func=there_and_back).set_value(1.0), run_time=1.6)
        self.until_phrase("հեռավորությունը երեք է")
        self.play(self.three.show(), run_time=0.8)

        self.until_phrase("վերևից")
        s.fly(5.2, phi=0, theta=-225, zoom=1.05, persp=0.0, at=(-2.3, 0.55), top=2.75)
        s.fly(1.6, delay=0.6, low=-2.25)
        self.until_phrase("զուգահեռ են թվում")
        self.play(*self.subtitle(W["above"]), run_time=0.8)
        self.until_phrase("կոչվում են խաչվող")
        head = VGroup(*[label(t, 40) for t in TITLE]).arrange(RIGHT, buff=0.22).move_to([0, 3.15, 0])
        head[1].align_to(head[0], UP)
        self.head = head
        self.play(*self.subtitle(None), FadeIn(head, shift=UP * 0.1), run_time=0.8)
        self.play(*pulse(head[0], s=1.12), run_time=0.9)
        self.until_phrase("ամենակարճ հատվածը")
        qt, qr = ValueTracker(-0.6), ValueTracker(1.1)
        ask = s.seg(lambda: blue(qt.get_value()), lambda: orange(qr.get_value()), INK, 5, glow=0.6)
        mark = s.tag(tex("?", 56), lambda: (blue(qt.get_value()) + orange(qr.get_value())) / 2,
                     s.beside(lambda: blue(qt.get_value()), lambda: orange(qr.get_value()), 0.45))
        self.play(ask.to(0.8), mark.show(), self.link.to(0.4), self.three.to(0.4), run_time=0.5)
        self.play(qt.animate.set_value(-1.6), qr.animate.set_value(0.75), run_time=1.2)
        self.until_phrase("ո՞ր կողմից")
        look, turn = eye(), ValueTracker(0.0)
        look.add_updater(lambda m: m.move_to([5.6 * np.cos(2.6 + turn.get_value()), 0.3 + 2.0 * np.sin(2.6 + turn.get_value()), 0]))
        look.update()
        self.play(FadeIn(look), qt.animate.set_value(0.4), qr.animate.set_value(0.25), run_time=0.6)
        self.play(turn.animate(rate_func=smooth_rate).set_value(-TAU), qt.animate.set_value(-0.4), qr.animate.set_value(1.0),
                  run_time=2.9)
        self.play(FadeOut(look), ask.hide(), mark.hide(), run_time=0.5)
        self.finish_beat()

    def draw_heads(self, a, _):
        """The bright ends of the lines while they are being drawn."""
        z, s, out = self.height(), self.s, []
        for f, d in ((A, D1), (C, D2)):
            q = f + d * (z - f[2]) / d[2]
            v = float(s.fade(s.at(q)[None, :2])[0])
            if v > 0.03:
                out += s.spark(q, INK, 0.9 * v * a, r=0.045 * (0.3 + 0.7 * v), glow=0.8)
        return out

    # ================================================================ the lines in coordinates

    def b_data(self):
        self.beat("data")
        s = self.s
        s.fly(3.6, **{**LEFT_PIC, "persp": 0.02}, drift=dict(theta=-0.8))          # a slow drift: it shows the depth
        small = VGroup(*[label(t, 22, MUTED) for t in TITLE]).arrange(RIGHT, buff=0.12)
        small[1].align_to(small[0], UP)
        small.move_to([-6.75 + small.width / 2, 3.62, 0])
        self.play(self.marks.hide(), self.link.hide(), self.three.hide(), Transform(self.head, small), run_time=1.4)
        self.until_phrase("Կապույտն անցնում է")
        r1 = put(VGroup(tex("A=(1,3,1)", 36, BLUE), tex("B=(2,4,3)", 36, BLUE)).arrange(RIGHT, buff=0.35), PANEL, 2.75)
        credit = words(W["credit"], 22, MUTED, buff=0.1)
        credit.move_to([6.75 - credit.width / 2, 3.5, 0])
        self.play(*self.names("A", "B"), *self.rows(r1), FadeIn(credit), run_time=0.8)
        self.until_phrase("մեկ, մեկ, երկուսն է")
        self.v1 = s.arrow(A, B, BLUE, 8, tip=0.3)
        r2 = put(tex("d_1=(1,1,2)", 36, BLUE), PANEL, 2.15)
        self.play(self.v1.grow(), *self.rows(r2), run_time=0.9)
        self.until_phrase("Ա կետին")
        t, r = ValueTracker(0.0), ValueTracker(0.0)
        run1 = s.dot(lambda: blue(t.get_value()), BLUE, 0.1, glow=1.0)
        run2 = s.dot(lambda: orange(r.get_value()), ORANGE, 0.1, glow=1.0)
        f1 = put(tex("A+t\\,d_1", 36, BLUE), PANEL, 1.55)
        e1 = put(tex_parts(["=", "(1+t,\\ 3+t,\\ 1+2t)"], 36, BLUE), PANEL + 0.25, 0.95, 4.1)
        self.play(run1.show(), *self.rows(f1), run_time=0.5)
        self.play(t.animate.set_value(2.0), run_time=1.3)
        self.play(t.animate.set_value(1.5), *self.rows(e1), run_time=0.8)
        self.until_phrase("Նարնջագույնն անցնում է")
        r3 = put(VGroup(tex("C=(0,-1,-4)", 36, ORANGE), tex("D=(2,1,2)", 36, ORANGE)).arrange(RIGHT, buff=0.35), PANEL, 0.05)
        self.play(*self.names("C", "D"), *self.rows(r3), run1.hide(), run_time=0.8)
        self.until_phrase("երկու, երկու, վեցն է")
        self.v2 = s.arrow(C, D, ORANGE, 8, tip=0.3)
        r4 = put(tex("d_2=(2,2,6)", 36, ORANGE), PANEL, -0.55)
        self.play(self.v2.grow(), *self.rows(r4), run_time=0.9)
        self.until_phrase("Ցե կետին")
        f2 = put(tex("C+r\\,d_2", 36, ORANGE), PANEL, -1.15)
        e2 = put(tex_parts(["=", "(2r,\\ -1+2r,\\ -4+6r)"], 36, ORANGE), PANEL + 0.25, -1.75, 4.1)
        self.play(run2.show(), *self.rows(f2), run_time=0.5)
        self.play(r.animate.set_value(1.5), run_time=1.1)
        self.play(*self.rows(e2), run_time=0.7)
        self.finish_beat()
        self.credit, self.run2, self.e1, self.e2 = credit, run2, e1, e2

    # ================================================================ why they seemed to meet

    def b_front(self):
        self.beat("front")
        s = self.s
        self.until_phrase("Ինչո՞ւ էր դիմացից")
        s.fly(3.6, phi=90, theta=-90, zoom=0.62, persp=0.0, look=tuple(MID), at=(-2.6, 0.75), low=-2.25)
        self.apart.set_value(0.0)
        self.play(*self.clear_panel(self.e1, self.e2), self.v1.hide(), self.v2.hide(), self.run2.hide(), FadeOut(self.credit),
                  *self.names("A", "B", "C", "D", show=False), run_time=0.8)
        f1 = put(tex("(1+t,\\ 3+t,\\ 1+2t)", 36, BLUE), PANEL, 2.6)
        f2 = put(tex("(2r,\\ -1+2r,\\ -4+6r)", 36, ORANGE), PANEL, 1.9)
        self.panel = [f1, f2]
        self.play(FadeOut(self.e1[0]), FadeOut(self.e2[0]), ReplacementTransform(self.e1[1], f1),
                  ReplacementTransform(self.e2[1], f2), self.marks.show(), run_time=1.0)
        self.remove(self.e1, self.e2)
        self.until_phrase("իգրեկ կոորդինատը չի երևում")
        self.play(*self.subtitle(W["no_y"]), run_time=0.7)
        self.play(s.swell.animate(rate_func=there_and_back).set_value(1.0), run_time=1.2)
        self.until_phrase("Երբ տեն երկու է")
        g1 = put(tex_parts([r"t=2:\ \ (", "3", ",\\ ", "5", ",\\ ", "5", ")"], 42, BLUE), PANEL, 0.75)
        self.play(*self.rows(g1), self.bump.animate(rate_func=there_and_back).set_value(0.6), run_time=0.9)
        self.until_phrase("Երբ էռը մեկուկես է")
        g2 = put(tex_parts([r"r=\tfrac32:\ \ (", "3", ",\\ ", "2", ",\\ ", "5", ")"], 42, ORANGE), PANEL, 0.0)
        g2.shift(RIGHT * (g1[1].get_x() - g2[1].get_x()))
        self.play(*self.rows(g2), self.bump.animate(rate_func=there_and_back).set_value(0.6), run_time=0.9)
        self.until_phrase("Տարբերվում են միայն իգրեկները")
        s.fly(3.2, phi=80, theta=-113, low=-3.6)
        diff = put(tex("5-2=3", 42), g1[3].get_x() - 0.2, -0.95)
        dim = [g[i].animate.set_opacity(0.35) for g in (g1, g2) for i in (1, 5)]
        self.play(*self.subtitle(None), *dim, *pulse(g1[3], g2[3], s=1.3), self.link.show(),
                  self.apart.animate.set_value(1.0), run_time=1.1)
        self.play(*self.rows(diff), run_time=0.8)
        self.wait(0.4)
        self.play(self.three.show(), run_time=0.7)
        self.finish_beat()

    # ================================================================ no common point

    def b_skew(self):
        self.beat("skew")
        s = self.s
        s.fly(4.0, phi=0, theta=-90, zoom=0.80, look=(1.3, 1.2, 0), at=(-2.5, 0.45))
        s.fly(0.8, low=-2.25)                                        # room for the caption first
        # the axes of the floor, so that the two equations can be read off
        on = lambda x, y: np.array([x, y, s.floor])
        axes = [s.seg(p, q, MUTED, 3.0, band=FLOOR_BAND, vignette=True, soft=True) for p, q in
                ((on(-3.2, 0), on(6.5, 0)), (on(0, -3.2), on(0, 5.5)))]
        axes += [s.tag(tex("x", 34, MUTED), on(4.6, 0), (0, -0.26)), s.tag(tex("y", 34, MUTED), on(0, 4.0), (-0.26, 0))]
        self.until_phrase("վերևից չի երևում զետը")
        self.play(*self.clear_panel(), self.marks.hide(), self.link.hide(), self.three.hide(), *self.subtitle(W["no_z"]),
                  s.swell.animate(rate_func=there_and_back).set_value(1.0), run_time=1.0)
        self.until_phrase("ստվերները հատակին")
        self.play(*self.both(op=0.0), *self.lit(1.0), run_time=1.0)
        self.play(*[a.show() for a in axes], run_time=0.8)
        x = ValueTracker(0.0)
        for col, c, line, y in ((BLUE, 2, "y=x+2", 1.7), (ORANGE, -1, "y=x-1", 0.8)):
            if col == BLUE:
                self.until_phrase("մեծ է երկուսով")
            else:
                self.until_phrase("փոքր է մեկով")
            x.set_value(0.0)
            dot = s.dot(lambda c=c: on(x.get_value(), x.get_value() + c), col, 0.1, glow=1.0)
            start = s.dot(on(0, c), col, 0.06, glow=0.3)             # where the shadow meets the y axis
            number = s.tag(tex(str(c), 36, col), on(0, c), (0.26, -0.24) if c > 0 else (0.42, -0.12))
            eq = put(tex(line, 52, col), PANEL, y)
            self.play(dot.show(), start.show(), number.show(), *self.rows(eq), run_time=0.5)
            self.play(x.animate.set_value(1.7 if c > 0 else 3.2), run_time=1.6)
            self.play(dot.hide(), run_time=0.3)
            axes += [start, number]
        self.until_phrase("ընդհանուր կետ չունեն")
        self.play(*pulse(*self.panel, s=1.1), *self.rows(put(done(W["no_meet"], 30), PANEL, -0.4)), run_time=1.0)
        self.wait(max(0.2, self._beat_end - self.renderer.time - 1.2))
        s.fly(4.4, phi=62, theta=-196, zoom=0.78, look=(1.2, 0.6, -1.0), at=(-2.5, 0.0), low=-3.6, drift=dict(theta=-0.7))
        self.play(*[a.hide() for a in axes], run_time=0.6)
        self.finish_beat()

    # ================================================================ not parallel

    def b_parallel(self):
        self.beat("parallel")
        s = self.s
        self.play(*self.clear_panel(), *self.subtitle(None), *self.lit(0.0), *self.both(op=0.22, sail=0.0), run_time=0.6)
        k = ValueTracker(1.0)
        v1 = s.arrow(C, lambda: C + k.get_value() * D1, BLUE, 8, tip=0.3)
        v2 = s.arrow(C, D, ORANGE, 8, tip=0.3)
        self.until_phrase("ուղիղները զուգահեռ են")
        d1 = put(tex_parts(["d_1=(", "1", ",\\ ", "1", ",\\ ", "2", ")"], 40, BLUE), PANEL, 2.6)
        d2 = put(tex_parts(["d_2=(", "2", ",\\ ", "2", ",\\ ", "6", ")"], 40, ORANGE), PANEL, 1.9)
        self.play(v1.grow(), v2.grow(), *self.rows(d1, d2), run_time=1.0)
        self.until_phrase("մի ուղղորդ վեկտորը պետք է")
        self.play(v2.op.animate(rate_func=there_and_back).set_value(0.4), *pulse(d2, s=1.08), run_time=0.9)
        self.until_phrase("մյուսը մի թվով")
        self.play(v1.op.animate(rate_func=there_and_back).set_value(0.4), *pulse(d1, s=1.08), run_time=0.9)
        self.until_phrase("բազմապատկելով")
        e0 = put(tex_parts(["d_2", "=k\\,", "d_1"], 42), PANEL, 0.95)
        e0[0].set_color(ORANGE)
        e0[2].set_color(BLUE)
        self.play(*self.rows(e0), run_time=0.8)
        self.until_phrase("Առաջին կոորդինատները")
        e1 = put(tex_parts(["2", "=k\\cdot", "1"], 42), PANEL, 0.2)
        e1[0].set_color(ORANGE)
        e1[2].set_color(BLUE)
        s.fly(12.0, theta=s.view.get("theta") - 3.0)                 # the drift goes on to the end of the beat
        self.play(*pulse(d1[1], d2[1], s=1.5), *self.rows(e1), run_time=1.1)
        self.until_phrase("միայն երկուսը")
        e2 = put(tex("k=2", 42), PANEL, -0.55)
        self.play(*self.rows(e2), k.animate.set_value(2.0), run_time=1.3)
        self.until_phrase("երրորդ կոորդինատը կլիներ չորս")
        e3 = put(tex_parts(["2\\cdot 2", "=4\\neq", "6"], 42), PANEL, -1.3)
        e3[0].set_color(BLUE)
        e3[2].set_color(ORANGE)
        gap = s.seg(C + 2 * D1, D, INK, 3.4, dashes=5)
        self.play(*pulse(d1[5], d2[5], s=1.5), *self.rows(e3), gap.show(), run_time=1.1)
        self.until_phrase("այն վեց է")
        self.play(*pulse(d2[5], e3[2], s=1.4), gap.op.animate(rate_func=there_and_back).set_value(0.3), run_time=0.9)
        self.until_phrase("միայն ստվերները")
        self.play(*self.lit(1.0), *self.rows(put(done(W["no_parallel"], 30), PANEL, -2.15)), run_time=0.9)
        self.finish_beat()
        self.gone = [v1, v2, gap]

    # ================================================================ what the distance is

    def b_distance(self):
        self.beat("distance")
        s = self.s
        s.fly(3.6, phi=60, theta=-196, zoom=0.60, persp=0.02, look=(1.6, 2.1, 0.3), at=(-1.7, 0.1), right=7.05,
              drift=dict(theta=-0.7))
        self.play(*self.clear_panel(), *[g.hide() for g in self.gone], *self.lit(0.0), *self.both(op=1.0, sail=1.0),
                  run_time=1.0)
        run = ValueTracker(0.0)                                      # both ends run along the lines
        way = lambda q: (-0.1 + 2.0 * np.sin(2.6 * q + 0.57), 0.72 + 0.66 * np.sin(4.1 * q - 0.59))
        end1, end2 = lambda: blue(way(run.get_value())[0]), lambda: orange(way(run.get_value())[1])
        d1, d2 = s.dot(end1, BLUE, 0.09, glow=0.8), s.dot(end2, ORANGE, 0.09, glow=0.8)
        join = s.seg(end1, end2, INK, 5.5, glow=0.7)
        self.until_phrase("կապույտ ուղղի վրա")
        self.play(d1.show(), run_time=0.6)
        self.until_phrase("միացնենք դրանք հատվածով")
        self.play(d2.show(), join.grow(), run_time=0.9)
        self.until_phrase("անվերջ շատ են")
        stops = np.linspace(0.0, 1.55, 13)[:-1]
        copies = s._add(lambda a, _: [m for q in stops for m in s.stroke(
            blue(way(q)[0]), orange(way(q)[1]), INK, 3.0, 0.30 * a * smooth((run.get_value() - q - 0.02) / 0.05), stops=2,
            vignette=False)], TOP - 3).now()
        self.play(run.animate(rate_func=linear).set_value(1.55), run_time=4.6)
        self.until_phrase("Ամենակարճի երկարությունը")
        name = label(W["distance"], 27).move_to([4.2, 2.45, 0])
        frame = box(3.3, 1.25).move_to([4.2, 1.45, 0])
        self.room = VGroup(name, frame)
        self.play(copies.hide(), join.hide(), d1.hide(), d2.hide(), FadeIn(self.room, shift=UP * 0.1), run_time=1.0)
        self.wait(max(0.3, self._beat_end - self.renderer.time - 1.9))
        # the apparent crossing would run along the lines on this way round, so they are pale while the camera moves
        s.fly(4.4, **EQUAL)
        self.play(*self.both(op=0.25, sail=0.0, shadow=0.0), run_time=1.0)
        self.finish_beat()

    # ================================================================ the question

    def b_ask(self):
        self.beat("ask")
        s = self.s
        ends = ((P1, P2), (A, K), (C, M))
        spots = ((P2, (-0.45, 0.02)), (K, (-0.45, 0.0)), (M, (0.45, 0.02)))      # the numbers: outside, at the end without a name
        self.seg3 = [s.seg(p, q, INK, 6.5, glow=0.8, cue=0) for p, q in ends]      # no depth cue: all three look alike
        self.tags3 = [s.tag(plate(str(i + 1)), p, sh) for i, (p, sh) in enumerate(spots)]
        self.until_phrase("Ահա երեք հատված")
        self.play(*[g.grow() for g in self.seg3], FadeOut(self.room), run_time=1.6)
        self.wait(max(0.1, s.view.tracks["theta"].arrives - self.renderer.time))      # the lines stay pale until the camera stands
        self.play(*self.both(op=1.0), run_time=0.8)
        self.until_phrase("Առաջինը միացնում է")
        self.play(self.tags3[0].show(), run_time=0.5)
        self.until_phrase("Երկրորդը ա կետից")
        self.play(self.tags3[1].show(), *self.names("A"), run_time=0.5)
        self.until_phrase("Երրորդը ցե կետից")
        self.play(self.tags3[2].show(), *self.names("C"), run_time=0.5)
        self.until_phrase("գրեթե հավասար են երևում")
        self.play(*[g.op.animate(rate_func=there_and_back).set_value(0.45) for g in self.seg3], run_time=1.2)
        self.until_phrase("Ո՞րն է ամենակարճը")
        stop = VGroup(pause_icon(INK), label(PAUSE, 28)).arrange(RIGHT, buff=0.3)
        rows = VGroup(*[VGroup(plate(str(i + 1)), words(t, 26)).arrange(RIGHT, buff=0.3) for i, t in enumerate(OPTIONS)])
        rows.arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        body = VGroup(label(QUESTION, 30), rows, stop).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        frame = box(body.width + 0.8, body.height + 0.65, INK).move_to(body)
        self.allow_overlap(frame)                                    # the card holds rows, the pause sign and the ring
        VGroup(body, frame).move_to([3.65, 0.3, 0])
        self.play(FadeIn(frame), FadeIn(body[0]), FadeIn(rows), run_time=0.8)
        self.until_phrase("Դադար տվեք")
        self.play(FadeIn(stop), run_time=0.5)
        self.finish_beat()
        self.think([frame.get_right()[0] - 0.62, stop.get_y(), 0])
        self.card = VGroup(frame, body[0], rows, stop)

    def think(self, at):
        """The thinking time after a question: a ring fills for 6 s (after the clip, with everything still in view)."""
        ring = Arc(radius=0.28, start_angle=TAU / 4, angle=-TAU, color=INK, stroke_width=7).move_to(at)
        self.play(Create(ring, rate_func=linear), run_time=6.0)
        self.play(FadeOut(ring), run_time=0.3)

    def b_answer(self):
        self.beat("answer")
        s = self.s
        rows = self.card[2]
        self.until_phrase("Երրորդը")
        right = VGroup(box(rows[2].width + 0.25, rows[2].height + 0.18, INK).move_to(rows[2]), check_mark(44))
        right[1].next_to(right[0], RIGHT, buff=0.15)
        self.allow_overlap(right[0])
        self.tick = s.tag(check_mark(48), M, (0.98, 0.04))           # stays beside segment 3 while the lengths come
        self.play(FadeIn(right), self.tick.show(), run_time=0.5)
        self.until_phrase("Առաջինի երկարությունը")
        zoom, bars = EQUAL["zoom"], []
        true = ((P1, P2, "3", 1.7), (A, K, r"\approx 2{,}37", 0.7), (M, C, r"\approx 2{,}12", -0.3))

        def bar(i):
            p, q, size, y = true[i]
            start = Line(s.at(p), s.at(q), color=INK, stroke_width=8)
            long = np.linalg.norm(p - q) * zoom
            goal = Line([2.0, y, 0], [2.0 + long, y, 0], color=INK, stroke_width=8)
            tag, num = plate(str(i + 1)).move_to([1.5, y, 0]), tex(size, 44)
            num.next_to(goal, RIGHT, buff=0.3)
            bars.append(VGroup(start, tag, num))
            return start, goal, tag, num

        a, b, tag, num = bar(0)
        self.play(FadeOut(self.card), FadeOut(right), run_time=0.4)
        self.add(a)
        self.play(Transform(a, b), run_time=1.0)
        self.play(FadeIn(tag), FadeIn(num), run_time=0.5)
        self.until_phrase("երեսունյոթ հարյուրերորդ", lead=1.4)
        a, b, tag, num = bar(1)
        self.add(a)
        self.play(Transform(a, b), run_time=1.0)
        self.play(FadeIn(tag), FadeIn(num), run_time=0.5)
        self.until_phrase("նաև այլ կետից")
        other = s.seg(blue(-1.3), K, INK, 5, glow=0.4)
        spot = s.dot(blue(-1.3), BLUE, 0.075, glow=0.5)
        self.play(other.to(0.5), spot.show(), run_time=0.6)
        self.until_phrase("տասներկու հարյուրերորդ", lead=1.4)
        a, b, tag, num = bar(2)
        self.add(a)
        self.play(other.hide(), spot.hide(), Transform(a, b), run_time=1.0)
        self.play(FadeIn(tag), FadeIn(num), run_time=0.5)
        self.until_phrase("ավելի կարճ հատված չկա")
        why = label(W["why"], 30).move_to([3.6, -1.6, 0])
        self.play(FadeIn(why, shift=UP * 0.1), run_time=0.7)
        s.fly(5.0, delay=0.6, **FACE_1)
        # segment 1 would leave the picture through the header
        self.play(*self.both(op=0.25), self.seg3[0].hide(), self.tags3[0].hide(), run_time=0.8)
        self.finish_beat()
        self.bars, self.why = bars, why

    # ================================================================ the shortest is perpendicular

    def b_slide(self):
        self.beat("slide")
        s = self.s
        u = self.u = ValueTracker(0.0)
        x = lambda: blue(u.get_value())
        self.ca = s.seg(C, x, INK, 6.5, glow=0.9)
        self.x_dot = s.dot(x, INK, 0.09, glow=0.8)
        self.play(*[FadeOut(b) for b in self.bars], FadeOut(self.why), *[g.hide() for g in self.seg3],
                  *[t.hide() for t in (*self.tags3, self.tick)], s.sunk.animate.set_value(0.0), run_time=0.8)
        self.until_phrase("ցե կետում")
        self.play(self.ca.show(), *self.names("A", "C"), *self.both(op=1.0), run_time=0.9)
        self.until_phrase("սահեցնենք կապույտ ուղղով")
        # the number stands to the right of the orange line, at the height of the middle of the segment
        place = lambda: np.array([s.at(C)[0] + 1.35, max(s.at((x() + C) / 2)[1], s.at(C)[1] + 0.62), 0])
        self.live = LiveNumber(lambda: np.linalg.norm(x() - C), place, r"\approx", 52)
        self.add(self.live)
        self.play(self.x_dot.show(), run_time=0.5)
        self.until_phrase("մոտ վեց ու կես")
        self.play(self.live.show(), run_time=0.5)
        self.wait(0.7)
        self.play(u.animate.set_value(-2.5), run_time=max(2.0, self.cue("տասներկու հարյուրերորդ", lead=0.0)))
        self.until_phrase("տասներկու հարյուրերորդ")
        self.until_phrase("նորից սկսում աճել")
        self.play(u.animate.set_value(-2.8), run_time=1.0)
        self.wait(0.4)
        self.play(u.animate.set_value(-2.5), run_time=0.9)
        self.until_phrase("ուղղահայաց է կապույտ ուղղին")
        self.play(self.square_m.show(), *self.names("M"), self.x_dot.hide(), run_time=0.8)
        self.finish_beat()

    def b_triangle(self):
        self.beat("triangle")
        s, u = self.s, self.u
        fixed = s.seg(C, A, INK, 6.5, glow=0.6)
        foot = s.seg(C, M, INK, 6.5, glow=0.9)
        area = s.face([A, M, C], INK, 0.13)
        self.play(self.ca.hide(), self.live.hide(), fixed.show(), self.square_m.hide(), run_time=0.9)
        self.until_phrase("ուղղահայաց իջեցնենք կապույտ ուղղին")
        self.play(foot.grow(), run_time=1.1)
        self.until_phrase("ուղղանկյուն եռանկյուն")
        self.play(area.show(), self.square_m.show(), run_time=0.8)
        hyp = label(W["hypotenuse"], 28)
        hyp.move_to(s.at((A + C) / 2) + np.array([2.75, 0.5, 0]))
        pin = Line(hyp.get_left() + LEFT * 0.12, s.at(0.55 * A + 0.45 * C) + RIGHT * 0.1, color=MUTED, stroke_width=2)
        leg = label(W["leg"], 28).move_to(s.at((M + C) / 2) + DOWN * 0.42)
        self.until_phrase("ներքնաձիգն է")
        self.play(FadeIn(hyp), FadeIn(pin), fixed.op.animate(rate_func=there_and_back).set_value(0.5), run_time=0.8)
        self.until_phrase("նորը՝ էջը")
        self.play(FadeIn(leg), foot.op.animate(rate_func=there_and_back).set_value(0.5), run_time=0.8)

        self.until_phrase("ա կետը թողնենք տեղում")
        w = ValueTracker(0.0)
        y = lambda: C + w.get_value() * (K - C)
        s.fly(2.6, **FACE_2)
        slide = s.seg(A, y, INK, 6.5, glow=0.9)
        end = s.dot(y, INK, 0.09, glow=0.8)
        self.play(FadeOut(hyp), FadeOut(pin), FadeOut(leg), area.hide(), foot.hide(), self.square_m.hide(),
                  *self.names("M", show=False), slide.show(), end.show(), run_time=0.8)
        self.play(fixed.to(0.4), self.pt["A"].op.animate(rate_func=there_and_back).set_value(0.3), run_time=0.9)
        self.until_phrase("մինչև ուղղահայացի հիմքը", lead=1.0)
        area2 = s.face([A, K, C], INK, 0.13)
        square = s.right_angle(K, D2, A - K, 0.42)
        self.play(w.animate.set_value(1.0), run_time=1.8)
        self.play(area2.show(), square.show(), run_time=0.8)
        self.until_phrase("երկու ուղղին էլ")
        s.fly(2.6, phi=62, theta=-174, zoom=0.86, look=tuple((M + C) / 2), at=(0.3, -1.1), low=-2.3)
        self.play(area2.hide(), square.hide(), slide.hide(), end.hide(), fixed.hide(), *self.names("A", show=False),
                  self.mc.show(), self.square_m.show(), self.square_c.show(), *self.names("M"), run_time=0.8)
        self.wait(0.3)                                               # the picture first leaves the place of the caption
        self.play(*[g.glow.animate(rate_func=there_and_back).set_value(2.4) for g in (self.b, self.o)],
                  *self.subtitle(W["both"]), run_time=0.8)
        self.finish_beat()
        self.wait(1.0)

    # ================================================================ nothing is shorter than the gap of the shadows

    def b_shadow(self):
        self.beat("shadow")
        s = self.s
        low = np.array([A[0], A[1], C[2]])                           # right under A, at the height of C
        s.fly(3.6, phi=70, theta=-194, zoom=0.62, persp=0.0, look=(0.6, 1.6, -1.6), at=(-2.4, -0.25), right=2.2, low=-3.6)
        self.play(*self.subtitle(None), self.mc.hide(), self.square_m.hide(), self.square_c.hide(),
                  *self.names("M", "C", show=False), *self.both(shadow=1.0, op=0.8), s.sunk.animate.set_value(1.0), run_time=0.6)
        self.until_phrase("որքա՞ն կարճ")
        seg = s.seg(C, A, INK, 6.5, glow=0.9)
        tips = [s.dot(p, c, 0.08, glow=0.6) for p, c in ((A, BLUE), (C, ORANGE))]
        self.play(seg.grow(), *[t.show() for t in tips], run_time=1.0)
        self.until_phrase("Կողքից նայենք հատվածին")
        cast = s.seg(s.under(C), s.under(A), INK, 5.5, glow=0.4, band=SHADOW)
        drops = [s.seg(p, s.under(p), MUTED, 2.4, dashes=n) for p, n in ((A, 13), (C, 3))]
        self.play(*[d.grow() for d in drops], run_time=0.8)
        self.play(cast.grow(), run_time=0.9)
        self.until_phrase("հորիզոնական էջին")
        leg = s.seg(C, low, INK, 5, glow=0.3)
        rise = s.seg(low, A, INK, 5, glow=0.3)
        square = s.right_angle(low, C - low, UPZ, 0.4)
        area = s.face([C, low, A], INK, 0.10)
        self.play(leg.grow(), run_time=0.8)
        self.play(rise.show(), square.show(), area.show(), run_time=0.7)
        self.until_phrase("ստվերից կարճ չէ")
        w13 = put(words(W["seg_shadow"], 30), PANEL + 0.2, 1.6)
        self.play(seg.op.animate(rate_func=there_and_back).set_value(0.45), *self.rows(w13), run_time=1.0)
        self.until_phrase("երկու զուգահեռ ուղիղ")
        self.play(*self.lit(1.0), leg.to(0.25), rise.to(0.25), square.to(0.0), area.to(0.4), run_time=1.0)
        self.until_phrase("դրանց հեռավորությունից")
        short = s.seg(s.under(M), s.under(C), INK, 5, glow=0.5, band=SHADOW)
        w14 = put(words(W["shadow_gap"], 30), PANEL + 0.2, 0.2, 4.1)
        self.play(short.grow(), *self.rows(w14), run_time=0.9)
        self.finish_beat()
        self.gone = [seg, cast, *drops, leg, rise, area, short, *tips]

    def b_gap(self):
        self.beat("gap")
        s = self.s
        s.fly(3.4, phi=0, theta=-90, zoom=1.02, look=(2.1, 3.2, 0), at=(-2.7, 0.2), right=2.1)
        self.play(*[g.hide() for g in self.gone], *self.clear_panel(), *self.both(op=0.0), run_time=1.0)
        self.until_phrase("նայելով վերևից")
        first = s.seg(P1, P2, INK, 6.5, glow=0.9)
        tips = [s.dot(p, c, 0.085, glow=0.7) for p, c in ((P1, BLUE), (P2, ORANGE))]
        three = s.tag(tex("3", 46), MID, (0.32, 0.0))
        self.until_phrase("երևում է իր իսկական երկարությամբ")
        self.play(first.grow(), *[t.show() for t in tips], three.show(), run_time=1.0)
        self.until_phrase("զուգահեռ է իգրեկների առանցքին")
        y_way = put(VGroup(plate("1").scale(0.85), tex("(0,1)", 40)).arrange(RIGHT, buff=0.25), PANEL, 2.7)
        self.play(*self.rows(y_way), first.op.animate(rate_func=there_and_back).set_value(0.4), run_time=0.9)
        self.until_phrase("իքսն ու իգրեկը հավասարապես են աճում")
        e = np.array([3.2, 2.2, 0.0])                                # a point of the orange shadow
        steps = [s.arrow(e, e + [1, 0, 0], MUTED, 4, tip=0.2), s.arrow(e + [1, 0, 0], e + [1, 1, 0], MUTED, 4, tip=0.2)]
        dirs = put(VGroup(label(W["shadow"], 26, MUTED), tex("(1,1)", 40)).arrange(RIGHT, buff=0.25), PANEL, 2.0)
        self.play(steps[0].grow(), run_time=0.5)
        self.play(steps[1].grow(), *self.rows(dirs), run_time=0.7)
        self.until_phrase("քառասունհինգ աստիճան")
        turn = lambda: [P1 + 0.75 * np.array([-np.sin(w), -np.cos(w), 0]) for w in np.linspace(0, np.pi / 4, 9)]
        arc = s.path(turn, INK, 3)
        deg = s.tag(tex(r"45^\circ", 36), P1 + 1.2 * np.array([-np.sin(np.pi / 8), -np.cos(np.pi / 8), 0]), (0, 0))
        self.play(arc.show(), deg.show(), run_time=0.8)
        self.until_phrase("եռանկյան էջերը հավասար են")
        F = np.array([1.5, 3.5, 0])                                  # the foot of the perpendicular from P2
        legs = [s.seg(P2 * [1, 1, 0], F, INK, 6, glow=0.8), s.seg(F, P1 * [1, 1, 0], INK, 6, glow=0.4)]
        square = s.right_angle(F, P2 * [1, 1, 0] - F, P1 * [1, 1, 0] - F, 0.32)
        ticks = [s.seg(m - 0.13 * n, m + 0.13 * n, INK, 4, band=TOP) for m, n in
                 (((P2 * [1, 1, 0] + F) / 2, unit(P1 * [1, 1, 0] - F)), ((P1 * [1, 1, 0] + F) / 2, unit(P2 * [1, 1, 0] - F)))]
        area = s.face([P1 * [1, 1, 0], P2 * [1, 1, 0], F], INK, 0.10)
        self.play(*[g.hide() for g in steps], legs[0].grow(), run_time=0.8)
        self.play(legs[1].grow(), square.show(), area.show(), *[k.show() for k in ticks], run_time=0.8)
        names = [s.tag(tex("s", 38), (P2 * [1, 1, 0] + F) / 2, (-0.18, -0.36)), s.tag(tex("s", 38), (P1 * [1, 1, 0] + F) / 2, (-0.24, 0.32))]
        eq = put(tex("s^2+s^2=3^2", 42), PANEL, 1.05)
        self.play(*self.rows(eq), *[k.show() for k in names], run_time=0.7)
        self.until_phrase("երեք բաժանած արմատ երկու")
        res = put(tex(r"s=\frac{3}{\sqrt2}\approx 2{,}12", 46), PANEL, 0.0)
        self.play(*self.rows(res), legs[0].op.animate(rate_func=there_and_back).set_value(0.4), run_time=0.9)
        self.until_phrase("Սրանից կարճ հատված չկա")
        bound = VGroup(label(W["segment"], 28), tex(r"\ge", 40), label(W["shadow"], 28), tex(r"\ge\ \frac{3}{\sqrt2}", 42))
        put(bound.arrange(RIGHT, buff=0.2), PANEL, -1.4, 4.1)
        for a in bound:
            self.play(FadeIn(a), run_time=0.35)
        self.panel.append(bound)
        self.finish_beat()
        self.gone = [first, *tips, three, arc, deg, *legs, square, *ticks, area, *names]

    # ================================================================ a segment that reaches it

    def furnish(self, stage, z):
        """The level segment at the height z(), with its ends and its shadow, on a stage."""
        p, q = lambda: level(z())[0], lambda: level(z())[1]
        items = [stage.seg(p, q, INK, 6.5, glow=0.9), stage.dot(p, BLUE, 0.085, glow=0.7), stage.dot(q, ORANGE, 0.085, glow=0.7)]
        shade = [stage.seg(lambda: stage.under(p()), lambda: stage.under(q()), INK, 4, glow=0.0, band=SHADOW),
                 stage.seg(p, lambda: stage.under(p()), MUTED, 2.2, vignette=True), stage.seg(q, lambda: stage.under(q()), MUTED, 2.2, vignette=True)]
        return items, shade

    def b_lift(self):
        self.beat("lift")
        s = self.s
        z = self.z = Track(self, 5.0)                                # the height of the segment
        # the picture splits: one copy stays above and goes to the right, the other turns to the side
        top = self.top = Stage(self, **s.view.now())
        g1, g2 = top.pair(lambda: self.line_now(0), lambda: self.line_now(1))
        for g in (g1, g2):
            g.op.set_value(0.0)
            g.lit.set_value(1.0)
            g.sail.set_value(0.0)
        self.top_lines = (g1, g2)
        self.lift_side, self.lift_shade = self.furnish(s, z)
        self.lift_top, _ = self.furnish(top, z)
        for i in self.lift_top:
            i.now()
        top.master.set_value(0.0)
        first, rest = self.gone[:3], self.gone[3:]                   # segment 1 with its ends stays
        self.play(*[g.hide() for g in rest], *self.clear_panel(), self.axes3.hide(), run_time=0.6)
        # the picture from above goes to the right; the one from the side comes up on the left when there is room for it
        top.master.set_value(1.0)
        s.master.set_value(0.0)
        for g in first:
            g.op.set_value(0.0)
        top.fly(1.9, zoom=0.66, look=(1.5, 2.1, 0), at=(3.6, -0.15), left=0.5, right=7.0, low=-2.9, top=2.4)
        s.fly(2.7, phi=62, theta=-196, zoom=0.50, look=(1.5, 2.1, 0.2), at=(-3.5, -0.35), right=-0.5, top=2.6)
        self.play(*self.lit(0.0), *self.both(op=1.0, sail=0.6), run_time=1.0)
        self.play(s.master.animate.set_value(1.0), run_time=1.2)
        self.wait(max(0.1, self.cue("պետք է հորիզոնական լինի", lead=1.0)))
        self.play(*[i.show() for i in self.lift_side], run_time=0.7)
        self.until_phrase("պետք է հորիզոնական լինի")
        c1 = label(W["level"], 28).move_to([-4.1, 3.0, 0])
        c2 = label(W["square"], 28).move_to([3.4, 3.0, 0])
        self.play(FadeIn(c1, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("ուղղահայաց լինի զուգահեռներին")
        self.play(FadeIn(c2, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Առաջին հատվածը հորիզոնական է")
        self.read_z = LiveNumber(z, lambda: s.at(level(z())[1]) + np.array([1.3, 0.05, 0]), "z=", 40, digits=1)
        size = lambda: np.linalg.norm(level(z())[0] - level(z())[1])
        mid = lambda: top.at(sum(level(z())) / 2) + np.array([*top.beside(lambda: level(z())[0], lambda: level(z())[1], 0.5)(), 0])
        self.read_size = LiveNumber(size, mid, None, 36)
        self.add(self.read_z, self.read_size)
        ok1 = check_mark(44).next_to(c1, RIGHT, buff=0.25)
        self.play(self.read_z.show(), self.read_size.show(), FadeIn(ok1), *[i.show() for i in self.lift_shade], run_time=0.8)
        self.until_phrase("ստվերը թեք է")
        no = cross_mark().next_to(c2, RIGHT, buff=0.3)
        self.play(FadeIn(no, scale=1.3), run_time=0.5)
        self.until_phrase("Իջեցնենք հատվածը")
        z.go(-1.0, max(3.0, self._beat_end - self.renderer.time - 0.5))
        self.until_phrase("պտտվում է ու կարճանում")
        self.finish_beat()
        self.signs = VGroup(c1, c2, ok1, no)
        self.ok1, self.no, self.c2 = ok1, no, c2

    def b_stop(self):
        self.beat("stop")
        s, top, z = self.s, self.top, self.z
        self.until_phrase("Որտե՞ղ կանգ առնենք")
        s.fly(2.4, zoom=0.44, at=(-4.2, -0.2), right=-1.7)
        top.fly(2.4, zoom=0.86, look=(0.6, 0.4, 0), at=(2.6, 0.55), left=-1.3, low=-1.75)
        p, q = lambda: level(z())[0] * [1, 1, 0], lambda: level(z())[1] * [1, 1, 0]
        corner = lambda: np.array([q()[0], p()[1], 0])
        dx, dy = top.arrow(p, corner, MUTED, 4.5, tip=0.22), top.arrow(corner, q, MUTED, 4.5, tip=0.22)
        names = [top.tag(tex(r"\Delta x", 36), lambda: (p() + corner()) / 2, (0.1, -0.29)),       # above it runs the blue line
                 top.tag(tex(r"\Delta y", 36), lambda: corner() + 0.42 * (q() - corner()), (0.37, 0.0))]
        self.play(self.read_size.hide(), run_time=0.5)
        self.until_phrase("փոխվում են իքսը և իգրեկը")
        self.play(dx.grow(), names[0].show(), run_time=0.7)
        self.play(dy.grow(), names[1].show(), run_time=0.7)
        x0, y0 = 1.15, -2.0                                          # the left end of the sum, under the right picture
        start = put(tex(r"\Delta x+\Delta y=1-2=-1", 40), x0, y0)
        end = put(tex(r"\Delta x+\Delta y=\tfrac32-\tfrac32=0", 40), x0, y0)
        prod = put(tex(r"(\Delta x,\Delta y)\cdot(1,1)", 32, MUTED), x0, y0 - 0.62)
        live = LiveNumber(lambda: -(z() + 4) / 3, [x0, y0, 0], r"\Delta x+\Delta y=", 40, left=True)
        self.add(live)
        self.play(FadeIn(start, shift=UP * 0.08), FadeIn(prod), run_time=0.7)
        self.until_phrase("գումարը զրո է")
        self.play(FadeOut(start), live.show(), run_time=0.4)
        z.go(-4.0, max(2.4, self.cue("զետը մինուս չորս է", lead=0.0)))
        self.until_phrase("զետը մինուս չորս է", lead=0.0)
        yes = check_mark(44).move_to(self.no)
        sq = [top.right_angle(M * [1, 1, 0], [1, 1, 0], C - M, 0.32), top.right_angle(C * [1, 1, 0], [1, 1, 0], M - C, 0.32)]
        self.play(live.hide(), FadeIn(end), dx.hide(), dy.hide(), *[n.hide() for n in names], run_time=0.6)
        self.play(FadeOut(self.no), FadeIn(yes, scale=1.3), *[i.show() for i in sq], self.square_m.show(),
                  self.square_c.show(), run_time=0.8)
        self.until_phrase("ցե կետն է")
        c_name = top.tag(tex("C", 38, ORANGE), C, self.outside(C, ORANGE, 0.36, top))
        m_name = top.tag(tex("M", 38, BLUE), M, self.outside(M, BLUE, 0.38, top))
        f_c = put(tex("-4+6r=-4,\\ \\ r=0,\\ \\ C=(0,-1,-4)", 34, ORANGE), 0.3, -1.95, 6.5)
        f_m = put(tex(r"1+2t=-4,\ \ t=-\tfrac52,\ \ M=(-\tfrac32,\tfrac12,-4)", 34, BLUE), 0.3, -2.6, 6.5)
        self.play(FadeOut(end), FadeOut(prod), c_name.show(), *self.names("C"), FadeIn(f_c), run_time=0.8)
        self.until_phrase("էմ կետը")
        self.play(m_name.show(), *self.names("M"), FadeIn(f_m), run_time=0.7)
        self.until_phrase("ամենակարճը էմ ցե հատվածն է")
        bright = top.seg(M, C, INK, 7, glow=1.8)
        self.play(self.mc.show(), bright.show(), run_time=0.8)
        self.until_phrase("ուղիղների հեռավորությունը երեք")
        s.fly(3.0, phi=60, theta=-184, zoom=0.62, look=(0.9, 1.4, -0.9), at=(-1.9, 0.0), right=7.05, top=3.3)
        name, frame = self.room                                      # the empty frame of `distance`, now with its number
        value = tex(r"\frac{3}{\sqrt2}\approx 2{,}12", 48).move_to(frame)
        self.play(top.master.animate.set_value(0.0), FadeOut(f_c), FadeOut(f_m), FadeOut(self.signs[0]), FadeOut(self.signs[1]),
                  FadeOut(self.ok1), FadeOut(yes), self.read_z.hide(), *[i.hide() for i in (*self.lift_side, *self.lift_shade)],
                  self.axes3.show(), run_time=0.9)
        self.play(FadeIn(name), FadeIn(frame), run_time=0.6)
        self.until_phrase("երեք բաժանած արմատ երկու")
        self.play(FadeIn(value, scale=1.1), run_time=0.7)
        self.finish_beat()
        self.wait(1.0)
        self.result = VGroup(name, frame, value)

    # ================================================================ the computation gives the same

    def b_system(self):
        self.beat("system")
        s = self.s
        s.fly(3.0, **{**LEFT_PIC, "theta": -186, "zoom": 0.60, "look": (0.9, 1.4, -0.9)}, drift=dict(theta=-0.7))
        t, r = ValueTracker(-2.5), ValueTracker(0.0)
        x, y = lambda: blue(t.get_value()), lambda: orange(r.get_value())
        self.play(FadeOut(self.result), run_time=0.8)
        self.until_phrase("վերցնենք մեկ կետ")
        # two free points: they start at M and C and leave them, the right angles are lost
        xy = s.arrow(x, y, INK, 6, tip=0.28, glow=0.5)
        dots = [s.dot(x, BLUE, 0.085, glow=0.7), s.dot(y, ORANGE, 0.085, glow=0.7)]
        tags = [s.tag(tex("X", 38, BLUE), x, (-0.36, 0.05)), s.tag(tex("Y", 38, ORANGE), y, (0.36, 0.05))]
        self.play(self.mc.hide(), self.square_m.hide(), self.square_c.hide(), *self.names("M", "C", show=False),
                  *[d.show() for d in dots], *[g.show() for g in tags], xy.show(), run_time=0.5)
        self.play(t.animate.set_value(0.8), r.animate.set_value(1.15), run_time=1.2)
        f0 = put(tex(r"\overrightarrow{XY}=\begin{pmatrix} 2r-t-1\\ 2r-t-4\\ 6r-2t-5 \end{pmatrix}", 36), PANEL, 2.2)
        self.play(*self.rows(f0), run_time=0.8)
        self.until_phrase("սկալյար արտադրյալը")
        g1 = put(tex_parts([r"\overrightarrow{XY}\cdot", "d_1", "=0"], 40), PANEL, 0.75)
        g2 = put(tex_parts([r"\overrightarrow{XY}\cdot", "d_2", "=0"], 40), PANEL, 0.05)
        g1[1].set_color(BLUE)
        g2[1].set_color(ORANGE)
        self.play(*self.rows(g1), run_time=0.7)
        self.wait(0.8)
        self.play(*self.rows(g2), run_time=0.7)
        self.until_phrase("երկու հավասարում")
        h = [put(tex(a, 38), PANEL, yy) for a, yy in (("-6t+16r=15", -0.8), ("-4t+11r=10", -1.35))]
        self.play(*self.rows(*h), run_time=0.8)
        self.until_phrase("տալիս է նույն հատվածը")
        res = put(tex(r"r=0,\quad t=-\tfrac52", 42), PANEL, -2.15)
        self.play(*self.rows(res), t.animate.set_value(-2.5), r.animate.set_value(0.0), run_time=1.6)
        self.play(*[g.hide() for g in tags], *self.names("M", "C"), xy.hide(), self.mc.show(), self.square_m.show(),
                  self.square_c.show(), run_time=0.6)
        self.finish_beat()
        self.gone = [*dots]

    # ================================================================ any two skew lines

    def b_general(self):
        self.beat("general")
        s = self.s
        a, b = self.a, self.bb = ValueTracker(0.0), ValueTracker(0.0)  # how much of each end's slide is done
        self.play(*self.clear_panel(), self.mc.hide(), self.square_m.hide(), self.square_c.hide(), *[g.hide() for g in self.gone],
                  *self.names("M", "C", show=False), s.grid.hide(), self.axes3.hide(), *self.both(shadow=0.0, sail=0.0),
                  *self.case("any"), run_time=0.5)
        self.until_phrase("ցանկացած երկու խաչվող ուղղի")
        s.halo.set_value(1.0)
        s.fly(5.1, phi=66, theta=-200, zoom=0.92, look=tuple(FOOT + 1.2 * UPZ), at=(-1.4, -0.1), right=7.05, persp=0.0,
              drift=dict(theta=-0.7))
        self.conf.go(0.3, 0.85, speed=0.7)                           # an even speed: no swing in the middle
        self.conf.go(2.7, 3.4, delay=0.85, speed=0.7)
        self.conf.go(3.0, 0.85, delay=4.25)
        self.until_phrase("արտադրյալը նշանակենք", lead=0.2)
        root = FOOT - 2.7 * DB - 3.1 * DO                            # in the plane of the blue line, in front of it
        triad = [s.arrow(root, root + 1.1 * d, c, 7, tip=0.25) for d, c in ((DB, BLUE), (DO, ORANGE), (UPZ, INK))]
        names = [s.tag(tex(n, 38, c), root + 1.1 * d, sh) for n, d, c, sh in
                 (("d_1", DB, BLUE, (-0.05, -0.34)), ("d_2", DO, ORANGE, (0.36, 0.02)), ("n", UPZ, INK, (-0.28, -0.22)))]
        squares = [s.right_angle(root, UPZ, DB, 0.26), s.right_angle(root, UPZ, DO, 0.26)]
        eq = put(tex_parts(["n=", "d_1", r"\times", "d_2"], 44), 2.75, 2.7)
        eq[1].set_color(BLUE)
        eq[3].set_color(ORANGE)
        self.play(triad[0].grow(), triad[1].grow(), names[0].show(), names[1].show(), run_time=0.6)
        self.until_phrase("նշանակենք էն")
        self.play(triad[2].grow(), names[2].show(), *[q.show() for q in squares], *self.rows(eq), run_time=0.9)

        self.until_phrase("բաժանենք երկու մասի")
        low = lambda: FOOT - PART_A * (1 - a.get_value()) * DB       # the end on the blue line
        foot = lambda: FOOT + PART_B * (1 - b.get_value()) * DO      # right under the end on the orange line
        high = lambda: foot() + HIGH * UPZ
        w = s.arrow(low, high, INK, 5, tip=0.24, glow=0.4)
        w_name = s.tag(tex("w", 42), lambda: (low() + high()) / 2, (0.36, 0.12))
        up = s.arrow(foot, high, INK, 7.5, tip=0.3, glow=0.7)
        up_name = s.tag(tex("c\\,n", 40), lambda: foot() + 0.32 * HIGH * UPZ, (0.44, 0.0))
        self.play(w.grow(), w_name.show(), run_time=0.9)
        # the other part first as a whole: with it the picture is a right triangle
        flat = s.seg(low, foot, INK, 3, dashes=11)
        flat_sq = s.right_angle(foot, lambda: low() - foot(), UPZ, 0.36)
        self.play(up.grow(), up_name.show(), flat.to(0.6), run_time=0.9)
        self.play(flat_sq.show(), run_time=0.4)
        self.until_phrase("մյուսն ուղղորդ վեկտորների")
        floor = self.floor_g = s.face([FOOT + c for c in SHEET_AT], MUTED, 0.12, edge=0.65, lines=5)
        ground = self.ground = s.seg(FOOT - 3.0 * DO, FOOT + 3.0 * DO, ORANGE, 3.0, dashes=17, band=SHEET, soft=True, cue=0)
        in_b = s.arrow(low, lambda: FOOT, BLUE, 7.5, tip=0.28, glow=0.7)
        in_o = s.arrow(lambda: FOOT, foot, ORANGE, 7.5, tip=0.28, glow=0.7)
        n_b = s.tag(tex("a\\,d_1", 40, BLUE), lambda: (low() + FOOT) / 2, (0.0, -0.4))
        n_o = s.tag(tex("b\\,d_2", 40, ORANGE), lambda: (FOOT + foot()) / 2, (0.55, -0.02))
        full = put(tex_parts(["w=", "a\\,d_1", "+", "b\\,d_2", "+", "c\\,n"], 42), 2.75, 2.0)
        full[1].set_color(BLUE)
        full[3].set_color(ORANGE)
        self.play(floor.show(), ground.to(0.55), *[t.hide() for t in (*triad, *names, *squares)], run_time=0.7)
        self.until_phrase("հարթության մեջ է")
        self.play(in_b.grow(), n_b.show(), run_time=0.6)
        self.play(in_o.grow(), n_o.show(), *self.rows(full), run_time=0.7)

        self.until_phrase("Ծայրերը սահեցնելով")
        ghost = s.seg(FOOT - PART_A * DB, FOOT + PART_B * DO + HIGH * UPZ, INK, 3, dashes=17)
        rest = s.seg(FOOT + PART_B * DO, FOOT + PART_B * DO + HIGH * UPZ, INK, 3, dashes=11)
        ghost.op.set_value(0.0)
        self.play(w_name.hide(), flat.hide(), flat_sq.hide(), ghost.to(0.35), run_time=0.4)
        self.play(a.animate.set_value(1.0), n_b.hide(), run_time=1.7)
        self.play(b.animate.set_value(1.0), n_o.hide(), rest.to(0.35), run_time=1.7)
        self.until_phrase("երբեք չի փոխվում")
        self.play(w.hide(), *pulse(full[5], s=1.35), up.op.animate(rate_func=there_and_back).set_value(0.35), run_time=1.2)
        self.until_phrase("միշտ գոյություն ունի")
        sq = [s.right_angle(FOOT, UPZ, DB, 0.45), s.right_angle(FOOT + HIGH * UPZ, -UPZ, -DO, 0.6)]
        self.play(ghost.hide(), rest.hide(), *[q.show() for q in sq], *[full[i].animate.set_opacity(0.3) for i in range(5)],
                  run_time=0.9)
        self.finish_beat()
        self.gone = [w, in_b, in_o, *sq, up_name, up]

    # ================================================================ the formula

    def b_formula(self):
        self.beat("formula")
        s = self.s
        s.fly(3.4, phi=64, theta=-158, zoom=0.60, look=(1.1, 1.4, -0.8), at=(-2.7, 0.0), right=2.0, drift=dict(theta=-0.7))
        self.conf.go(4.0, 2.7, delay=0.3)                            # back to our two lines
        self.play(*[g.hide() for g in (*self.gone, self.floor_g, self.ground)], *self.clear_panel(), *self.case(None), run_time=0.5)
        self.until_phrase("այդ մասի երկարությունը")
        self.wait(1.7)
        d_name = s.tag(tex("d", 44), (M + C) / 2, s.beside(M, C, 0.36))
        self.play(self.mc.show(), self.square_m.show(), self.square_c.show(), d_name.show(), s.grid.to(0.7), self.axes3.show(),
                  run_time=0.7)
        self.until_phrase("ա կետից ցե կետ")
        ac = s.arrow(A, C, INK, 6, tip=0.28, glow=0.5)
        n = s.arrow(A, A + N1, INK, 6, tip=0.28, glow=0.5)
        n_name = s.tag(tex("n", 42), A + N1, (0.3, 0.12))
        f1 = put(tex("AC=(-1,-4,-5)", 38), PANEL, 2.65)
        f2 = put(tex("n=(2,-2,0)", 38), PANEL, 2.05)
        self.play(*self.names("A", "C"), ac.grow(), self.square_m.hide(), self.square_c.hide(), *self.rows(f1), run_time=0.9)
        self.play(n.grow(), n_name.show(), *self.rows(f2), *self.case("ours"), run_time=0.8)
        self.until_phrase("սկալյար արտադրյալի մոդուլը")
        q = tex_parts(["d=", r"\frac{|AC\cdot n|}{|n|}"], 48)
        put(q, PANEL, 0.85)
        foot = A + (C - A) @ N1 / (N1 @ N1) * N1
        proj = s.seg(A, foot, INK, 9, glow=1.4)
        fall = s.seg(C, foot, MUTED, 3, dashes=17)
        sq = s.right_angle(foot, -N1, C - foot, 0.36)
        self.play(*self.rows(q), run_time=0.8)
        self.until_phrase("էնի երկարության վրա")
        self.play(fall.grow(), run_time=0.8)
        self.play(proj.grow(), sq.show(), run_time=0.7)
        self.until_phrase("համարիչը վեց է")
        g1 = put(tex("AC\\cdot n=-2+8+0=6", 38), PANEL, -0.4)
        self.play(*self.rows(g1), run_time=0.7)
        self.until_phrase("երկու արմատ երկու")
        g2 = put(tex(r"|n|=2\sqrt2", 38), PANEL, -1.05)
        self.play(*self.rows(g2), run_time=0.7)
        self.until_phrase("Նորից ստանում ենք")
        g3 = put(VGroup(tex(r"\frac{6}{2\sqrt2}=\frac{3}{\sqrt2}", 44), check_mark(44)).arrange(RIGHT, buff=0.3), PANEL, -2.05)
        self.play(*self.rows(g3), run_time=0.8)
        self.finish_beat()
        self.gone = [ac, n, n_name, proj, fall, sq, d_name]
        self.quotient = q

    # ================================================================ when they meet

    def b_zero(self):
        self.beat("zero")
        s = self.s
        s.fly(3.2, phi=66, theta=-200, zoom=0.80, look=tuple(FOOT + 1.2 * UPZ), at=(-2.5, -0.1), right=2.1)
        self.conf.go(5.0, 2.8, delay=0.4)                            # two lines without names again
        self.play(*[g.hide() for g in self.gone], self.mc.hide(), self.square_m.hide(), self.square_c.hide(),
                  *self.names("A", "C", show=False), s.grid.hide(), self.axes3.hide(), *self.clear_panel(self.quotient),
                  *self.case(None), run_time=0.5)
        self.play(self.quotient.animate.move_to([PANEL + self.quotient.width / 2, 2.4, 0]), run_time=0.7)
        self.until_phrase("որպես որոշիչ")
        rows = (r"\begin{vmatrix} x_2-x_1 & y_2-y_1 & z_2-z_1\\ a_1 & a_2 & a_3\\ b_1 & b_2 & b_3 \end{vmatrix}")
        det = put(tex(rows, 40), PANEL, 0.5, 3.75)
        for i, col in enumerate((INK, BLUE, ORANGE)):                # the two direction rows in the colours of their lines
            ys = det[0].get_center()[1] + (1 - i) * det[0].height / 3
            for g in det[0]:
                if abs(g.get_y() - ys) < det[0].height / 6 and g.width > 0.035:      # not the bars
                    g.set_color(col)
        self.play(*self.rows(det), run_time=0.8)
        self.play(*self.case("any"), run_time=0.5)
        self.until_phrase("Եթե ուղիղները զուգահեռ չեն")
        upper = lambda: HIGH * (1 - self.drop()) * UPZ
        corners = [FOOT + 0.86 * c for c in SHEET_AT]
        low = s.face(corners, BLUE, 0.10, edge=0.55, lines=4)
        high = s.face(lambda: [c + upper() for c in corners], ORANGE, 0.10, edge=0.55, lines=4)
        self.play(low.show(), high.show(), *[g.glow.animate(rate_func=there_and_back).set_value(2.4) for g in (self.b, self.o)],
                  run_time=1.2)
        self.until_phrase("որոշիչը զրո է")
        zero = tex("=0", 40).next_to(det, RIGHT, buff=0.14)
        self.panel.append(zero)
        self.drop.go(1.0, 1.9)
        self.play(FadeIn(zero), *self.case(None), run_time=0.6)      # from here on the two lines are not skew
        self.until_phrase("նույն հարթության մեջ են")
        self.play(*[g.op.animate(rate_func=there_and_back).set_value(0.3) for g in (low, high)], run_time=0.9)
        self.until_phrase("հատվում են")
        point = s.dot(FOOT, INK, 0.1, glow=1.2)
        s.flash(FOOT)
        self.play(point.show(), run_time=0.6)
        self.finish_beat()
        self.gone = [low, high, point]

    # ================================================================ from which side

    def b_any(self):
        self.beat("any")
        s = self.s
        centre = np.array([1.75, 2.25, 0.2])
        along = unit([1.0, 1, 0])
        s.fly(3.2, phi=64, theta=-170, zoom=0.60, look=(1.4, 1.9, 0.2), at=(-1.3, 0.0), right=7.05, low=-3.6)
        self.conf.go(6.0, 2.6, delay=0.3)                            # and our two lines
        s.sunk.set_value(0.0)                                        # the grid is off: no step where the lines pass the floor
        self.play(*[g.hide() for g in self.gone], *self.clear_panel(), run_time=0.3)
        self.until_phrase("ո՞ր կողմից նայենք")
        self.play(s.grid.to(0.8), self.axes3.show(), run_time=0.8)
        self.wait(max(0.1, self.conf.moves[-1][1] - self.renderer.time))
        self.play(self.mc.show(), *self.names("M", "C"), run_time=0.6)
        # the eye stands in the plane of the direction vectors and looks at its middle
        angle, far = ValueTracker(88.0), 7.2
        way = lambda: np.array([*(-np.sin(np.radians(angle.get_value())) * along[:2]), np.cos(np.radians(angle.get_value()))])
        root = centre - 1.05 * along                                 # between the two lines on the screen
        sight = s.seg(lambda: root + (far - 0.8) * way(), root, INK, 3, dashes=21)
        sign = s.tag(eye(), lambda: root + far * way(), (0, 0))
        self.play(sign.show(), sight.to(0.8), *self.case("ours"), run_time=0.8)
        self.until_phrase("հարթության մեջ ընտրենք")
        part = ValueTracker(0.0)                                     # 0 one plane in the middle, 1 a plane through each line

        def plane(shift, color, alpha, edge):
            h1, h2, c = 4.2 * along, 3.6 * UPZ, centre - 1.2 * UPZ
            return s.face(lambda: [c + part.get_value() * shift + v for v in (-h1 - h2, h1 - h2, h1 + h2, h2 - h1)],
                          color, alpha, edge=edge, lines=3)
        middle = plane(np.zeros(3), INK, 0.10, 0.45)
        walls = [plane(v, c, 0.14, 0.5) for v, c in ((np.array([-0.75, 0.75, 0]), BLUE), (np.array([0.75, -0.75, 0]), ORANGE))]
        both = [s.arrow(root, root + 2.4 * unit(d), c, 7, tip=0.26) for d, c in ((D1, BLUE), (D2, ORANGE))]
        names = [s.tag(tex(n, 34, c), root + 2.4 * unit(d), sh) for n, d, c, sh in
                 (("d_1", D1, BLUE, (-0.27, 0.1)), ("d_2", D2, ORANGE, (0.29, 0.1)))]
        self.play(middle.show(), run_time=0.6)
        self.play(*[v.grow() for v in both], *[n.show() for n in names], run_time=0.6)
        self.play(angle.animate.set_value(40.0), run_time=1.2)
        self.until_phrase("զուգահեռ չէ ուղիղներից ոչ մեկին")
        bad = [s.seg(root - 3.4 * unit(d), root + 3.4 * unit(d), c, 3.5, dashes=17) for d, c in ((D1, BLUE), (D2, ORANGE))]
        self.play(*[b.show() for b in bad], run_time=0.6)
        self.play(angle.animate.set_value(58.0), run_time=1.0)
        self.until_phrase("նայենք այդ ուղղությամբ")
        # the plane comes apart into one plane through each line; the camera takes the place of the eye and sees both edge-on
        # it arrives with «Էնն ուղղահայաց է», when the lines are to be parallel
        s.fly(max(3.4, self.cue("Էնն ուղղահայաց է", lead=0.0)), delay=0.2, phi=58, theta=-135, zoom=1.12,
              look=tuple((M + C) / 2), at=(-1.6, -0.75), persp=0.0)
        self.play(*[b.hide() for b in (*bad, *both, *names)], run_time=0.3)
        self.play(part.animate.set_value(1.0), middle.hide(), *[w.show() for w in walls], sight.hide(), run_time=1.1)
        self.play(sign.hide(), run_time=0.4)
        self.until_phrase("առանց հեռանկարի")
        w17 = put(words(W["projection"], 27), 2.6, 2.5, 4.1)
        self.play(*self.rows(w17), run_time=0.7)
        self.until_phrase("Էնն ուղղահայաց է")
        n = s.arrow(M, M + 1.32 * (C - M), INK, 6.5, tip=0.3, glow=0.6)
        n_name = s.tag(tex("n", 46), M + 1.32 * (C - M), (0.28, 0.0))
        self.play(*self.names("M", "C", show=False), n.grow(), n_name.show(), run_time=1.0)
        self.until_phrase("իր իսկական երկարությամբ")
        size = s.tag(tex(r"\frac{3}{\sqrt2}", 48), (M + C) / 2, (0.0, 0.72))
        self.play(n.hide(), n_name.hide(), *self.names("M", "C"), size.show(),
                  self.mc.op.animate(rate_func=there_and_back).set_value(0.35), run_time=1.2)
        self.until_phrase("երկու ուղղին էլ ուղղահայաց")
        up = lambda: s.view.rot()[1]                                 # in the plane of each line, straight up on the screen
        flat = [s.right_angle(M, up, C - M, 0.30), s.right_angle(C, up, M - C, 0.30)]
        points = [s.dot(p, c, 0.055, glow=0.4, vignette=True) for k in range(1, 6) for p, c in ((blue(-2.5 + 0.5 * k), BLUE), (orange(0.2 * k), ORANGE))]
        self.play(*[f.show() for f in flat], *[w.to(0.4) for w in walls], *[p.show() for p in points], run_time=0.8)
        # the turntable: the space turns about MC (the points run along the lines); the two lines and MC do not move
        turn = max(6.0, self._beat_end - self.renderer.time + 2.6)
        s.fly(turn, phi=0)
        still = self.renderer.time + turn + 1.3                      # after the voice: the end of the turn and a rest
        self.until_phrase("Վերևից նայելն")
        case = put(tex("d_2-2d_1=(0,0,2)", 38, MUTED), 2.6, 1.2)
        self.play(*self.rows(case), run_time=0.8)
        self.finish_beat()
        self.wait(still - self.renderer.time)
        self.gone = [*walls, *flat, size, *points]

    # ================================================================ takeaway, tasks

    def b_takeaway(self):
        self.beat("takeaway")
        s = self.s
        frame = box(13.0, 5.95).move_to([0, 0.27, 0])
        self.allow_overlap(frame)                                    # the small pictures stand inside it
        self.play(s.master.animate.set_value(0.0), *self.clear_panel(), *self.case(None), FadeIn(frame), run_time=0.6)
        for g in self.gone:
            g.op.set_value(0.0)
        x0, minis = -5.0, []
        for y, state in ((2.35, dict(phi=90, theta=-90, zoom=0.42, look=tuple(MID))),
                         (0.6, dict(phi=62, theta=-172, zoom=0.30, look=(-0.2, 0.4, -2.4))),
                         (-1.45, dict(phi=55, theta=-135, zoom=0.46, look=tuple((M + C) / 2 + [0.3, 0.3, 0.6])))):
            m = Stage(self, weight=0.62, soft=(0.6, 0.6, 0.45, 0.45), left=x0 - 1.35, right=x0 + 1.35, low=y - 0.85,
                      top=y + 0.85, at=(x0, y), **state)
            m.pair(lambda: self.line_now(0), lambda: self.line_now(1))
            m.halo.set_value(0.0)
            m.master.set_value(0.0)
            m.grid.op.set_value(0.0)
            for g in m.lines:
                g.sail.set_value(0.0)
                g.shadow.set_value(0.0)
            minis.append(m)
        for p, c in ((P1, BLUE), (P2, ORANGE)):
            minis[0].dot(p, c, 0.075, glow=0.9).now()
        apart = minis[0].seg(P1, P2, INK, 3.6, dashes=5)
        for m in minis[1:]:
            m.seg(M, C, INK, 7, glow=0.9).now()
        minis[1].right_angle(M, D1, C - M, 0.6).now()
        minis[1].right_angle(C, D2, M - C, 0.6).now()
        tx = -3.3
        t1, t2 = put(label(TAKEAWAY[0], 28), tx, 2.35, 9.4), put(label(TAKEAWAY[1], 28), tx, 0.6, 9.4)
        # the whole card is there from the start, pale; every row lights up with its sentence
        head = put(label(" ".join(W["projection"]), 24, MUTED), tx, -0.55, 9.4)
        t3 = put(label(" ".join(TAKEAWAY[2]), 26), tx, -1.1, 9.4)
        for m in (t1, t2, head, t3):
            m.set_opacity(0.22)
        self.play(*[m.master.animate.set_value(0.22) for m in minis], FadeIn(t1), FadeIn(t2), FadeIn(head), FadeIn(t3), run_time=0.6)
        self.until_phrase("Եթե մեկ կողմից")
        self.play(minis[0].master.animate.set_value(1.0), t1.animate.set_opacity(1.0), run_time=0.8)
        self.until_phrase("դա դեռ չի ապացուցում")
        minis[0].fly(3.4, phi=76, theta=-120)                        # the crossing comes apart once more
        self.wait(0.6)
        self.play(apart.show(), run_time=1.2)
        self.until_phrase("ամենակարճ հատվածն")
        self.play(minis[1].master.animate.set_value(1.0), t2.animate.set_opacity(1.0), run_time=0.8)
        self.until_phrase("առանց հեռանկարի")
        self.play(minis[2].master.animate.set_value(1.0), head.animate.set_opacity(1.0), run_time=0.8)
        self.until_phrase("զուգահեռ են երևում")
        minis[2].fly(5.0, phi=0)                                     # the turntable of `any`
        f = put(tex_parts([r"d=\frac{|AC\cdot n|}{|n|},\qquad n=", "d_1", r"\times", "d_2"], 42), tx, -1.98, 9.4)
        f[1].set_color(BLUE)
        f[3].set_color(ORANGE)
        self.play(t3.animate.set_opacity(1.0), run_time=0.7)
        self.play(FadeIn(f), run_time=0.7)
        self.finish_beat()
        self.wait(1.5)
        self.minis, self.card = minis, VGroup(frame, t1, t2, head, t3, f)

    def b_task_ask(self):
        self.beat("task_ask")
        s = self.s = Stage(self, origin=(-0.5, 3.0, 1.0), floor=-5.2, soft=(1.6, 1.4, 1.2, 1.1), phi=70, theta=200, zoom=0.44,
                           look=(-0.5, 3.0, 1.0), at=(-2.8, 0.1), right=2.1, top=3.3)
        s.pair(lambda: (Q1, U, -11.0, 7.0), lambda: (Q2, V, -3.0, 5.5))
        s.centre = np.array([-0.5, 3.0])
        for g in s.lines:
            g.sail.set_value(0.0)
            g.shadow.set_value(0.0)
        s.master.set_value(0.0)
        s.gizmo().now()
        # phi 70, theta 200 to 160: far from every direction that shows the distance (check_numbers.py)
        s.fly(12.0, theta=160)
        self.play(*[m.master.animate.set_value(0.0) for m in self.minis], FadeOut(self.card), run_time=0.3)
        self.until_phrase("ձեր հերթը")
        head = put(label(W["your_turn"], 34), PANEL, 2.75)
        self.play(s.master.animate.set_value(1.0), *self.rows(head), run_time=0.6)
        self.until_phrase("ևս երկու խաչվող ուղիղ")
        f1 = put(tex("(9,-2,0)+t\\,(4,-3,1)", 38, BLUE), PANEL, 1.85)
        f2 = put(tex("(0,-7,2)+r\\,(-2,9,2)", 38, ORANGE), PANEL, 1.2)
        self.play(*self.rows(f1, f2), run_time=0.8)
        self.until_phrase("դիտման մի ուղղություն")
        w1 = put(words(W["find_view"], 27), PANEL, 0.15)
        self.play(*self.rows(w1), run_time=0.7)
        self.until_phrase("հաշվեք դրանց հեռավորությունը")
        w2 = put(words(W["compute"], 27), PANEL, -0.95)
        self.play(*self.rows(w2), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        stop = put(VGroup(pause_icon(INK), label(PAUSE, 26)).arrange(RIGHT, buff=0.25), PANEL, -2.1, 3.7)
        self.play(*self.rows(stop), run_time=0.5)
        self.finish_beat()
        self.think([stop.get_right()[0] + 0.45, stop.get_y(), 0])
        self.task_lines = (f1, f2)

    def b_task_view(self):
        self.beat("task_view")
        s = self.s
        self.play(*self.clear_panel(*self.task_lines), run_time=0.4)
        s.fly(max(8.0, self.cue("Նայում ենք այս ուղղությամբ")), theta=154)           # slowly, already towards the answer
        self.until_phrase("հորիզոնական ուղղություն")
        g1 = put(tex_parts(["u=(4,-3,", "1", ")"], 40, BLUE), PANEL, 0.35)
        g2 = put(tex_parts(["v=(-2,9,", "2", ")"], 40, ORANGE), PANEL, -0.3)
        self.play(*self.rows(g1, g2), run_time=0.8)
        self.until_phrase("մեկ և երկու են")
        self.play(*pulse(g1[1], g2[1], s=1.6), run_time=1.1)
        self.until_phrase("առաջինի կրկնապատիկից")
        g3 = put(tex_parts(["2", "u", "-", "v", "=(10,-15,", "0", ")"], 42), PANEL, -1.25)
        g3[1].set_color(BLUE)
        g3[3].set_color(ORANGE)
        self.panel.append(g3)
        self.play(FadeIn(g3[:2], shift=UP * 0.08), *pulse(g1, s=1.08), run_time=0.8)
        self.until_phrase("հանենք երկրորդը")
        self.play(FadeIn(g3[2:4], shift=UP * 0.08), *pulse(g2, s=1.08), run_time=0.8)
        self.until_phrase("ստանում ենք տասը")
        self.play(FadeIn(g3[4:], shift=UP * 0.08), run_time=0.8)
        self.until_phrase("զրո։")
        self.play(*pulse(g3[5], s=1.6), run_time=0.9)
        self.until_phrase("Նայում ենք այս ուղղությամբ")
        s.fly(4.0, phi=90, theta=123.69)
        self.play(*pulse(g3[4], g3[5], g3[6], s=1.12), run_time=1.0)
        self.finish_beat()

    def b_task_answer(self):
        self.beat("task_answer")
        s = self.s
        self.play(*self.clear_panel(), run_time=0.6)
        self.until_phrase("Վեկտորական արտադրյալը")
        h1 = put(tex_parts(["u", r"\times", "v", "=(-15,-10,30)"], 40), PANEL, 2.6)
        h1[0].set_color(BLUE)
        h1[2].set_color(ORANGE)
        self.play(*self.rows(h1), run_time=0.8)
        self.until_phrase("հնգապատիկն է", lead=1.2)
        h0 = tex(r"=5\cdot(-3,-2,6)", 40)
        h0.move_to([h1[3].get_left()[0] + h0.width / 2, 2.0, 0])
        self.play(*self.rows(h0), run_time=0.8)
        self.until_phrase("կարճ վեկտորը")
        h2 = put(tex("m=(-3,-2,6)", 40), PANEL, 1.2)
        m = s.arrow(S1, S2, INK, 6.5, tip=0.3, glow=0.6)
        m_name = s.tag(tex("m", 44), S1 + 0.8 * (S2 - S1), s.beside(S1, S2, 0.4))
        self.play(*self.rows(h2), m.grow(), m_name.show(), run_time=0.9)
        self.until_phrase("երկարությունը յոթ է")
        h3 = put(tex("|m|=7", 40), PANEL, 0.6)
        self.play(*self.rows(h3), run_time=0.7)
        join = s.arrow(Q1, Q2, INK, 5, tip=0.26, glow=0.4)
        ends = [s.dot(Q1, BLUE, 0.085, glow=0.6), s.dot(Q2, ORANGE, 0.085, glow=0.6)]
        self.until_phrase("քառասունինն է", lead=2.2)
        self.play(*[e.show() for e in ends], join.grow(), run_time=0.9)
        self.until_phrase("քառասունինն է")
        h4 = put(tex("(-9,-5,2)\\cdot m=", 40), PANEL, -0.2)
        h5 = put(tex("27+10+12=49", 40), PANEL + 0.25, -0.8)
        self.play(*self.rows(h4, h5), run_time=0.8)
        self.until_phrase("բաժանում ենք յոթի")
        h6 = put(tex(r"\frac{49}{7}=7", 48), PANEL, -1.85)
        self.play(*self.rows(h6), run_time=0.8)
        self.until_phrase("հեռավորությունը յոթ է")
        short = s.seg(S1, S2, INK, 7, glow=1.4)
        # along the lines, but in the plane of the screen: the marks keep their true shape
        sq = [s.right_angle(S1, lambda: s.on_screen(-U), S2 - S1, 0.75),
              s.right_angle(S2, lambda: s.on_screen(V), S1 - S2, 0.75)]
        seven = s.tag(tex("7", 52), S1 + 0.72 * (S2 - S1), s.beside(S1, S2, 0.42))
        self.play(m.hide(), m_name.hide(), join.to(0.25), short.grow(), *pulse(h6, s=1.12), run_time=0.8)
        self.play(*[q.show() for q in sq], seven.show(), run_time=0.6)
        self.finish_beat()
        self.wait(1.2)

    def b_question(self):
        self.beat("question")
        old = self.s
        s = Stage(self, origin=(0, 0, 0), phi=60, theta=120, zoom=0.40, look=(1.5, 2.0, 0.0), at=(-3.4, 0.15), right=1.2,
                  top=3.3, low=-2.8)
        s.pair(lambda: (R1, U2, -5.0, 5.0), lambda: (R2, V2, -3.0, 3.0))
        s.grid.op.set_value(0.0)
        for g in s.lines:
            g.sail.set_value(0.0)
            g.shadow.set_value(0.0)
        s.master.set_value(0.0)
        s.gizmo().now()
        self.until_phrase("Եվ մի հարց")
        x = 0.9
        home = put(label(W["home"], 31), x, 2.7, 5.9)
        f1 = put(tex("(-3,6,3)+t\\,(4,-3,2)", 40, BLUE), x, 1.75, 5.9)
        f2 = put(tex("(4,-1,-7)+r\\,(8,-3,3)", 40, ORANGE), x, 1.05, 5.9)
        # one picture dissolves into the other, so the screen is never empty; the words come after the old ones have gone
        out, come = squish_rate_func(linear, 0.0, 0.45), squish_rate_func(linear, 0.45, 1.0)
        self.play(old.master.animate(rate_func=linear).set_value(0.0), s.master.animate(rate_func=linear).set_value(1.0),
                  *[FadeOut(m, rate_func=out) for m in self.panel], *[FadeIn(m, rate_func=come) for m in (home, f1, f2)],
                  run_time=0.9)
        self.panel = []
        self.until_phrase("պատասխանը գրեք մեկնաբանություններում")
        say = put(label(W["comments"], 26, MUTED), x, -1.55, 5.9)
        self.play(FadeIn(say), run_time=0.7)
        self.until_phrase("այս երկու ուղղի հեռավորությունը")
        p1, p2 = put(label(W["end_1"], 24), x, 0.05, 5.9), put(label(W["end_2"], 24), x, -0.6, 5.9)
        p1.scale(p2.height / label(W["end_2"], 24).height, about_edge=LEFT)      # both prompts in the same size
        self.play(FadeIn(p1), run_time=0.7)
        self.until_phrase("դիտման մի ուղղություն")
        self.play(FadeIn(p2), run_time=0.7)
        self.finish_beat()
        self.play(FadeIn(put(words(W["credit_end"], 20, MUTED, buff=0.1), -6.75, -3.45, 13)), run_time=0.8)
        self.wait(2.0)


def smooth_rate(x):
    return float(smooth(x))
