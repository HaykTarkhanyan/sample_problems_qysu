"""Can evidence make a judge less certain? (script: information_theory/evidence/PLAN.md, version 2)
Narration: narration/evidence.hy.json (27 beats); curve, dome, camera, live panel: evidence_stage.py; test shot: evidence_hero.py.

Six suspects and a witness; the entropy curve and where its height comes from; the table of the exercise and five places for
its entropies; question card; one testimony raises the uncertainty, the other ends it; on average it falls (the segment
under the curve, the red gap); always, and the two extremes; the other direction by columns; why entropies add up; three
suspects, the triangle and the dome; the general rule; takeaway; a task; a question for the comments.

Steps (from animations/, Python of the main checkout, every run through tools/non_essential/with_lock.py):
    tools/non_essential/check_anchors.py scenes/evidence_narrated.py narration/evidence.hy.json
    tools/non_essential/draft_narration.py narration/evidence.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/evidence_narrated.py EvidenceNarrated
    NARRATION_DRAFT=1 EVIDENCE_FROM=average EVIDENCE_TO=gap tools/render_check.py scenes/evidence_narrated.py EvidenceNarrated
The whole video is rendered on Google Cloud (cloud/README.md).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arc, Circle, Create, DashedLine, FadeIn, FadeOut, LaggedStart, Line, Rectangle, RoundedRectangle,
    TransformFromCopy, ValueTracker, VGroup, VMobject, config, linear, smooth, there_and_back,
)

from _discrete import BG, fit, label, pause_icon, tex, tex_parts  # noqa: E402
from evidence_stage import (  # noqa: E402
    BIT, BLUE, INK, MUTED, ORANGE, RED, SIDE, Film, Panel, Picture, Tag, edge, entropy, ground, lift,
)

config.video_encoder_options = {**config.video_encoder_options, "crf": "10", "aq-mode": "3",
                                "x264-params": "ipratio=1.0:pbratio=1.0"}       # as in the test shot (evidence_hero.py)

# ---------------------------------------------------------------- the words on the screen (PLAN.md, W1 to W31)
TITLE = "Կարո՞ղ է վկայությունը մեծացնել անորոշությունը"                    # W3
W = {
    "guilty?": "Թիվ 1-ը մեղավո՞ր է",                                     # W1
    "first": "մեղավորն առաջին երեքից է",                                  # W2
    "chance": ("մեղավոր լինելու", "հավանականությունը"),                   # W4
    "uncertainty": "անորոշություն (բիթ)",                                 # W5
    "entropy": "էնտրոպիա",                                               # W6
    "not": "մեղավոր չէ", "is": "մեղավոր է",                               # W7, W8
    "row_a": "առաջին երեքից է", "row_b": "վերջին երեքից է",               # W9, W10
    "joint": "համատեղ բաշխում",                                          # W11
    "how_many": "Քանի՞ էնտրոպիա",                                        # W12
    "changed": ("Ինչպե՞ս փոխվեց", "այս հարցի անորոշությունը"),            # W13
    "who?": "Ո՞վ է մեղավորը",                                            # W14
    "own": "ամեն հարց ունի իր անորոշությունը",                            # W15
    "conditional": "պայմանական էնտրոպիա",                                # W16
    "mutual": "փոխադարձ ինֆորմացիա",                                     # W17
    "concave": "գոգավոր",                                                # W18
    "independent": ("X-ը և Y-ն", "անկախ են"),                            # W19
    "new_case": ("Նոր դեպք՝", "երեք կասկածյալ"),                          # W20
    "your_turn": "Ձեր հերթն է",                                          # W21
    "task_1": ("1. որքա՞ն է A-ի", "հավանականությունը"),                   # W22
    "task_2": "2. որտե՞ղ է միջինը",                                      # W23
    "home": "Մի հարց տանը մտածելու համար",                               # W24
    "comments": "Պատասխանը գրեք մեկնաբանություններում",                  # W25
    "end_1": ("1. կարո՞ղ է մի վկայությունը փոխել", "հավանականությունը, բայց ոչ անորոշությունը"),      # W26
    "credit": ("Վարժություն՝ Ա. Հարությունյանի ինֆորմացիայի", "տեսության դասախոսություններից (L-5, սահիկ 15)"),   # W27
    "check": "ստուգում՝ ութ կասկածյալ",                                  # W28
    "may_err": ("վկան կարող է", "նաև սխալվել"),                           # W29
    "end_2": "2. եթե այո, կառուցեք օրինակ",                              # W30
    "credit_end": ("Հիմնական օրինակը և առաջադրանքը՝ Ա. Հարությունյանի", "ինֆորմացիայի տեսության դասախոսություններից (L-5, սահիկներ 15 և 41)"),
    "bit": "բիթ",
}
PAUSE = "Դադար տվեք և մտածեք"                                            # A98
OPTIONS = ("փոքրացավ", "նույնը մնաց", "մեծացավ")
TAKEAWAY = (("Մեկ կոնկրետ վկայությունը", "կարող է մեծացնել անորոշությունը"), ("Միջինում անորոշությունը չի աճում",),
            ("Որքանով է այն միջինում փոքրանում՝", "փոխադարձ ինֆորմացիան"))

# ---------------------------------------------------------------- places
ZOOM, PX, PY = 1 / 1.1, -1.75, -2.15                                      # the flat picture: 8 wide, one bit is 4 high
RC, RL = 4.93, 3.02                                                      # the right column: its middle, its left edge
STRIP_Y, SLOT_Y = 3.52, -3.05                                            # the five places; the formula of the moment
SLIP_Y = 2.55                                                            # the testimony over the right column
CARDS_Y = (2.0, 0.5)                                                     # the two rows of the six cards
DOME = dict(phi=48, theta=-103, zoom=0.795, persp=0.008, x=-2.5, y=-1.2)
START, TOP, CORNER = np.array([4, 1, 1]) / 6, np.ones(3) / 3, np.array([1.0, 0, 0])
H6 = float(entropy(edge(1 / 6)))
HA = float(entropy(edge(1 / 3)))
HYX1, HY_X = float(entropy(edge(2 / 5))), 5 / 6 * float(entropy(edge(2 / 5)))      # H(Y|X=1), H(Y|X)


first = lambda t: smooth(min(1.0, t / 0.42))                              # in one animation: what goes,
then = lambda t: smooth(max(0.0, (t - 0.42) / 0.58))                      # and what comes only when it has gone


def at(mob, x, y, width=None, left=False):
    """The middle (or the left end) at (x, y), never wider than `width`."""
    if width:
        fit(mob, width)
    return mob.move_to([x + (mob.width / 2 if left else 0), y, 0])


def mixed(text, size=26, color=INK):
    """Armenian text in which X, Y, A, B are the letters of the formulas (A and B blue, as everywhere)."""
    g = label(text, size, color)
    for i, c in enumerate(text.replace(" ", "")):
        if c in "XYAB":
            old = g.submobjects[i]
            g.submobjects[i] = tex(c, 40, BLUE if c in "AB" else color).scale_to_fit_height(old.height).move_to(old)
    return g


def words(lines, size=26, color=INK, buff=0.12, left=True):
    lines = (lines,) if isinstance(lines, str) else lines
    g = VGroup(*[mixed(t, size, color) for t in lines])
    return g.arrange(DOWN, buff=buff, aligned_edge=LEFT) if left else g.arrange(DOWN, buff=buff)


def pulse(*mobs, s=1.18):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def cross(size=0.13, color=INK):
    return VGroup(Line([-size, -size, 0], [size, size, 0]), Line([-size, size, 0], [size, -size, 0])).set_stroke(color, 4.5)


def panel_box(w, h, color=MUTED, fill=0.96):
    return RoundedRectangle(corner_radius=0.14, width=w, height=h, stroke_color=color, stroke_width=2.5).set_fill(BG, opacity=fill)


class Person(VGroup):
    """A plain figure: head, body, a number on it. look(1) is present, look(0) is out of the question."""

    def __init__(self, n=None, h=1.8, color=INK):
        super().__init__()
        self.h, w, b = h, 0.60 * h, 0.55 * h
        t = np.linspace(np.pi, 0, 25)
        arch = np.column_stack([w / 2 * np.cos(t), b - 0.36 * h + 0.36 * h * np.sin(t), 0 * t])
        body = VMobject(stroke_color=color, stroke_width=2.2 + h).set_points_as_corners([[-w / 2, 0, 0], *arch, [w / 2, 0, 0], [-w / 2, 0, 0]])
        head = Circle(radius=0.185 * h, color=color, stroke_width=2.2 + h).move_to([0, 0.80 * h, 0])
        self.add(body, head)
        for m in (body, head):
            m.set_fill(color, opacity=0.14)
        if n is not None:
            self.add(tex(rf"\mathbf{{{n}}}", 40, color).scale_to_fit_height(0.25 * h).move_to([0, 0.25 * h, 0]))
        self.color_in = color

    def look(self, k):
        c = self.color_in if k > 0.3 else MUTED
        for m in self.submobjects[:2]:
            m.set_stroke(c, opacity=0.28 + 0.72 * k).set_fill(c, opacity=0.03 + 0.11 * k)
        for m in self.submobjects[2:]:
            m.set_fill(c, opacity=0.3 + 0.7 * k)
        return self

    def stand(self, x, y, h=None):
        if h:
            self.scale_to_fit_height(h)
        return self.move_to([x, y, 0], aligned_edge=DOWN)


class Slip(VGroup):
    """The testimony on paper: closed, or open with its words, with its letter in front when the table has named it."""

    def __init__(self, text=None, size=26, w=None, name=None):
        super().__init__()
        if text is None:
            r = RoundedRectangle(corner_radius=0.06, width=0.95, height=0.62, stroke_color=BLUE, stroke_width=3).set_fill(BG, opacity=1)
            fold = VMobject(stroke_color=BLUE, stroke_width=3).set_points_as_corners([[-0.475, 0.31, 0], [0, -0.03, 0], [0.475, 0.31, 0]])
            self.add(r, fold)
        else:
            t = label(text, size)
            if name:
                t = VGroup(tex(name, 40, BLUE), t).arrange(RIGHT, buff=0.22)
            self.add(RoundedRectangle(corner_radius=0.08, width=(w or t.width + 0.5), height=t.height + 0.36, stroke_color=BLUE,
                                      stroke_width=3).set_fill(BG, opacity=1), t)


class PlayCard(VGroup):
    """One equally likely case: who is guilty, and in the corner what the witness says."""

    def __init__(self, n, y, prob=False, down=False, h=1.3):
        super().__init__()
        w = 0.72 * h
        frame = RoundedRectangle(corner_radius=0.09, width=w, height=h, stroke_color=INK, stroke_width=2.4).set_fill(BG, opacity=1)
        self.add(frame)
        if down:
            self.add(*[Line([-w / 2 + 0.13, k * h / 6, 0], [w / 2 - 0.13, k * h / 6, 0], stroke_width=2, color=MUTED) for k in (-1.6, -0.8, 0, 0.8, 1.6)])
            return
        self.add(tex(rf"\mathbf{{{n}}}", 46, INK).move_to([-0.06 * h, (0.08 if prob else -0.10) * h, 0]))
        self.add(tex(y, 30, BLUE).move_to([w / 2 - 0.19, h / 2 - 0.2, 0]))
        if prob:
            self.add(tex(r"\tfrac16", 32, MUTED).move_to([0, -h / 2 + 0.26, 0]))

    def lit(self, v=0.45):
        """The face lights up. Animate the card as a whole: an animated frame alone is drawn over its own digits."""
        self[0].set_fill(INK, opacity=v)
        return self


class Joint:
    """The joint table. Every part is a mobject of its own: cells (row, column), numbers, heads, totals."""
    NUM = {("A", 0): r"\tfrac13", ("A", 1): r"\tfrac16", ("B", 0): r"\tfrac12", ("B", 1): "0"}
    TOT = {"A": r"\tfrac12", "B": r"\tfrac12", 0: r"\tfrac56", 1: r"\tfrac16"}

    def __init__(self, x, y, cw, ch, hw, size=46, head=24, long=False, tw=0.95):
        """(x, y): the upper left corner of the cell (A, 0); hw: room on the left for the names of the rows."""
        self.cw, self.ch, self.x, self.y = cw, ch, x, y
        self.cell, self.num, self.total, self.heads = {}, {}, {}, []
        for i, r in enumerate("AB"):
            for c in (0, 1):
                m = Rectangle(width=cw, height=ch, stroke_color=MUTED, stroke_width=2).move_to(self.centre(r, c))
                self.cell[r, c] = m
                self.num[r, c] = tex(self.NUM[r, c], size).move_to(m)
            name = tex(r, 40, BLUE)
            if long:
                name = VGroup(name, label(W["row_a" if r == "A" else "row_b"], 24)).arrange(RIGHT, buff=0.2)
            self.heads.append(name.move_to([x - 0.2, y - (i + 0.5) * ch, 0], aligned_edge=RIGHT))
            self.total[r] = tex(self.TOT[r], size - 4, MUTED).move_to([x + 2 * cw + tw / 2, y - (i + 0.5) * ch, 0])
        for c, k in ((0, "not"), (1, "is")):
            self.heads.append(label(W[k], head).move_to([x + (c + 0.5) * cw, y + 0.32, 0]))
            self.total[c] = tex(self.TOT[c], size - 4, MUTED).move_to([x + (c + 0.5) * cw, y - 2 * ch - 0.42, 0])

    def centre(self, r, c):
        return np.array([self.x + (c + 0.5) * self.cw, self.y - ("AB".index(r) + 0.5) * self.ch, 0])

    def parts(self, totals=True):
        return [*self.cell.values(), *self.num.values(), *self.heads, *(self.total.values() if totals else ())]

    def row(self, r):
        i = "AB".index(r)
        return [self.cell[r, 0], self.cell[r, 1], self.num[r, 0], self.num[r, 1], self.heads[i]]


class Bar(VMobject):
    """A box from height lo to hi (bits) between x0 and x1, on the scale of a chart."""

    def __init__(self, chart, x0, x1, lo, hi, color, fill=0.35, width=2.6):
        super().__init__(stroke_color=color, stroke_width=width)
        self.set_fill(color, opacity=fill)
        self.v = [ValueTracker(float(k)) for k in (x0, x1, lo, hi)]
        self.chart = chart

        def redo(m):
            x0, x1, lo, hi = (k.get_value() for k in self.v)
            y0, y1 = chart.y(lo), chart.y(max(hi, lo + 1e-3))
            m.set_points_as_corners([[x0, y0, 0], [x1, y0, 0], [x1, y1, 0], [x0, y1, 0], [x0, y0, 0]])
        redo(self)
        self.add_updater(redo)

    def to(self, x0=None, x1=None, lo=None, hi=None):
        return [k.animate.set_value(v) for k, v in zip(self.v, (x0, x1, lo, hi)) if v is not None]

    def set(self, x0=None, x1=None, lo=None, hi=None):
        for k, v in zip(self.v, (x0, x1, lo, hi)):
            if v is not None:
                k.set_value(v)
        return self

    def mid(self, dx=0.0, dy=0.0):
        x0, x1, lo, hi = (k.get_value() for k in self.v)
        return np.array([(x0 + x1) / 2 + dx, (self.chart.y(lo) + self.chart.y(hi)) / 2 + dy, 0])

    def top(self, dx=0.0, dy=0.0):
        x0, x1, _, hi = (k.get_value() for k in self.v)
        return np.array([(x0 + x1) / 2 + dx, self.chart.y(hi) + dy, 0])


class Chart:
    """Bits as heights, as in the curve: one upright scale for all bars of the beats `column` to `both`."""

    def __init__(self, x, base, unit):
        self.x, self.base, self.unit = x, base, ValueTracker(unit)

    def y(self, bits):
        return self.base + bits * self.unit.get_value()

    def axis(self, scene, right, top=1.62):
        line = VGroup(Line([self.x, self.base, 0], [self.x, self.base + top * self.unit.get_value(), 0], color=MUTED, stroke_width=2.6),
                      Line([self.x, self.base, 0], [right, self.base, 0], color=MUTED, stroke_width=2.6))
        one = VGroup(tex("1", 32, MUTED), label(W["bit"], 22, MUTED)).arrange(DOWN, buff=0.06)
        tick = Line([-0.08, 0, 0], [0.08, 0, 0], color=MUTED, stroke_width=2.6)
        tick.add_updater(lambda m: m.move_to([self.x, self.y(1), 0]))
        one.add_updater(lambda m: m.move_to([self.x - 0.44, self.y(1) - 0.1, 0]))
        for m in (tick, one):
            m.update(0)
        return [line, tick, one]


class Strip:
    """The five places for the five entropies, open from `count` to `both`. Under the two conditional ones: what they are
    made of, two rows and two columns."""
    NAMES = ("H(X)", "H(Y)", "H(X,Y)", r"H(X\,|\,Y)", r"H(Y\,|\,X)")

    def __init__(self):
        self.box, self.name, self.value, self.marks = [], [], [None] * 5, {}
        for i, s in enumerate(self.NAMES):
            x = -5.45 + 2.73 * i
            self.name.append(tex(s, 29, MUTED).move_to([x - 0.1, STRIP_Y, 0], aligned_edge=RIGHT))
            self.box.append(RoundedRectangle(corner_radius=0.08, width=1.2, height=0.46, stroke_color=MUTED, stroke_width=2).move_to([x + 0.6, STRIP_Y, 0]))
            if i > 2:
                size, step = ((0.44, 0.07), DOWN * 0.13) if i == 3 else ((0.07, 0.2), RIGHT * 0.15)
                self.marks[i] = VGroup(*[Rectangle(width=size[0], height=size[1], stroke_color=MUTED, stroke_width=1.6).shift(k * step) for k in (0, 1)])
                self.marks[i].move_to([x - 0.58, STRIP_Y - 0.38, 0])

    def mobs(self):
        return [*self.box, *self.name, *[v for v in self.value if v is not None], *self.marks.values()]

    def fill(self, i, s, color=INK):
        v = tex(s, 31, color).move_to(self.box[i])
        self.value[i] = v
        out = [FadeIn(v), self.box[i].animate.set_stroke(color, opacity=1), self.name[i].animate.set_color(color)]
        return out + ([self.marks[i].animate.set_stroke(color).set_fill(color, opacity=0.8)] if i in self.marks else [])


class EvidenceNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "evidence"
    BEATS = ("hook", "measure", "height", "table", "count", "ask", "rises", "who", "falls", "average", "gap", "always", "extremes",
             "column", "columns", "pair", "chain", "both", "triangle", "dome", "cards", "split", "why", "takeaway", "task_ask",
             "task_answer", "question")

    def construct(self):
        self.build()
        self.run_beats()

    # ================================================================ what stays through many beats

    def build(self):
        self.p = p = Picture(self, zoom=ZOOM, x=PX, y=PY)
        self.gone, self.slot = [], None
        fx = lambda q: lambda dy=0.0: p.dot(ground(edge(q))) + np.array([0, dy, 0])
        tag = lambda mob, place: Tag(self, mob, place)
        self.t = {
            "0": tag(tex("0", 34, MUTED), lambda: fx(0.0)(-0.36)),
            "1": tag(tex("1", 34, MUTED), lambda: fx(1.0)(-0.36 - 0.38 * p["disc"] * np.clip(10 * p.places[1]()[0] - 9, 0, 1))),   # A's weight comes there
            "1/2": tag(tex(r"\tfrac12", 40, MUTED), lambda: fx(0.5)(-0.44)),
            "one": tag(tex("1", 34, MUTED), lambda: p.dot(np.array([[0, 0, BIT]])) + np.array([-0.3, 0, 0])),
            "1/6": tag(tex(r"\tfrac16", 40), lambda: p.spot("old_foot") + np.array([0, -0.46 - 0.24 * p["prop"], 0])),
            "1/3": tag(tex(r"\tfrac13", 40, BLUE), lambda: p.spot("a_foot") + np.array([0, -0.46 - 0.24 * p["disc"], 0])),
            "chance": tag(words(W["chance"], 22, MUTED, 0.07, left=False), lambda: fx(0.755)(-0.5)),
            "uncertainty": tag(label(W["uncertainty"], 22, MUTED), lambda: p.dot(np.array([[0, 0, 1.12 * BIT]])) + np.array([0.55, 0.28, 0])),
            "mean": tag(tex(r"H(X\,|\,Y)", 32, BLUE), lambda: p.spot("mean") + np.array([0.92, -0.27, 0])),
            "A": tag(tex("A", 38, BLUE), lambda: self.outward("a")),
            "B": tag(tex("B", 38, BLUE), lambda: self.outward("b")),
            "0,65": tag(tex(r"0{,}65", 32), lambda: p.spot("old") + np.array([-0.62, 0.16, 0])),
            "0,92": tag(tex(r"0{,}92", 32, BLUE), lambda: p.spot("a") + np.array([-0.62, -0.02, 0])),
        }
        self.allow_overlap(self.t["1/2"].mob)
        self.panel = Panel(self, p.values)

    def outward(self, name):
        """A little off the point A or B, away from the curve; in the dome above it or beside it."""
        p = self.p
        q, d = p.spot(name), (p.places[1] if name == "a" else p.places[2])()
        if p["opened"] > 0.5:
            return q + (np.array([-0.42, 0.02, 0]) if name == "a" else np.array([0.38, 0.12, 0]))
        if name == "b":                                              # left of the corner; higher up on the curve below the
            turn = np.pi * (1.0 + 0.72 * np.clip(d[0] / 0.03, 0, 1))  # segment, so that it is never on the axis of the bits
            return q + 0.40 * np.array([np.cos(turn), np.sin(turn), 0])
        slope = float(np.clip(np.log2(max(d[1], 1e-6) / max(d[0], 1e-6)), -8, 8)) / 2
        return q + 0.36 * np.array([-slope, 1.0, 0]) / np.hypot(slope, 1)

    def furniture(self, *keys, show=True):
        return [self.t[k].show() if show else self.t[k].hide() for k in keys]

    def clear(self, *more, **kw):
        """Animations that take away what the last beats left (self.gone)."""
        out = [FadeOut(m, **kw) for m in (*self.gone, *more)]
        self.gone = []
        return out

    def leave(self, *mobs):
        self.gone += mobs

    def say_slot(self, mob, y=SLOT_Y, width=12.6, x=0.0):
        """The formula of the moment, always in the same place: the old one goes, the new one comes."""
        out = [FadeOut(self.slot, rate_func=first)] if self.slot is not None else []
        new = [] if mob is None else [FadeIn(at(mob, x, y, width), shift=UP * 0.08, **(dict(rate_func=then) if out else {}))]
        self.slot = mob
        return out + new

    def think(self, where, seconds=6.0):
        """The thinking time after a question: a ring fills, then it goes."""
        r = Arc(radius=0.28, start_angle=np.pi / 2, angle=-2 * np.pi, color=INK, stroke_width=7).move_to(where)      # as in the analysis videos
        self.play(Create(r, rate_func=linear), run_time=seconds)
        self.play(FadeOut(r), run_time=0.3)

    def runner(self, *paths, seconds=1.2, color=INK, r=0.1, rate=smooth):
        """A lit point runs along each path (a function of 0..1) while the voice names it, then it goes."""
        k = ValueTracker(0.0)
        dots = [self.glow_dot(f(0.0), color, r).add_updater(lambda m, f=f: m.move_to(f(k.get_value()))) for f in paths]
        self.allow_overlap(*dots)
        self.play(*[FadeIn(m) for m in dots], run_time=0.15)
        self.play(k.animate.set_value(1.0), rate_func=rate, run_time=seconds)
        self.play(*[FadeOut(m) for m in dots], run_time=0.2)

    @staticmethod
    def between(a, b):
        a, b = np.array(a, float), np.array(b, float)
        return lambda t: a + t * (b - a)

    def picture(self, seconds=0.8, **knobs):
        """Bring the flat picture back as it was."""
        return self.p.to(all=1, **knobs)

    # ================================================================ six suspects, the curve

    def b_hook(self):
        self.beat("hook")
        xs = [-4.0 + 1.6 * i for i in range(6)]                          # in the middle; they step aside for the witness
        people = [Person(i + 1).stand(x, -1.35, 2.0).look(0.15) for i, x in enumerate(xs)]
        self.add(*people)
        self.until_phrase("Վեց կասկածյալ կա")
        self.play(LaggedStart(*[m.animate.look(1) for m in people], lag_ratio=0.16), run_time=1.4)
        self.until_phrase("ճիշտ մեկն է մեղավոր")
        ring = RoundedRectangle(corner_radius=0.25, width=1.45, height=2.3, stroke_color=INK, stroke_width=3).move_to([xs[0], -0.34, 0])
        self.allow_overlap(ring)
        self.play(FadeIn(ring), run_time=0.25)
        self.play(ring.animate(rate_func=linear).move_to([xs[5], -0.34, 0]), run_time=1.7)
        self.play(FadeOut(ring), run_time=0.25)
        self.until_phrase("ամեն մեկի")                                    # each of them, one after the other
        self.play(LaggedStart(*[m.animate(rate_func=there_and_back).shift(UP * 0.2) for m in people], lag_ratio=0.3), run_time=min(2.2, self.cue("մեկ վեցերորդ է")))
        self.until_phrase("մեկ վեցերորդ է")
        sixth = [tex(r"\tfrac16", 46).move_to([x, -1.95, 0]) for x in xs]
        self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.08) for m in sixth], lag_ratio=0.2), run_time=1.1)
        self.until_phrase("պատասխանի մեկ հարցի")                          # one question: the others step back
        self.play(*[m.animate.look(0.55) for m in people[1:]], *[m.animate.set_opacity(0.55) for m in sixth[1:]], run_time=0.9)
        self.until_phrase("մեղավո՞ր է թիվ մեկը")
        ask = at(label(W["guilty?"], 32), xs[0] - 0.65, 1.65, left=True)
        self.play(people[0].animate.scale(1.2, about_edge=DOWN), FadeIn(ask, shift=UP * 0.1), run_time=0.9)
        self.until_phrase("Ավելի շուտ")                                   # rather not: only one sixth
        self.play(*pulse(sixth[0], s=1.7), run_time=0.9)
        self.until_phrase("գալիս է մի վկա")
        aside, near = LEFT * 1.85, 0.9                                   # the row moves left and closes up a little
        xs = [-5.85 + 1.6 * near * i for i in range(6)]
        witness, slip = Person().stand(5.3, -1.35, 2.2), Slip().move_to([3.95, 0.72, 0])
        self.play(*[m.animate.look(1).set_x(x) for m, x in zip(people[1:], xs[1:])], people[0].animate.set_x(xs[0]), ask.animate.shift(aside),
                  *[m.animate.set_opacity(1).set_x(x) for m, x in zip(sixth, xs)], FadeIn(witness, shift=LEFT * 0.8), FadeIn(slip, shift=LEFT * 0.8), run_time=1.1)
        self.until_phrase("մեղավորն առաջին երեքից է")
        paper = Slip(W["first"], 27).move_to([4.05, 1.65, 0])
        self.play(FadeOut(slip, scale=1.3), FadeIn(paper, scale=0.8), run_time=0.7)
        over = VMobject(stroke_color=BLUE, stroke_width=4).set_points_as_corners(
            [[xs[0] - 0.68, 1.12, 0], [xs[0] - 0.68, 1.26, 0], [xs[2] + 0.6, 1.26, 0], [xs[2] + 0.6, 1.12, 0]])
        self.play(Create(over), run_time=0.8)
        self.until_phrase("երեք հոգի դուրս մնացին")
        self.play(*[m.animate.look(0) for m in people[3:]], *[FadeOut(m) for m in sixth[3:]], run_time=0.8)
        self.until_phrase("ավելի վստա՞հ է")
        mark = tex("?", 60).move_to([xs[0], -1.97, 0])
        head = label(TITLE, 36).move_to([0, 3.1, 0])
        self.play(*[FadeOut(m) for m in sixth[:3]], FadeIn(mark), FadeIn(head, shift=UP * 0.1), run_time=0.8)
        self.finish_beat()
        self.wait(0.8)                                                   # the title
        self.one, self.ask1 = people[0], ask
        self.leave(*people[1:], witness, paper, over, mark, head)

    def b_measure(self):
        self.beat("measure")
        p = self.p
        self.until_phrase("Չափենք անորոշությունը")
        self.play(*self.clear(), self.one.animate.stand(RL + 0.42, 1.75, 1.15), self.ask1.animate.scale_to_fit_width(2.75).move_to([RL + 2.3, 2.25, 0]),
                  *p.to(side=1, bits=1), *self.furniture("chance", "uncertainty"), run_time=1.1)
        self.until_phrase("զրո է կամ մեկ")
        ends = [self.glow_dot(p.dot(ground(edge(q)))) for q in (0.0, 1.0)]
        sure = [label(W[k], 24) for k in ("not", "is")]                    # what one knows there; both inside, clear of the axis of the bits
        for m, e, s in zip(sure, ends, (1, -1)):
            m.move_to(e.get_center() + np.array([s * (m.width / 2 + 0.2), 0.45, 0]))
        self.play(*[FadeIn(m, scale=1.6) for m in ends], *self.furniture("0", "1"), *[FadeIn(m, shift=UP * 0.08) for m in sure], run_time=0.8)
        self.until_phrase("անորոշությունը զրո է")
        self.play(*pulse(*ends, s=1.9), run_time=1.0)
        self.until_phrase("մեկ երկրորդ է")                                # a point goes along the axis to one half
        mid = p.dot(ground(edge(0.5)))
        coin = VGroup(Circle(radius=0.3, color=INK, stroke_width=3).set_fill(INK, opacity=0.45), Circle(radius=0.3, color=INK, stroke_width=3)).arrange(RIGHT, buff=0.18)
        coin.move_to(mid + np.array([0, 0.62, 0]))
        top = self.glow_dot(ends[0].get_center())
        self.add(top)
        self.play(top.animate.move_to(mid), *self.furniture("1/2"), run_time=1.0)
        self.until_phrase("երկու պատասխանը")                              # the two answers come to it, equally far
        self.play(*[m.animate.move_to(mid + np.array([s * (m.width / 2 + 0.16), 0.45, 0])) for m, s in zip(sure, (-1, 1))], run_time=1.0)
        self.until_phrase("հավասարահավանական են")
        self.play(*pulse(*sure, s=1.14), run_time=0.9)
        self.until_phrase("համաչափ մետաղադրամի")                         # and become the two sides of the coin
        self.play(*[FadeOut(m, target_position=c, scale=0.3) for m, c in zip(sure, coin)], FadeIn(coin, shift=UP * 0.1, rate_func=then), run_time=0.9)
        self.until_phrase("երկու կողմը")
        for c in coin:
            self.play(*pulse(c, s=1.3), run_time=0.45)
        self.until_phrase("անորոշությունն ամենամեծն է")
        self.play(top.animate.move_to(p.dot(lift(edge(0.5)))), run_time=1.6)
        self.until_phrase("մեկ բիթ")
        across = DashedLine(p.dot(np.array([[0, 0, BIT]])), p.dot(lift(edge(0.5))), color=MUTED, stroke_width=2.5, dash_length=0.12)
        self.play(Create(across), *self.furniture("one"), run_time=0.8)
        self.until_phrase("տալիս են այս կորը")
        self.play(*p.to(drawn=1), run_time=2.0)
        self.play(*[FadeOut(m) for m in (*ends, top, coin, across)], *self.furniture("1/2", show=False), run_time=0.5)
        self.until_phrase("հարցի էնտրոպիան է")
        name = VGroup(label(W["entropy"], 28, ORANGE).move_to([1.75, 1.15, 0]), tex("h(p)", 40, ORANGE).move_to([1.95, 0.6, 0]))
        self.play(FadeIn(name, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("մեկ վեցերորդում է")
        p.flash(lambda: p.spot("old"))
        self.play(*p.to(old=1, stem=1), *self.furniture("1/6"), run_time=0.8)
        self.finish_beat()
        self.leave(name)

    def glow_dot(self, where, color=INK, r=0.085):
        g = VGroup(*[Circle(radius=r * m, stroke_width=0).set_fill(color, opacity=a) for m, a in ((3.2, 0.06), (2.5, 0.08), (1.9, 0.12), (1.4, 0.2))],
                   Circle(radius=r, stroke_width=0).set_fill(color, opacity=1))
        return g.move_to(where)

    def b_height(self):
        self.beat("height")
        p = self.p
        left, z = -6.3, 0.42
        self.play(*self.clear(self.one, self.ask1), *self.furniture("chance", "uncertainty", show=False), run_time=0.4)
        self.until_phrase("այս բարձրությունը")
        tall = Line(p.spot("old_foot"), p.spot("old"), color=INK, stroke_width=8)
        self.play(Create(tall), run_time=0.8)
        self.play(*p.to(bump_old=1), rate_func=there_and_back, run_time=0.7)
        self.play(FadeOut(tall), run_time=0.3)
        p.view.fly(1.2, zoom=z, x=left + SIDE * z / 2)                    # only now the curve makes room for the bars
        self.play(*p.to(warm=0.6), run_time=1.2)
        # the same scale as the curve on the left
        ch = Chart(0, PY, BIT * z)
        x0, full, s6, s65 = 0.35, 5.7, np.log2(6), np.log2(6 / 5)
        ground_line = Line([x0 - 0.35, PY, 0], [x0 + full + 0.35, PY, 0], color=MUTED, stroke_width=2.6)
        rare, likely = Bar(ch, 0.75, 1.95, 0, 0, INK, 0.22), Bar(ch, 3.6, 4.8, 0, 0, INK, 0.22)
        n1, n2 = label(W["is"], 24).move_to([1.35, PY - 0.95, 0]), label(W["not"], 24).move_to([4.2, PY - 0.95, 0])
        w1, w2 = tex(r"\tfrac16", 40).move_to([1.35, PY - 0.42, 0]), tex(r"\tfrac56", 40).move_to([4.2, PY - 0.42, 0])      # first how likely, then the width
        self.until_phrase("այնքան շատ է այն զարմացնում")
        self.play(*[FadeIn(m) for m in (ground_line, rare, likely, n1, n2, w1, w2)], run_time=0.4)
        self.play(*rare.to(hi=s6), *likely.to(hi=s65), run_time=1.2)
        light = lambda *bars: [b.animate(rate_func=there_and_back).set_fill(INK, opacity=0.62) for b in bars]
        self.until_phrase("Չափենք զարմանքը")                              # the height is the surprise: it is measured along the edge
        rule = [Line([x, PY, 0], [x, ch.y(v), 0], color=INK, stroke_width=9) for x, v in ((0.75, s6), (3.6, s65))]
        self.play(*[Create(m) for m in rule], run_time=0.9)
        self.play(*[FadeOut(m) for m in rule], run_time=0.25)
        self.until_phrase("մեկը բաժանենք")
        what = VGroup(tex_parts((r"\log_2", r"\frac{1}{p}"), 46), tex("p>0", 34, MUTED)).arrange(DOWN, buff=0.25).move_to([5.75, 2.2, 0])
        log, share_ = what[0]
        d1 = tex(r"1:\tfrac16=6", 38).next_to(rare, RIGHT, buff=0.2).align_to(rare, UP)
        d2 = tex(r"1:\tfrac56=\tfrac65", 38).next_to(likely, UP, buff=0.18)
        self.play(FadeIn(share_), FadeIn(what[1]), run_time=0.6)
        self.until_phrase("հավանականության վրա")                          # the probabilities under the bars go into the division
        self.play(*pulse(w1, w2, s=1.6), run_time=0.7)
        self.play(FadeIn(d1, shift=UP * 0.08), FadeIn(d2, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("երկու հիմքով լոգարիթմը")
        self.play(FadeIn(log, shift=RIGHT * 0.15), run_time=0.7)
        self.until_phrase("պատասխանի զարմանքը")
        self.play(*light(rare), run_time=1.0)
        self.until_phrase("լոգարիթմ վեց է")
        v1 = tex(r"\log_2 6\approx 2{,}58", 38).next_to(rare, RIGHT, buff=0.2).align_to(rare, UP)
        self.play(FadeOut(d1, rate_func=first), FadeIn(v1, shift=UP * 0.08, rate_func=then), run_time=0.8)
        self.until_phrase("պատասխանինը")
        self.play(*light(likely), run_time=0.9)
        self.until_phrase("լոգարիթմ վեց հինգերորդ")
        v2 = tex(r"\log_2\tfrac65\approx 0{,}26", 38).next_to(likely, UP, buff=0.18)
        self.play(FadeOut(d2, rate_func=first), FadeIn(v2, shift=UP * 0.08, rate_func=then), run_time=0.8)
        self.until_phrase("միջին զարմանքն է")
        self.play(*light(rare, likely), run_time=1.0)
        self.until_phrase("կշիռը մեկ վեցերորդ է")
        self.play(*pulse(w1, s=1.4), run_time=0.6)
        self.play(*rare.to(x0=x0, x1=x0 + full / 6), n1.animate.set_x(x0 + full / 12), w1.animate.set_x(x0 + full / 12),
                  v1.animate.shift(LEFT * (1.95 - x0 - full / 6)), run_time=0.9)
        self.until_phrase("հինգ վեցերորդ")
        middle = x0 + full * 7 / 12
        self.play(*likely.to(x0=x0 + full / 6, x1=x0 + full), *[m.animate.set_x(middle) for m in (n2, w2, v2)], run_time=0.9)
        self.until_phrase("Ստացվում է")
        self.play(FadeOut(v1), FadeOut(v2), *rare.to(hi=H6), *likely.to(hi=H6), run_time=1.5)
        level = DashedLine(p.spot("old") + RIGHT * 0.14, [x0 + full + 0.3, p.spot("old")[1], 0], color=INK, stroke_width=2.6, dash_length=0.12)
        sum_ = tex(r"\tfrac16\cdot\log_2 6+\tfrac56\cdot\log_2\tfrac65\approx 0{,}65", 42).move_to([x0 + full / 2, 0.35, 0])
        self.play(Create(level), FadeIn(sum_, shift=UP * 0.08), *p.to(bump_old=0), run_time=0.9)
        self.finish_beat()
        self.wait(0.6)
        self.leave(rare, likely, ground_line, n1, n2, w1, w2, level, sum_, log, share_, what[1])

    # ================================================================ the table, the five places, the question

    def b_table(self):
        self.beat("table")
        p = self.p
        t = self.table = Joint(-3.05, 1.65, 2.55, 1.45, 3.5, long=True)
        self.play(*self.clear(), *p.to(all=0), *self.furniture("0", "1", "one", "1/6", show=False), run_time=0.5)
        self.play(*[FadeIn(m) for m in t.cell.values()], run_time=0.5)
        names = VGroup(tex("X=1", 30, MUTED).move_to([t.centre("A", 0)[0], 2.5, 0]), tex("X=2", 30, MUTED).move_to([t.centre("A", 1)[0], 2.5, 0]))
        x = VGroup(tex("X", 44), label(W["guilty?"], 26)).arrange(RIGHT, buff=0.3).move_to([t.x + t.cw, 3.15, 0])
        self.until_phrase("նշանակենք իքս")
        self.play(FadeIn(x), *[FadeIn(m) for m in t.heads[2:]], FadeIn(names), run_time=0.9)
        self.until_phrase("վկայությունը՝ իգրեկ")
        y = tex("Y", 44, BLUE).move_to([-6.55, 2.05, 0])
        witness, paper = Person().stand(4.65, 0.55, 1.75), fit(Slip(W["first"], 24), 4.2).move_to([4.65, -0.05, 0])
        self.play(FadeIn(y), FadeIn(witness), FadeIn(paper), run_time=0.7)
        self.until_phrase("դեռ չենք լսել")
        closed = Slip().move_to([4.65, -0.05, 0])
        self.play(FadeOut(paper, scale=0.6), FadeIn(closed), run_time=0.7)
        self.until_phrase("կարող է ասել ա")
        ya, yb = (tex(f"Y={k}", 26, MUTED).next_to(h, DOWN, buff=0.12).align_to(h, RIGHT) for k, h in ((1, t.heads[0]), (2, t.heads[1])))
        self.play(FadeIn(t.heads[0], shift=LEFT * 0.4), FadeIn(ya), run_time=0.7)
        self.until_phrase("կամ բե")
        self.play(FadeIn(t.heads[1], shift=LEFT * 0.4), FadeIn(yb), run_time=0.7)
        self.until_phrase("Ամեն քարտ մեկ դեպք է")
        deck = {k: PlayCard(k, "A" if k < 4 else "B", prob=True, h=1.45).move_to([3.5 + 1.2 * ((k - 1) % 3), 0.95 - 1.6 * ((k - 1) // 3), 0]) for k in range(1, 7)}
        self.play(FadeOut(witness), FadeOut(closed), LaggedStart(*[FadeIn(m, shift=UP * 0.12) for m in deck.values()], lag_ratio=0.12), run_time=1.3)
        self.until_phrase("բաժանվում են չորս վանդակի")
        self.allow_overlap(*deck.values())                              # they fly over the lines of the table
        put = lambda k, r, c, dx: deck[k].animate.scale(0.72).move_to(t.centre(r, c) + np.array([dx, 0, 0]))
        self.play(put(2, "A", 0, -0.42), put(3, "A", 0, 0.42), run_time=0.65)
        self.play(put(1, "A", 1, 0), run_time=0.5)
        self.play(*[put(k, "B", 0, 0.82 * (k - 5)) for k in (4, 5, 6)], run_time=0.65)
        self.until_phrase("մեկը դատարկ է մնում")
        nil = tex(r"0\cdot\log_2 0=0", 30, MUTED).next_to(t.cell["B", 1], RIGHT, buff=0.3)
        self.play(FadeIn(t.num["B", 1], scale=1.5), t.cell["B", 1].animate(rate_func=there_and_back).set_stroke(INK, 5), FadeIn(nil), run_time=0.9)
        self.until_phrase("վերջին երեքի մեջ")                             # 4, 5, 6: no number 1 among them
        self.play(LaggedStart(*[m.animate(rate_func=there_and_back).shift(UP * 0.1) for m in (deck[4], deck[5], deck[6])], lag_ratio=0.35), run_time=1.5)
        self.until_phrase("դրանց գումարը մեկ է")
        self.play(*[FadeOut(deck[k], scale=0.7, target_position=t.centre(r, c)) for k, r, c in ((1, "A", 1), (2, "A", 0), (3, "A", 0), (4, "B", 0), (5, "B", 0), (6, "B", 0))],
                  *[FadeIn(t.num[q]) for q in (("A", 0), ("A", 1), ("B", 0))], *self.say_slot(tex(r"\tfrac13+\tfrac16+\tfrac12+0=1", 46), y=-2.3, x=t.x + t.cw), run_time=1.0)
        self.until_phrase("համատեղ բաշխում է")
        name = at(VGroup(tex(r"\checkmark", 40), label(W["joint"], 30)).arrange(RIGHT, buff=0.2), 4.65, 0.95, 4.2)
        credit = self.credit = words(W["credit"], 22, MUTED, 0.09)
        at(credit, 6.85 - credit.width, -3.35, left=True)
        self.play(FadeIn(name, shift=UP * 0.08), FadeIn(credit), run_time=0.7)
        self.finish_beat()
        self.wait(0.8)                                                   # the name «համատեղ բաշխում» and the source
        self.leave(name, nil, x, y, names, ya, yb)
        self.t_big = t

    def b_count(self):
        self.beat("count")
        t = self.t_big
        s = self.strip = Strip()
        self.until_phrase("Քանի՞ էնտրոպիա")
        many = at(label(W["how_many"], 34), 4.65, 0.95, 4.1)
        self.play(*self.clear(), run_time=0.4)
        self.play(FadeIn(many, shift=UP * 0.1), run_time=0.6)
        self.until_phrase("Կգտնենք հինգը")
        self.play(LaggedStart(*[FadeIn(b) for b in s.box], lag_ratio=0.12), run_time=0.8)
        self.until_phrase("իքսինը")
        self.play(FadeIn(s.name[0]), run_time=0.4)
        self.until_phrase("իգրեկինը")
        self.play(FadeIn(s.name[1]), run_time=0.4)
        self.until_phrase("զույգինը")
        self.play(FadeIn(s.name[2]), run_time=0.4)
        self.until_phrase("երկու պայմանական")
        self.play(FadeIn(s.name[3]), FadeIn(s.name[4]), *[FadeIn(m) for m in s.marks.values()], run_time=0.8)
        self.until_phrase("Մեկն արդեն գիտենք")
        self.play(*s.fill(0, r"\approx 0{,}65"), run_time=0.8)
        self.finish_beat()
        self.leave(many, self.credit, *t.parts(totals=False))

    def b_ask(self):
        self.beat("ask")
        p = self.p
        self.until_phrase("Եվ ահա վկայությունը")
        p.view.jump(zoom=0.55, x=-6.2 + SIDE * 0.55 / 2)
        paper = Slip(W["first"], 26).move_to([-3.75, 2.35, 0])
        self.play(*self.clear(), *self.say_slot(None), *p.to(all=1, warm=1), *self.furniture("0", "1", "one", "1/6"), FadeIn(paper, shift=UP * 0.1), run_time=0.8)
        self.until_phrase("ինչպե՞ս փոխվեց")
        q = VGroup(label(W["guilty?"], 32), words(W["changed"], 27, left=False)).arrange(DOWN, buff=0.28)
        rows = VGroup(*[VGroup(tex(f"{i}.", 34), label(o, 30)).arrange(RIGHT, buff=0.25) for i, o in enumerate(OPTIONS, 1)]).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        stop = VGroup(pause_icon(INK), label(PAUSE, 27)).arrange(RIGHT, buff=0.3)
        frame = panel_box(5.9, 5.5).move_to([3.45, -0.12, 0])
        q.move_to([3.45, 1.5, 0])
        rows.move_to([3.2, -0.6, 0])
        at(stop, 2.92, -2.25, 4.1)
        self.play(FadeIn(frame), FadeIn(q), run_time=0.7)
        self.until_phrase("Փոքրացա՞վ")
        self.play(FadeIn(rows[0], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("նույնը մնա՞ց")
        self.play(FadeIn(rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("թե՞ մեծացավ")
        self.play(FadeIn(rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.play(FadeIn(stop), run_time=0.5)
        self.finish_beat()
        self.think([frame.get_right()[0] - 0.62, stop.get_y(), 0])          # on a card: as on the cards of the analysis videos
        self.card, self.rows3 = VGroup(frame, q, stop), rows
        self.paper = paper

    # ================================================================ the two testimonies

    def small_table(self):
        """The table in the right column, under the slip."""
        t = Joint(3.36, 1.55, 1.74, 0.72, 0.5, size=36, head=22)
        return t, [*t.cell.values(), *t.num.values(), *t.heads]

    def row_bar(self, y, parts):
        """A row of the table as one bar: length = probability (1 is 3.4 long)."""
        out, x = [], RC - 1.7
        for v, color, fill in parts:
            m = Rectangle(width=max(3.4 * v, 1e-3), height=0.62, stroke_color=color, stroke_width=2.6).set_fill(color, opacity=fill)
            out.append(m.move_to([x + 1.7 * v, y, 0]))
            x += 3.4 * v
        return out

    def b_rises(self):
        self.beat("rises")
        p = self.p
        r = self.rows3
        self.until_phrase("Մեծացավ")
        yes = tex(r"\checkmark", 46).next_to(r[2], RIGHT, buff=0.3)
        no = [cross().next_to(r[i], RIGHT, buff=0.32) for i in (0, 1)]
        self.play(FadeIn(yes, scale=1.5), *[FadeIn(m) for m in no], r[0].animate.set_opacity(0.4), r[1].animate.set_opacity(0.4), run_time=0.6)
        self.wait(max(0.4, self.cue("ա տողը") - 1.0))                    # time to see the check, as much as the voice leaves
        t, show = self.small_table()
        self.t_small = t
        p.view.fly(1.0, zoom=ZOOM, x=PX)
        named = at(Slip(W["row_a"], 24, name="A"), RC, SLIP_Y, 4.0)        # the testimony is the row A of the table
        self.play(*[FadeOut(m) for m in (self.card, r, yes, *no, self.paper)], *self.furniture("0,65"), run_time=0.5)
        self.paper = named
        self.play(*[FadeIn(m) for m in (named, *show)], run_time=0.5)
        self.until_phrase("ա տողը")
        a = self.row_bar(-0.45, ((1 / 3, INK, 0.12), (1 / 6, BLUE, 0.45)))
        n = [tex(s, 36).move_to(m) for s, m in zip((r"\tfrac13", r"\tfrac16"), a)]
        self.play(*[TransformFromCopy(t.cell["A", c], a[c]) for c in (0, 1)], *[TransformFromCopy(t.num["A", c], n[c]) for c in (0, 1)],
                  *[m.animate.set_opacity(0.3) for m in (t.num["B", 0], t.num["B", 1], t.heads[1])], run_time=0.8)
        self.until_phrase("բաժանենք իր գումարի")
        b = self.row_bar(-0.45, ((2 / 3, INK, 0.12), (1 / 3, BLUE, 0.45)))
        n2 = [tex(s, 36).move_to(m) for s, m in zip((r"\tfrac23", r"\tfrac13"), b)]
        self.play(*[m.animate.become(k) for m, k in zip(a, b)], *[FadeOut(m, target_position=k) for m, k in zip(n, n2)], *[FadeIn(m) for m in n2], run_time=1.2)
        f = VGroup(tex(r"\tfrac13:\tfrac12=\tfrac23", 38), tex(r"\tfrac16:\tfrac12=\tfrac13", 38)).arrange(RIGHT, buff=0.5).move_to([RC, -1.35, 0])
        self.until_phrase("մեկ երկրորդի վրա")
        self.play(FadeIn(f, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Մեղավոր լինելու")                              # which part of the row it is
        self.play(*pulse(n2[1], s=1.3), t.heads[3].animate(rate_func=there_and_back).set_color(BLUE),
                  a[1].animate(rate_func=there_and_back).set_fill(BLUE, opacity=0.95), run_time=1.2)
        self.until_phrase("մեկ վեցերորդից")
        p.flash(lambda: p.spot("old_foot"), INK, 0.6)
        self.play(*pulse(self.t["1/6"].mob, s=1.4), *p.to(bump_old=1), run_time=0.7)
        self.play(*p.to(bump_old=0), run_time=0.4)
        self.until_phrase("դարձավ մեկ երրորդ")
        p.set(a=0)
        p.put(a=1 / 6)
        foot = self.glow_dot(p.spot("old_foot"), BLUE, 0.075)
        self.play(FadeIn(foot), run_time=0.2)
        self.play(foot.animate.move_to(p.dot(ground(edge(1 / 3)))), run_time=0.9)
        third = tex(r"\tfrac13", 40, BLUE).move_to(p.dot(ground(edge(1 / 3))) + np.array([0, -0.46, 0]))
        self.play(FadeIn(third), run_time=0.4)
        self.until_phrase("մոտեցավ մեկ երկրորդին")                        # one half is where the curve is highest
        top = DashedLine(p.dot(ground(edge(0.5))), p.dot(lift(edge(0.5))), color=MUTED, stroke_width=2.6, dash_length=0.12)
        self.play(Create(top), *self.furniture("1/2"), run_time=0.9)
        p.flash(lambda: p.dot(lift(edge(0.5))), ORANGE, 0.7)
        self.until_phrase("կետը բարձրացավ")
        self.play(*p.to(a=1), *p.go(a=1 / 3), run_time=1.5)
        self.play(*self.furniture("A"), FadeOut(top), *self.furniture("1/2", show=False), run_time=0.4)
        self.until_phrase("իննսուներկու հարյուրերորդական")
        value = at(tex(r"H(X\,|\,Y=A)\approx 0{,}92", 40, BLUE), RC, -2.15)
        self.play(FadeIn(value, shift=UP * 0.08), *p.to(bump_a=1), run_time=0.7)
        self.until_phrase("Առաջ գրեթե վստահ")
        p.flash(lambda: p.spot("old"), INK, 0.7)
        self.play(*p.to(bump_old=1, bump_a=0), *pulse(self.t["0,65"].mob, s=1.4), run_time=0.8)
        self.play(*p.to(bump_old=0), run_time=0.4)
        self.until_phrase("թիվ մեկը մեղավոր չէ")                          # sure: so near to 0 ...
        far = Line(p.dot(ground(edge(0.0))), p.spot("old_foot"), color=INK, stroke_width=9)
        self.play(Create(far), run_time=0.9)
        self.until_phrase("հիմա")                                          # ... and now so far from it
        p.level_to = 1 / 3 + 0.105
        self.play(far.animate.put_start_and_end_on(p.dot(ground(edge(0.0))), p.spot("a_foot")).set_stroke(BLUE), *p.to(level=1, bump_a=0), run_time=0.5)
        self.until_phrase("ոչ այնքան")
        x = p.spot("a")[0] + 0.55
        up = self.arrow_up([x, p.spot("old")[1] + 0.04, 0], [x, p.spot("a")[1], 0])
        self.play(FadeIn(up, shift=UP * 0.2), run_time=0.6)
        self.finish_beat()
        self.wait(0.7)                                                   # the arrow, the answer to the question card
        self.leave(*a, *n2, f, value, up, far, *show)
        self.foot_a = (foot, third)

    def arrow_up(self, a, b, color=BLUE, width=5):
        a, b = np.array(a, float), np.array(b, float)
        d = (b - a) / np.linalg.norm(b - a)
        n = np.array([-d[1], d[0], 0])
        shaft = Line(a, b - 0.16 * d, color=color, stroke_width=width)
        head = VMobject(stroke_width=0).set_points_as_corners([b, b - 0.24 * d + 0.12 * n, b - 0.24 * d - 0.12 * n, b]).set_fill(color, opacity=1)
        return VGroup(shaft, head)

    def b_who(self):
        self.beat("who")
        p = self.p
        flat = ("0", "1", "one", "1/6", "A", "0,65")
        people = [Person(i + 1).stand(-4.9 + 1.96 * i, 1.35, 1.4) for i in range(6)]
        self.play(*self.clear(self.paper, *self.foot_a), *p.to(all=0, level=0), *self.furniture(*flat, show=False), run_time=0.35)
        self.play(*[FadeIn(m) for m in people], run_time=0.4)
        ch = Chart(0, -1.35, 1.0)
        box = lambda x, w, v, c, f: Bar(ch, x - w / 2, x + w / 2, 0, v, c, f)
        L, R, u = -3.55, 3.55, 2.55                                     # heights: probability 1 is u high
        q1, q2 = label(W["guilty?"], 30).move_to([L, 0.75, 0]), label(W["who?"], 30).move_to([R, 0.75, 0])
        lines = [Line([m - 2.45, -1.35, 0], [m + 2.45, -1.35, 0], color=MUTED, stroke_width=2.6) for m in (L, R)]
        two_ = [box(L - 1.0, 0.62, 5 / 6 * u * 0.62, INK, 0.18), box(L + 1.0, 0.62, 1 / 6 * u * 0.62, INK, 0.18)]
        names = [label(W["not"], 22, MUTED).move_to([L - 1.0, -1.65, 0]), label(W["is"], 22, MUTED).move_to([L + 1.0, -1.65, 0])]
        self.play(FadeIn(q1), FadeIn(lines[0]), *[FadeIn(m) for m in (*two_, *names)], run_time=0.4)
        self.until_phrase("դուրս մնացին")
        self.play(*[m.animate.look(0) for m in people[3:]], *two_[0].to(hi=2 / 3 * u * 0.62), *two_[1].to(hi=1 / 3 * u * 0.62), run_time=1.0)
        self.until_phrase("ո՞վ է մեղավորը")
        six = [box(R - 2.0 + 0.8 * i, 0.5, 1 / 6 * u, INK, 0.18) for i in range(6)]
        digits = [tex(str(i + 1), 30, MUTED).move_to([R - 2.0 + 0.8 * i, -1.65, 0]) for i in range(6)]
        self.play(FadeIn(q2, shift=UP * 0.08), FadeIn(lines[1]), *[FadeIn(m) for m in (*six, *digits)], run_time=0.7)
        self.until_phrase("մնաց երեքը")
        self.play(*[a for m in six[:3] for a in m.to(hi=1 / 3 * u)], *[a for m in six[3:] for a in m.to(hi=0)], *[d.animate.set_opacity(0.35) for d in digits[3:]], run_time=1.0)
        self.until_phrase("ճիշտ մեկ բիթով")
        f = tex(r"\log_2 6-\log_2 3=1", 42).move_to([R + 0.15, -2.35, 0])
        less = self.arrow_up([R - 2.05, -2.0, 0], [R - 2.05, -2.7, 0], INK)
        more = self.arrow_up([L - 1.55, -2.7, 0], [L - 1.55, -2.0, 0], BLUE)
        rose = tex(r"0{,}65\to 0{,}92", 42, BLUE).move_to([L + 0.2, -2.35, 0])
        own = label(W["own"], 24, MUTED).move_to([0, -3.25, 0])
        self.play(FadeIn(f, shift=UP * 0.08), FadeIn(less, shift=DOWN * 0.15), run_time=0.7)
        self.play(FadeIn(more, shift=UP * 0.15), FadeIn(rose), FadeIn(own), run_time=0.6)
        self.finish_beat()
        self.leave(*people, q1, q2, *lines, *two_, *names, *six, *digits, f, less, more, rose, own)

    def b_falls(self):
        self.beat("falls")
        p = self.p
        self.paper = at(Slip(W["row_b"], 24, name="B"), RC, SLIP_Y, 4.0)
        t, show = self.small_table()
        self.until_phrase("վերջին երեքի՞ց է")
        self.play(*self.clear(rate_func=first), p.k["all"].animate(rate_func=then).set_value(1), FadeIn(self.paper, shift=UP * 0.1, rate_func=then),
                  *[FadeIn(m, rate_func=then) for m in show], run_time=0.9)
        self.play(*self.furniture("0", "1", "one", "1/6", "A", "0,65", "0,92"), run_time=0.4)
        self.until_phrase("Բե տողում")
        a = self.row_bar(-0.45, ((1 / 2, INK, 0.12),))[0]
        n = tex(r"\tfrac12", 36).move_to(a)
        self.play(TransformFromCopy(t.cell["B", 0], a), TransformFromCopy(t.num["B", 0], n), *[m.animate.set_opacity(0.3) for m in (t.num["A", 0], t.num["A", 1], t.heads[0])], run_time=0.8)
        b = self.row_bar(-0.45, ((1.0, INK, 0.12),))[0]
        one = tex("1", 38).move_to(b)
        f = VGroup(tex(r"\tfrac12:\tfrac12=1", 38), tex(r"0:\tfrac12=0", 38)).arrange(RIGHT, buff=0.5).move_to([RC, -1.35, 0])
        self.play(a.animate.become(b), FadeOut(n), FadeIn(one), FadeIn(f, shift=UP * 0.08), run_time=0.9)
        self.until_phrase("հավանականությունը զրո է")
        self.play(*pulse(f[1], s=1.2), *pulse(t.num["B", 1], s=1.6), run_time=1.0)
        self.until_phrase("Թիվ մեկը մեղավոր չէ")                          # the whole row is this answer
        self.play(a.animate(rate_func=there_and_back).set_fill(INK, opacity=0.6), *pulse(one, s=1.4), run_time=1.2)
        self.until_phrase("անորոշություն չի մնում")
        p.put(b=1 / 6)
        value = at(tex(r"H(X\,|\,Y=B)=0", 40, BLUE), RC, -2.15)
        self.play(*p.to(b=1), *p.go(b=0.0), run_time=1.5)
        self.play(*self.furniture("B"), FadeIn(value, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("հին կետը")
        self.play(*p.to(bump_old=1), rate_func=there_and_back, run_time=0.5)
        self.until_phrase("բաժանվեց երկուսի")
        self.play(*p.to(up=1, down=1), run_time=1.0)
        self.until_phrase("մեկը բարձրացավ")
        self.play(*p.to(bump_a=1), rate_func=there_and_back, run_time=1.0)
        self.until_phrase("մյուսն ընկավ")
        self.play(*p.to(bump_b=1), rate_func=there_and_back, run_time=0.9)
        self.finish_beat()
        self.leave(a, one, f, value, *show)

    # ================================================================ on average

    def b_average(self):
        self.beat("average")
        p = self.p
        closed = Slip().move_to([RC, SLIP_Y, 0])
        self.play(*self.clear(), FadeOut(self.paper, scale=0.6), FadeIn(closed), *p.to(up=0, down=0), *self.furniture("0,65", "0,92", show=False), run_time=0.7)
        self.until_phrase("չենք լսել")
        self.play(*p.to(bump_a=1, bump_b=1), rate_func=there_and_back, run_time=1.2)
        self.until_phrase("Երկու տողի հավանականությունն")
        w = at(tex(r"P(A)=P(B)=\tfrac12", 42, BLUE), RC, 1.7)
        self.play(FadeIn(w, shift=UP * 0.08), *p.to(disc=1, beam=1), *self.furniture("1/3"), self.t["0"].to(0.0), run_time=0.9)
        self.until_phrase("մեկ երկրորդ է")                                # two equal weights
        self.play(*self.weights(), *pulse(w, s=1.12), run_time=0.9)
        self.until_phrase("Մեկ երրորդի և զրոյի")                          # the two places that are averaged
        p.flash(lambda: p.spot("a_foot"), BLUE, 0.7)
        self.play(*pulse(self.t["1/3"].mob, s=1.35), run_time=0.9)
        p.flash(lambda: p.spot("b_foot"), BLUE, 0.7)
        self.until_phrase("նորից մեկ վեցերորդ է")
        self.play(*p.to(prop=1), *self.say_slot(tex(r"\tfrac12\cdot\tfrac13+\tfrac12\cdot 0=\tfrac16", 42), y=0.55, x=RC), run_time=0.9)
        self.until_phrase("տեղաշարժում է հավանականությունը")
        o, a, b = (p.spot(f"{k}_foot") + np.array([0, 0.26, 0]) for k in ("old", "a", "b"))
        moves = [self.arrow_up(o + s * np.array([0.14, 0, 0]), q - s * np.array([d, 0, 0]), BLUE, 4) for q, s, d in ((a, 1, 0.04), (b, -1, 0.16))]
        O, FA, FB = (p.spot(f"{k}_foot") for k in ("old", "a", "b"))
        self.play(*[FadeIn(m, shift=s * RIGHT * 0.3) for m, s in zip(moves, (1, -1))], run_time=0.5)
        self.runner(self.between(O, FA), self.between(O, FB), seconds=1.2, color=BLUE, r=0.13)
        self.until_phrase("բայց ոչ միջինում")                             # and from both sides back to the support
        self.play(*[FadeOut(m) for m in moves], run_time=0.3)
        self.runner(self.between(FA, O), self.between(FB, O), seconds=0.8, color=BLUE, r=0.13)
        p.flash(lambda: p.spot("old_foot"), INK, 0.7)
        self.until_phrase("Նույն կշիռներով")
        self.play(*self.weights(), run_time=0.9)
        self.until_phrase("բարձրությունների միջինը")                      # the height of A (that of B is 0), then the segment
        height = Line(FA, p.spot("a"), color=BLUE, stroke_width=8)
        self.play(Create(height), run_time=0.7)
        self.play(*p.to(seg=1), FadeOut(height, rate_func=then), run_time=1.3)
        self.until_phrase("հատվածի այն կետն է")
        self.runner(self.between(p.spot("a"), p.spot("mean")), seconds=1.3, r=0.12)
        self.until_phrase("ճիշտ հին կետի տակ է")
        plumb = Line(p.spot("old"), p.spot("mean"), color=INK, stroke_width=7)
        self.play(Create(plumb), run_time=0.4)
        p.flash(lambda: p.spot("mean"), BLUE, 0.7)
        self.play(*p.to(mean=1, bump_mean=1), FadeOut(plumb, rate_func=then), run_time=0.8)
        self.play(*p.to(bump_mean=0), run_time=0.7)
        self.until_phrase("քառասունվեց հարյուրերորդական")
        self.play(*self.say_slot(tex(r"\tfrac12\cdot 0{,}92+\tfrac12\cdot 0\approx 0{,}46", 42, BLUE), y=0.55, x=RC, width=3.95), *p.to(bump_mean=1), run_time=0.8)
        self.until_phrase("կշռված միջինը")
        self.play(*self.weights(), run_time=0.9)
        self.until_phrase("կոչվում է պայմանական էնտրոպիա")
        name = at(label(W["conditional"], 26, BLUE), RC, -0.45, 3.95)
        f = VGroup(tex(r"H(X\,|\,Y)=P(A)\cdot H(X\,|\,Y=A)", 34, BLUE), tex(r"+\,P(B)\cdot H(X\,|\,Y=B)", 34, BLUE)).arrange(DOWN, buff=0.16, aligned_edge=RIGHT)
        at(f, RC, -1.2, 3.95)
        self.play(FadeIn(name, shift=UP * 0.08), *self.furniture("mean"), *p.to(bump_mean=0), run_time=0.8)      # its name stands at the point too
        self.play(FadeIn(f, shift=UP * 0.08), *self.strip.fill(3, r"\approx 0{,}46", BLUE), run_time=0.8)
        self.finish_beat()
        self.wait(1.5)                                                   # the definition of H(X|Y)
        self.leave(closed, w, name, f)

    def weights(self):
        """The two weights on the axis light up for a moment."""
        p = self.p
        w = p.state()[3]
        out = []
        for name, v in (("a", w), ("b", 1 - w)):
            r = 0.30 * np.sqrt(v)
            c = Circle(radius=r, color=BLUE, stroke_width=3).set_fill(BLUE, opacity=1).move_to(p.spot(f"{name}_foot") + np.array([0, -r, 0])).set_opacity(0)
            self.allow_overlap(c)
            out.append(c.animate(rate_func=there_and_back, remover=True).set_opacity(1).scale(1.25))
        return out

    def b_gap(self):
        self.beat("gap")
        p = self.p
        p.level_to = 1 / 3 + 0.105                                       # the old height, as far as A, which is above it
        self.until_phrase("Ա-ի դեպքում")
        self.play(*self.clear(rate_func=first), *self.say_slot(None), *p.to(disc=0, prop=0, beam=0.6, level=1), *self.furniture("0"),
                  *self.panel.show(0, 2, rate_func=then), run_time=1.0)
        self.play(*p.to(bump_a=1), rate_func=there_and_back, run_time=0.9)
        self.until_phrase("միջինում այն փոքրանում է")
        self.play(*p.to(bump_mean=1), rate_func=there_and_back, run_time=1.0)
        self.until_phrase("Որքանո՞վ")                                     # from the height of the average ...
        x0, x1, lo, hi = p.spot("old")[0], p.dot(ground(edge(p.level_to)))[0], p.spot("mean")[1], p.spot("old")[1]
        low = self.low_level = DashedLine([x0 + 0.12, lo, 0], [x1, lo, 0], color=BLUE, stroke_width=2.8, dash_length=0.1)
        self.play(Create(low), run_time=0.7)
        self.until_phrase("Կարմիր հատվածի երկարությամբ")                  # ... up to the old one: the gap, and a pale band as high as it
        self.band = ValueTracker(0.0)
        band = self.band_mob = VMobject(stroke_width=0).set_fill(RED, opacity=0.20)
        band.add_updater(lambda m: m.set_points_as_corners([[x0, lo, 0], [x1, lo, 0], [x1, lo + (hi - lo) * max(self.band.get_value(), 1e-3), 0],
                                                            [x0, lo + (hi - lo) * max(self.band.get_value(), 1e-3), 0], [x0, lo, 0]]))
        band.update(0)
        self.allow_overlap(band)
        self.add(band)
        self.play(*p.to(gap=1), self.band.animate.set_value(1), run_time=1.5)
        self.play(*self.panel.show(1), run_time=0.5)
        self.until_phrase("տասնինը հարյուրերորդական")
        self.play(*self.say_slot(tex(r"0{,}65-0{,}46\approx 0{,}19", 42, RED), y=-1.45, x=RC), run_time=0.7)
        self.until_phrase("փոխադարձ ինֆորմացիան է")
        name = at(label(W["mutual"], 28, RED), RC, 1.75, 3.95)
        self.play(FadeIn(name, shift=UP * 0.08), *self.say_slot(tex(r"I(X;Y)=H(X)-H(X\,|\,Y)", 38, RED), y=-1.45, x=RC, width=3.95), run_time=0.8)
        self.until_phrase("ցույց է տալիս")                                # before the testimony, after it ...
        p.flash(lambda: p.spot("old"), INK, 0.7)
        self.play(*p.to(bump_old=1), rate_func=there_and_back, run_time=0.5)
        p.flash(lambda: p.spot("mean"), BLUE, 0.7)
        self.play(*p.to(bump_mean=1), rate_func=there_and_back, run_time=0.5)
        self.until_phrase("միջինում որքան է")                             # ... and the difference, from the average up to the old point
        self.play(*p.to(gap=0), self.band.animate.set_value(0), run_time=0.4)
        self.play(*p.to(gap=1), self.band.animate.set_value(1), run_time=1.5)
        self.until_phrase("պատասխանի մասին")
        self.play(*pulse(name, self.slot, s=1.05), band.animate(rate_func=there_and_back).set_fill(RED, opacity=0.5), run_time=1.0)
        self.finish_beat()
        self.leave(name, low, band)

    def b_always(self):
        self.beat("always")
        p = self.p
        self.until_phrase("ուրիշ վկա")
        other, note = Person().stand(RL + 0.45, 1.6, 1.25), at(words(W["may_err"], 26), RL + 1.1, 2.15, 2.8, left=True)
        # the five places are about the table; here the numbers of another witness run, so they rest until `column`
        self.play(*self.clear(rate_func=first), *self.say_slot(None), *[FadeOut(m) for m in self.strip.mobs()], *p.to(level=0),
                  *self.furniture("1/3", "mean", show=False), FadeIn(other, rate_func=then), FadeIn(note, rate_func=then), run_time=1.0)
        self.until_phrase("դրանց կշիռները փոխվում են")
        cond = at(tex("0<P(A)<1", 38, BLUE), RC, -1.45)
        self.play(*p.to(disc=1, beam=1), self.t["0"].to(0.0), FadeIn(cond), run_time=0.5)
        self.play(*p.go(a=0.47, b=0.035), run_time=2.0)
        self.until_phrase("մնում է մեկ վեցերորդ")
        self.play(*p.to(prop=1), run_time=0.4)
        self.play(*p.go(a=0.30, b=0.06), run_time=1.6)
        self.until_phrase("գոգավոր է")
        name = label(W["concave"], 28, ORANGE).move_to([1.75, 1.15, 0])
        self.play(FadeIn(name, shift=UP * 0.08), *p.to(bump_curve=1), run_time=0.4)
        self.runner(lambda t: p.dot(lift(edge(np.sin(np.pi * t / 2) ** 2))), seconds=1.0, color=INK, r=0.11)        # everywhere, like an arch
        self.play(*p.to(bump_curve=0), run_time=0.2)
        self.until_phrase("Եթե կետերը տարբեր են")
        feet = [tex(s, 34, BLUE) for s in ("p_A", "p_B")]
        for m, k in zip(feet, "ab"):
            m.add_updater(lambda m, k=k: m.move_to(p.spot(f"{k}_foot") + np.array([0.0, 0.32, 0])))
            m.update(0)
        differ = at(tex(r"p_A\neq p_B", 38, BLUE), RC, -2.15)
        self.play(*[FadeIn(m) for m in (*feet, differ)], *p.to(bump_a=1, bump_b=1), run_time=0.6)
        self.play(*p.to(bump_a=0, bump_b=0), run_time=0.5)
        self.until_phrase("դրանց միջև հատվածը")
        self.runner(self.between(p.spot("b"), p.spot("a")), seconds=1.0, r=0.11)
        self.until_phrase("կորից ներքև է")
        self.play(*p.to(area=1.9, bump_curve=1), run_time=0.7)
        self.play(*p.to(bump_curve=0), run_time=0.6)
        self.finish_beat()
        self.leave(other, note, cond, name, differ, *feet)

    def b_extremes(self):
        self.beat("extremes")
        p = self.p
        self.play(*self.clear(), *p.to(area=0), run_time=0.5)
        self.until_phrase("լրիվ տալիս է պատասխանը")
        self.play(*p.go(a=1.0, b=0.0), run_time=3.0)
        self.until_phrase("անորոշություն չի մնում")
        p.flash(lambda: p.spot("mean"), BLUE, 0.7)                        # the live panel says it: H(X|Y) = 0, I(X;Y) = 0,65
        self.play(*p.to(bump_mean=1), rate_func=there_and_back, run_time=0.9)
        self.until_phrase("կարմիր հատվածն անհետանում է")
        self.play(*p.go(a=1 / 6, b=1 / 6), *self.furniture("A", "B", show=False), run_time=self.cue("երկու կետն էլ հին տեղում են", lead=-0.1))
        self.until_phrase("երկու կետն էլ հին տեղում են", lead=0.1)
        p.flash(lambda: p.spot("old"))
        self.play(*p.to(seg=0, mean=0, a=0, b=0, disc=0, prop=0, beam=0, bump_old=1), *self.furniture("0"), run_time=0.7)
        self.until_phrase("անկախ են")
        name = words(W["independent"], 30, left=False).move_to([RC, 2.05, 0])
        f = VGroup(tex(r"P(x\,|\,y)=P(x)", 40), tex("P(y)>0", 34, MUTED)).arrange(DOWN, buff=0.22).move_to([RC, -1.8, 0])
        self.play(FadeIn(name, shift=UP * 0.08), FadeIn(f, shift=UP * 0.08), *p.to(bump_old=0), run_time=0.8)
        self.finish_beat()
        self.wait(3.0)
        self.leave(name, f)

    # ================================================================ the other direction: table on the left, bits on the right

    def b_column(self):
        self.beat("column")
        p = self.p
        p.set(gap=0)
        t = self.t_work = Joint(-5.95, 1.95, 1.9, 1.2, 0.6, size=44, head=22)
        ch = self.ch = Chart(1.45, -1.95, 2.45)
        self.axis = ch.axis(self, 6.75)
        self.play(*self.clear(), *self.say_slot(None), *p.to(all=0), *self.panel.hide(), *self.furniture("0", "1", "one", "1/6", show=False), run_time=0.6)
        self.play(*[FadeIn(m) for m in (*self.strip.mobs(), *t.parts(), *self.axis)], run_time=0.6)
        self.until_phrase("մեկ բիթ է")
        hy = self.hy = Bar(ch, 1.9, 3.1, 0, 0, MUTED, 0.45)
        self.hy_name = Tag(self, self.in_bar("H(Y)"), lambda: hy.mid())
        self.add(hy)
        self.bring_to_front(self.hy_name.mob)
        self.play(*pulse(t.total["A"], t.total["B"], s=1.35), *hy.to(hi=1), run_time=1.1)
        self.play(self.hy_name.show(), *self.say_slot(tex("H(Y)=1", 44)), *self.strip.fill(1, "1"), run_time=0.6)
        self.until_phrase("պատասխանն արդեն գիտե՞նք")
        dim = [t.heads[0], t.heads[1], t.total["A"], t.total["B"]]
        frames = [RoundedRectangle(corner_radius=0.08, width=t.cw - 0.12, height=2 * t.ch - 0.12, stroke_color=INK, stroke_width=4).move_to((t.centre("A", c) + t.centre("B", c)) / 2) for c in (0, 1)]
        self.allow_overlap(*frames)
        self.play(*[m.animate.set_opacity(0.45) for m in dim[2:]], *[Create(m) for m in frames], run_time=0.9)
        self.until_phrase("բաժանենք իր գումարի")
        self.col = self.stack(((r"\tfrac13", 1 / 3), (r"\tfrac12", 1 / 2)))
        self.play(FadeOut(frames[1]), t.num["A", 1].animate.set_opacity(0.35), t.num["B", 1].animate.set_opacity(0.35), *[TransformFromCopy(t.cell[r, 0], b) for r, b in zip("AB", self.col[0])],
                  *[TransformFromCopy(t.num[r, 0], b) for r, b in zip("AB", self.col[1])], run_time=0.9)
        new = self.stack(((r"\tfrac25", 2 / 5), (r"\tfrac35", 3 / 5)))
        self.play(*[m.animate.become(k) for m, k in zip(self.col[0], new[0])], *[FadeOut(m) for m in self.col[1]], *[FadeIn(m) for m in new[1]], run_time=1.0)
        self.col = (self.col[0], new[1])
        self.until_phrase("երկու հինգերորդ")
        self.play(*self.say_slot(VGroup(tex(r"\tfrac13:\tfrac56=\tfrac25", 44), tex(r"\tfrac12:\tfrac56=\tfrac35", 44)).arrange(RIGHT, buff=1.0)), run_time=0.8)
        self.until_phrase("գրեթե մեկ բիթ է")
        self.h1 = Bar(ch, 4.0, 4.6, 0, 0, INK, 0.2)
        self.add(self.h1)
        self.under = [tex(f"X={c + 1}", 32, MUTED).move_to([x, ch.base - 0.3, 0]) for c, x in enumerate((4.3, 5.9))]
        self.play(*self.h1.to(hi=HYX1), FadeIn(self.under[0]), *self.say_slot(tex(r"H(Y\,|\,X=1)=h\!\left(\tfrac25\right)\approx 0{,}97", 44)), run_time=1.1)
        self.finish_beat()
        self.frames = frames

    def stack(self, parts):
        """A column of the table as one upright bar, 1 is 3.2 high; A on top as in the table."""
        x, y, boxes, nums = -0.15, 1.55, [], []
        for s, v in parts:
            h = 3.3 * v
            m = Rectangle(width=0.95, height=h, stroke_color=INK, stroke_width=2.6).set_fill(INK, opacity=0.12).move_to([x, y - h / 2, 0])
            y -= h
            boxes.append(m)
            nums.append(tex(s, 38).move_to(m))
        return boxes, nums

    @staticmethod
    def in_bar(s, size=30, width=1.02):
        """The name of an entropy, written inside its bar (1.2 wide)."""
        return fit(tex(s, size), width)

    def b_columns(self):
        self.beat("columns")
        t, ch = self.t_work, self.ch
        self.until_phrase("միայն ա կարող է լինել")
        self.play(FadeOut(self.frames[0]), FadeIn(self.frames[1]), *[FadeOut(m) for m in (*self.col[0], *self.col[1])], *[t.num[r, 0].animate.set_opacity(0.35) for r in "AB"],
                  *[t.num[r, 1].animate.set_opacity(1) for r in "AB"], run_time=0.5)
        small, new = self.stack(((r"\tfrac16", 1 / 6),)), self.stack((("1", 1.0),))
        self.play(TransformFromCopy(t.cell["A", 1], small[0][0]), TransformFromCopy(t.num["A", 1], small[1][0]), run_time=0.7)
        self.h2 = Bar(ch, 5.6, 6.2, 0, 0.004, INK, 0.2)
        self.play(small[0][0].animate.become(new[0][0]), FadeOut(small[1][0]), FadeIn(new[1][0]), FadeIn(self.h2), FadeIn(self.under[1]),
                  *self.say_slot(VGroup(tex(r"\tfrac16:\tfrac16=1", 44), tex(r"H(Y\,|\,X=2)=0", 44)).arrange(RIGHT, buff=1.0)), run_time=0.9)
        self.until_phrase("կշռենք իրենց հավանականություններով")
        a, b = t.total[0].copy().set_color(INK), t.total[1].copy().set_color(INK)
        self.play(FadeOut(self.frames[1]), FadeOut(small[0][0]), FadeOut(new[1][0]), *[t.num[r, 0].animate.set_opacity(1) for r in "AB"],
                  a.animate.move_to([4.3, ch.y(HYX1) + 0.42, 0]), b.animate.move_to([5.9, ch.y(0) + 0.42, 0]), run_time=1.2)
        self.until_phrase("մյուս պայմանական էնտրոպիան է")
        self.play(*self.h1.to(x0=4.5, x1=5.7, hi=HY_X), *self.h2.to(x0=4.5, x1=5.7), a.animate.move_to([4.8, ch.y(HY_X) + 0.42, 0]).set_opacity(0), b.animate.move_to([5.4, ch.y(HY_X) + 0.42, 0]).set_opacity(0),
                  *[FadeOut(m) for m in self.under], *self.say_slot(tex(r"H(Y\,|\,X)\approx\tfrac56\cdot 0{,}97+\tfrac16\cdot 0\approx 0{,}81", 44)), run_time=1.2)
        self.hyx_name = Tag(self, self.in_bar(r"H(Y\,|\,X)"), lambda: self.h1.mid())
        self.play(self.hyx_name.show(), *self.strip.fill(4, r"\approx 0{,}81"), run_time=0.7)
        self.remove(a, b, self.h2)
        self.finish_beat()
        self.wait(0.8)

    def b_pair(self):
        self.beat("pair")
        t, ch = self.t_work, self.ch
        self.play(self.hyx_name.hide(), FadeOut(self.h1), *self.hy.to(x0=4.3, x1=5.5), *self.say_slot(None), run_time=0.8)
        self.until_phrase("չորս արժեքով")
        order, boxes = (("A", 0), ("A", 1), ("B", 0), ("B", 1)), []
        for i, q in enumerate(order):
            m = Rectangle(width=1.2, height=0.72, stroke_color=INK, stroke_width=2.6).set_fill(INK, opacity=0.12).move_to([-5.7 + 1.2 * i, -1.95, 0])
            boxes.append((m, tex(t.NUM[q], 38).move_to(m)))
        self.play(*[FadeOut(t.total[c]) for c in (0, 1)], *[a for q, (m, n) in zip(order, boxes) for a in (TransformFromCopy(t.cell[q], m), TransformFromCopy(t.num[q], n))], run_time=1.2)
        self.until_phrase("մեկն անհնար է")
        self.play(boxes[3][0].animate.set_stroke(MUTED, opacity=0.4).set_fill(opacity=0.0), boxes[3][1].animate.set_opacity(0.4), t.num["B", 1].animate.set_opacity(0.4), run_time=0.8)
        self.until_phrase("մեկ ամբողջ քառասունվեց")
        total = 1 + HA / 2
        whole = self.whole = Bar(ch, 2.2, 3.4, 0, 0, INK, 0.12)
        self.whole_name = Tag(self, self.in_bar("H(X,Y)"), lambda: whole.mid())
        self.add(whole)
        self.bring_to_front(self.whole_name.mob)
        self.play(*whole.to(hi=total), run_time=1.2)
        self.play(self.whole_name.show(), *self.say_slot(tex(r"H(X,Y)\approx 1{,}46", 44)), *self.strip.fill(2, r"\approx 1{,}46"), run_time=0.7)
        self.until_phrase("վկայության մեկ բիթը գումարած")
        rest = self.rest = Bar(ch, 4.3, 5.5, 1, 1, BLUE, 0.45)
        self.rest_name = Tag(self, self.in_bar(r"H(X\,|\,Y)"), lambda: rest.mid())
        self.play(*pulse(self.hy_name.mob, s=1.2), run_time=0.7)
        self.add(rest)
        self.bring_to_front(self.rest_name.mob)
        self.play(*rest.to(hi=total), *self.say_slot(tex(r"1+0{,}46\approx 1{,}46", 44)), run_time=1.2)
        same = DashedLine([2.0, ch.y(total), 0], [5.8, ch.y(total), 0], color=INK, stroke_width=2.4, dash_length=0.1)
        self.play(self.rest_name.show(), Create(same), run_time=0.7)
        self.finish_beat()
        self.boxes, self.same = boxes, same

    def b_chain(self):
        self.beat("chain")
        t, ch = self.t_work, self.ch
        # surprise as height, probability as width, as in `height`: the scale gets smaller, its tick moves with it
        self.play(FadeOut(self.same), FadeOut(self.whole), FadeOut(self.rest), FadeOut(self.hy), self.whole_name.hide(), self.rest_name.hide(), self.hy_name.hide(),
                  *[FadeOut(m) for b in self.boxes for m in b], *[t.total[r].animate.set_opacity(1) for r in "AB"], *self.say_slot(None), run_time=0.7)
        self.play(ch.unit.animate.set_value(1.5), run_time=0.8)
        self.until_phrase("Զույգի հավանականությունը")
        example = tex(r"\tfrac16=\tfrac12\cdot\tfrac13", 42).move_to([-4.1, -1.55, 0])
        mark = [RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=INK, stroke_width=4).move_to(m) for m, w, h in ((t.cell["A", 1], t.cw - 0.12, t.ch - 0.12), (t.total["A"], 0.62, 0.95))]
        self.allow_overlap(*mark)
        x0, full = 1.75, 4.7
        # the product as a length: of the whole the half of row A, of this half the third of the guilty; it stays the width below
        piece = lambda a, b, color, fill: Rectangle(width=full * (b - a), height=0.62, stroke_color=color, stroke_width=2.6).set_fill(color, opacity=fill).move_to([x0 + full * (a + b) / 2, ch.base + 0.31, 0])
        whole, row_a, third = piece(0, 1, MUTED, 0), piece(0, 1 / 2, BLUE, 0.18), piece(1 / 3, 1 / 2, BLUE, 0.6)
        self.allow_overlap(whole, row_a, third)                          # one lies in the other
        half = tex(r"\tfrac12", 38, BLUE).move_to([x0 + full / 4, ch.base + 1.0, 0])
        share_ = tex(r"\tfrac13", 38).move_to(third)
        self.play(*self.say_slot(tex(r"P(x,y)=P(y)\cdot P(x\,|\,y)", 44)), FadeIn(whole), Create(mark[0]), run_time=0.9)
        self.until_phrase("իգրեկի հավանականության")
        self.play(Create(mark[1]), FadeIn(row_a), TransformFromCopy(t.total["A"], half), run_time=1.0)
        self.until_phrase("իքսի պայմանական հավանականության")
        sixth = tex(r"\tfrac16", 36).move_to([x0 + full * 5 / 12, ch.base - 0.36, 0])
        self.play(FadeIn(third), FadeIn(share_), run_time=0.8)
        self.play(FadeIn(sixth), FadeIn(example, shift=UP * 0.08), run_time=0.7)
        cut = (0, 1 / 3, 1 / 2, 1)                                      # the three cells with P > 0: 1/3, 1/6, 1/2
        up = (np.log2(3 / 2), np.log2(3), 0.0)                           # log2(1/P(x|y)); below them log2(1/P(y)) = 1
        self.low = [Bar(ch, x0 + full * cut[i], x0 + full * cut[i + 1], 0, 0, MUTED, 0.45) for i in range(3)]
        self.high = [Bar(ch, x0 + full * cut[i], x0 + full * cut[i + 1], 1, 1, BLUE, 0.45) for i in range(3)]
        tags = [tex(s, 36).move_to([x0 + full * (cut[i] + cut[i + 1]) / 2, ch.base - 0.36, 0]) for i, s in enumerate((r"\tfrac13", r"\tfrac16", r"\tfrac12"))]
        self.until_phrase("դարձնում է գումար")
        self.add(self.low[1], self.high[1])
        self.high[1].set_opacity(0)
        self.remove(sixth)
        self.add(tags[1])
        self.play(*[FadeOut(m) for m in (whole, row_a, third, half, share_)], *self.low[1].to(hi=1), *self.say_slot(VGroup(tex(r"\log_2\tfrac{1}{P(x,y)}=\log_2\tfrac{1}{P(y)}+\log_2\tfrac{1}{P(x|y)}", 44), tex("P(x,y)>0", 34, MUTED)).arrange(RIGHT, buff=0.7)), run_time=0.9)
        self.high[1].set_stroke(BLUE, opacity=1).set_fill(BLUE, opacity=0.45)
        self.play(*self.high[1].to(hi=1 + up[1]), run_time=0.9)
        self.until_phrase("զարմանքների միջինը")
        self.add(self.low[0], self.low[2])
        self.play(*[FadeOut(m) for m in mark], *self.low[0].to(hi=1), *self.low[2].to(hi=1), FadeIn(tags[0]), FadeIn(tags[2]), run_time=0.8)
        self.add(self.high[0])
        self.play(*self.high[0].to(hi=1 + up[0]), run_time=0.6)
        self.until_phrase("իգրեկի էնտրոպիան")
        layer = self.layer = Bar(ch, x0, x0 + full, 0, 1, MUTED, 0.45)
        self.low_name = Tag(self, self.in_bar("H(Y)"), lambda: layer.mid())
        # the two sums side by side, each at its words: the first one stays while the second one is read
        one, other = both = VGroup(tex(r"\textstyle\sum P(y)\cdot\log_2\frac{1}{P(y)}=H(Y)", 44), tex(r"\textstyle\sum P(y)\cdot H(X\,|\,Y=y)=H(X\,|\,Y)", 44)).arrange(RIGHT, buff=0.9)
        at(both, 0, SLOT_Y, 12.6)
        self.play(FadeIn(layer), *[FadeOut(m) for m in self.low], self.low_name.show(), FadeOut(self.slot, rate_func=first), FadeIn(one, shift=UP * 0.08, rate_func=then), run_time=0.9)
        self.slot = both
        self.until_phrase("երկրորդը՝ պայմանական")
        # first inside row A, then over both rows: the areas stay the same
        self.play(*self.high[0].to(hi=1 + HA), *self.high[1].to(hi=1 + HA), FadeIn(other, shift=UP * 0.08), run_time=0.8)
        crest = self.crest = Bar(ch, x0, x0 + full / 2, 1, 1 + HA, BLUE, 0.45)
        self.add(crest)
        self.remove(*self.high)
        self.play(*crest.to(x1=x0 + full, hi=1 + HA / 2), run_time=1.0)
        self.crest_name = Tag(self, self.in_bar(r"H(X\,|\,Y)"), lambda: crest.mid())
        self.play(self.crest_name.show(), run_time=0.4)
        self.finish_beat()
        self.wait(0.6)                                                   # the second sum, then what both give together
        self.play(*self.say_slot(tex(r"H(X,Y)=H(Y)+H(X\,|\,Y)", 44)), run_time=0.7)
        self.wait(1.3)
        self.leave(*tags, example)

    def b_both(self):
        self.beat("both")
        t, ch = self.t_work, self.ch
        total = 1 + HA / 2
        self.whole.set(x0=1.9, x1=3.1, hi=total)
        self.play(*self.clear(), *self.layer.to(x0=3.5, x1=4.7), *self.crest.to(x0=3.5, x1=4.7), ch.unit.animate.set_value(2.45),
                  FadeIn(self.whole), self.whole_name.show(), run_time=0.7)
        self.until_phrase("նաև իքսից")
        low, top = Bar(ch, 5.1, 6.3, 0, 0, MUTED, 0.2), Bar(ch, 5.1, 6.3, HY_X, HY_X, INK, 0.3)
        n1, n2 = Tag(self, self.in_bar(r"H(Y\,|\,X)"), lambda: low.mid()), Tag(self, self.in_bar("H(X)"), lambda: top.mid(dy=0.16))
        self.add(low)
        self.play(*low.to(hi=HY_X), *self.say_slot(tex(r"H(X,Y)=H(X)+H(Y\,|\,X)", 44)), run_time=0.9)
        self.add(top)
        self.play(*top.to(hi=total), run_time=0.8)
        for n in (n1, n2):
            self.bring_to_front(n.mob)
        self.play(n1.show(), n2.show(), run_time=0.5)
        self.until_phrase("նույն թիվն է")                                # the formula has been read, now its numbers
        self.play(*self.say_slot(tex(r"0{,}65+0{,}81\approx 1{,}46", 44)), run_time=0.7)
        self.until_phrase("երկու տարբերությունները")
        lines = [DashedLine([3.3, ch.y(v), 0], [6.55, ch.y(v), 0], color=RED, stroke_width=2.6, dash_length=0.1) for v in (HY_X, 1.0)]
        red = [Bar(ch, x, x + 1.2, HY_X, 1.0, RED, 0.75) for x in (3.5, 5.1)]
        gap = [fit(tex("I(X;Y)", 28), 0.98).move_to(r.mid()) for r in red]
        self.play(*[Create(m) for m in lines], run_time=0.7)
        self.play(*[FadeIn(m) for m in (*red, *gap)], *self.say_slot(VGroup(tex(r"1-0{,}81\approx 0{,}19", 44, RED), tex(r"0{,}65-0{,}46\approx 0{,}19", 44, RED)).arrange(RIGHT, buff=1.0)), run_time=0.8)
        self.until_phrase("ճիշտ այնքան")
        self.play(*self.say_slot(tex(r"I(X;Y)=H(X)-H(X\,|\,Y)=H(Y)-H(Y\,|\,X)", 44, RED)), run_time=0.8)
        self.until_phrase("ինֆորմացիան փոխադարձ")
        name = at(label(W["mutual"], 28, RED), 4.75, 2.4, 4.2)
        self.play(FadeIn(name, shift=UP * 0.08), *[r.animate(rate_func=there_and_back).set_fill(RED, opacity=1) for r in red], run_time=0.9)
        self.until_phrase("հինգ տեղն էլ")
        five = self.strip
        self.play(LaggedStart(*[g.animate(rate_func=there_and_back).set_stroke(INK, 5) for g in five.box], lag_ratio=0.25), run_time=1.6)
        self.finish_beat()
        self.leave(low, top, *lines, *red, *gap, name, self.layer, self.crest, self.whole, *t.cell.values(), *t.num.values(), *t.heads, t.total["A"], t.total["B"], *self.axis, *five.mobs())
        self.names = [n1, n2, self.whole_name, self.low_name, self.crest_name]

    # ================================================================ more than two answers

    def b_triangle(self):
        self.beat("triangle")
        p = self.p
        self.wait(0.8)                                                   # the bars stay while the question is asked
        self.play(*self.clear(), *[n.hide() for n in self.names], *self.say_slot(None), run_time=0.9)
        p.set(all=0, side=0, bits=0, drawn=0, old=0, stem=0, a=0, b=0, seg=0, mean=0, gap=0, level=0, disc=0, prop=0, beam=0, thin=0, warm=1, floor=1)
        p.view.jump(phi=0, theta=-90, zoom=0.66, persp=0, x=-2.95, y=-0.55)
        mid, bx = 4.75, (3.3, 4.75, 6.2)
        case = words(W["new_case"], 30, left=False).move_to([mid, 3.15, 0])
        # the three stand where the corners of the triangle will be
        corners = [p.dot(ground(c)) for c in np.eye(3)]
        spots = (corners[0] + [0.55, -0.1, 0], corners[1] + [-0.55, -0.1, 0], corners[2] + [0.8, -0.1, 0])
        figures = [Person(i + 1, h=1.1).move_to(s).look(0.12) for i, s in enumerate(spots)]
        self.play(*[FadeIn(m) for m in figures], run_time=0.8)
        self.until_phrase("նոր դեպք")
        self.play(FadeIn(case, shift=UP * 0.1), LaggedStart(*[m.animate.look(1) for m in figures], lag_ratio=0.2), run_time=1.0)
        self.until_phrase("ո՞վ է մեղավորը")
        who = label(W["who?"], 30).move_to([mid, 2.3, 0])
        ring = RoundedRectangle(corner_radius=0.2, width=0.95, height=1.4, stroke_color=INK, stroke_width=3).move_to(figures[0])      # as in the hook
        self.allow_overlap(ring)
        self.play(FadeIn(who, shift=UP * 0.08), FadeIn(ring), run_time=0.5)
        for m in figures[1:]:
            self.play(ring.animate.move_to(m), run_time=0.8)
        self.play(FadeOut(ring), run_time=0.3)
        self.until_phrase("գումարը մեկ է")
        q = [ValueTracker(v) for v in (0.30, 0.45, 0.25)]                 # where the point is, as a distribution
        self.q = q
        dist = lambda: np.array([k.get_value() for k in q]) / sum(k.get_value() for k in q)
        ch = Chart(0, -1.85, 2.5)
        bars = [Bar(ch, x - 0.32, x + 0.32, 0, 0, INK, 0.3) for x in bx]
        for i, b in enumerate(bars):
            b.v[3] = type("Live", (), {"get_value": staticmethod(lambda i=i: float(dist()[i]))})()
        rims = [Rectangle(width=0.64, height=2.5, stroke_color=MUTED, stroke_width=1.8).move_to([x, -0.6, 0]) for x in bx]
        for r in rims:
            r.set_stroke(opacity=0.5)
        one = tex("p_1+p_2+p_3=1", 42).move_to([mid, 1.7, 0])
        people = [Person(i + 1).stand(x, -3.05, 1.05) for i, x in enumerate(bx)]
        self.play(*[FadeIn(m) for m in (*rims, *bars)], *[TransformFromCopy(a, b) for a, b in zip(figures, people)], FadeIn(one, shift=UP * 0.08), run_time=1.0)
        self.until_phrase("եռանկյան մեկ կետ է")
        p.point = dist
        self.play(*p.to(all=1), run_time=1.0)
        p.flash(lambda: p.dot(ground(dist())))
        self.play(*p.to(point=1), run_time=0.5)
        self.until_phrase("Որքան մոտենում ենք գագաթին")
        d = [tex(f"d_{i + 1}", 34) for i in range(3)]
        for i, m in enumerate(d):
            m.add_updater(lambda m, i=i: m.move_to((p.dot(ground(dist())) + p.dot(ground(Picture.foot_of(dist(), i)))) / 2 + ([0.12, 0.3, 0] if i == 0 else [-0.14, 0.3, 0] if i == 1 else [0.28, 0, 0])))
            m.update(0)
        rule = VGroup(*[tex(rf"p_{i}=\tfrac{{d_{i}}}{{d}}", 38).move_to([x, 1.05, 0]) for i, x in enumerate(bx, 1)])      # d: the height of the triangle
        self.play(*p.to(g1=1), FadeIn(d[0]), FadeIn(rule[0]), run_time=0.6)
        self.play(*p.to(g2=1, g3=1), FadeIn(d[1]), FadeIn(d[2]), FadeIn(rule[1]), FadeIn(rule[2]), run_time=0.6)
        self.play(FadeOut(d[1]), FadeOut(d[2]), *p.to(g2=0.35, g3=0.35), *[k.animate.set_value(v) for k, v in zip(q, (0.86, 0.09, 0.05))],
                  run_time=max(1.5, self.cue("Գագաթում մեղավորը") - 0.1))
        self.until_phrase("Գագաթում մեղավորը")
        c1 = tex("(1,0,0)", 36).move_to(corners[0] + [-0.35, -0.85, 0])
        whole = tex("d_1=d", 34).move_to(d[0])                            # at the corner the distance is the whole height
        whole.add_updater(lambda m: m.move_to((p.dot(ground(dist())) + p.dot(ground(Picture.foot_of(dist(), 0)))) / 2 + [0.42, 0.34, 0]))
        self.play(*[k.animate.set_value(v) for k, v in zip(q, (1.0, 0.0, 0.0))], FadeOut(d[0]), FadeIn(whole), FadeIn(c1), run_time=0.7)
        self.until_phrase("մեջտեղում", lead=0.0)                         # as long as possible at the corner
        whole.clear_updaters()
        c2 = tex(r"\left(\tfrac13,\tfrac13,\tfrac13\right)", 36).move_to(p.dot(ground(TOP)) + [0, 0.72, 0])
        self.play(*[k.animate.set_value(1 / 3) for k in q], FadeOut(whole, run_time=0.3), run_time=1.3)
        self.play(FadeIn(c2), run_time=0.4)
        self.finish_beat()
        self.leave(*people, *rims, *bars, one, rule, c1, c2, *figures, who)
        self.case = case

    def b_dome(self):
        self.beat("dome")
        p = self.p
        self.corner = [Tag(self, tex(str(i + 1), 36, MUTED), (lambda i=i, d=d: p.dot(ground(np.eye(3)[i])) + np.array([*d, 0])))
                       for i, d in enumerate(((0.12, -0.40), (-0.30, -0.16), (-0.30, 0.10)))]
        self.until_phrase("նորից բարձրությունն է")
        self.play(*self.clear(), *p.to(point=0, g1=0, g2=0, g3=0), run_time=0.5)
        p.view.fly(5.6, phi=90, zoom=ZOOM, x=PX, y=PY)                    # slowly: one should see which side becomes the axis
        self.play(*p.to(side=1), self.corner[0].show(), self.corner[1].show(), run_time=0.8)
        self.until_phrase("Այս կողմի վրա")
        zero = Tag(self, tex("p_3=0", 40), lambda: p.dot(ground(edge(0.5))) + np.array([0, -0.5, 0]))
        self.play(*p.to(bump_side=1), zero.show(), run_time=0.8)
        self.until_phrase("մեր կորն է")
        self.play(*p.to(drawn=1, bump_side=0), run_time=1.4)
        self.until_phrase("ամբողջ եռանկյան վրա")
        v = p.view
        v.fly(4.8, phi=DOME["phi"] + 1.5, theta=DOME["theta"] + 6, persp=DOME["persp"], drift=dict(theta=-1.1, phi=-0.25))
        v.fly(2.6, zoom=DOME["zoom"])
        v.fly(3.4, x=DOME["x"])
        v.fly(4.8, y=DOME["y"])                                          # not earlier: the growing dome stays in the frame
        self.play(zero.hide(), run_time=0.4)
        self.until_phrase("ստացվում է գմբեթ", lead=1.1)                  # the dome grows during the turn, one movement
        # what one sees grow is the part up to opened = 0.4, so most of the time goes there
        self.play(*p.to(opened=1), rate_func=lambda t: 0.62 * t + 0.38 * t**4, run_time=self.cue("որի եզրն այդ կորն է", lead=0.0) + 0.2)
        self.until_phrase("որի եզրն այդ կորն է", lead=-0.2)
        self.play(*p.to(bump_curve=1), self.corner[2].show(), run_time=0.6)
        self.play(*p.to(bump_curve=0), run_time=0.5)
        self.until_phrase("Ամենաբարձր կետը")
        top = Tag(self, tex(r"\log_2 3\approx 1{,}58", 42), lambda: p.dot(lift(TOP)) + np.array([2.6, 0.12, 0]))
        self.play(*p.to(tall=1), run_time=0.9)
        p.flash(lambda: p.dot(lift(TOP)), size=0.55)                      # the frame ends 0.9 above it
        self.play(top.show(), run_time=0.7)
        self.finish_beat()
        self.top = top

    def b_cards(self):
        self.beat("cards")
        p = self.p
        deck = [(1, "A"), (1, "B"), (1, "B"), (1, "B"), (2, "A"), (3, "A")]
        xs = [RL + 0.42 + 0.98 * i for i in range(4)]
        grid = [np.array([xs[i % 3] + 0.49, CARDS_Y[i // 3], 0]) for i in range(6)]
        backs = [PlayCard(0, "", down=True, h=1.2).move_to(g) for g in grid]
        self.until_phrase("վեց հավասարահավանական քարտ")
        self.play(self.top.hide(), *p.to(tall=0, thin=0.6), FadeOut(self.case), LaggedStart(*[FadeIn(m, shift=UP * 0.12) for m in backs], lag_ratio=0.12), run_time=1.2)
        self.until_phrase("Ամեն քարտի վրա գրված է")
        faces = self.faces = [PlayCard(n, y, h=1.2).move_to(g) for (n, y), g in zip(deck, grid)]
        self.play(LaggedStart(*[m.animate.stretch(0.02, 0) for m in backs], lag_ratio=0.1), run_time=0.6)
        self.remove(*backs)
        for m in faces:
            m.save_state()
            m.stretch(0.02, 0)
        self.play(LaggedStart(*[m.animate.restore() for m in faces], lag_ratio=0.1), run_time=0.7)
        self.until_phrase("Չորսում մեղավորը")
        up, down = CARDS_Y
        where = [(xs[0], up), (xs[1], up), (xs[2], up), (xs[3], up), (xs[0], down), (xs[1], down)]
        dist = at(tex(r"\left(\tfrac23,\ \tfrac16,\ \tfrac16\right)", 44), RC + 1.1, down, 1.62)
        self.play(*[m.animate.move_to([*w, 0]) for m, w in zip(faces, where)], run_time=1.2)
        self.play(FadeIn(dist, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Ահա սկզբնական կետը")
        self.sa, self.sb = ValueTracker(0.0), ValueTracker(0.0)
        p.places = (lambda: START, lambda: START + self.sa.get_value() * (TOP - START), lambda: START + self.sb.get_value() * (CORNER - START))
        p.set(rise=0, stem=1, old=1)
        p.flash(lambda: p.spot("old_foot"))
        self.panel2 = Panel(self, lambda: p.values(), x=4.75, y=-0.75, step=0.72)
        self.play(*p.to(rise=1), run_time=1.3)
        self.play(*self.panel2.show(0), run_time=0.5)
        self.finish_beat()
        self.dist = dist

    def b_split(self):
        self.beat("split")
        p, f = self.p, self.faces
        xs = [RL + 0.42 + 0.98 * i for i in range(4)]
        self.until_phrase("Եթե վկան ասում է ա")
        a, b, (up, down) = [f[0], f[4], f[5]], f[1:4], CARDS_Y
        self.play(FadeOut(self.dist), *[m.animate.move_to([xs[i], up, 0]) for i, m in enumerate(a)], *[m.animate.move_to([xs[i], down, 0]) for i, m in enumerate(b)], run_time=1.0)
        frame_a = panel_box(3.0, 1.38, BLUE, 0).move_to([xs[1], up, 0])
        frame_b = panel_box(3.0, 1.38, BLUE, 0).move_to([xs[1], down, 0])
        self.allow_overlap(frame_a, frame_b)
        self.play(Create(frame_a), run_time=0.5)
        self.until_phrase("ամեն կասկածյալի")                              # one card of each
        self.play(LaggedStart(*[m.animate(rate_func=there_and_back).lit() for m in a], lag_ratio=0.5), run_time=1.8)
        self.until_phrase("կետը բարձրանում է")
        p.set(a=0, b=0)
        ta = Tag(self, tex(r"\left(\tfrac13,\tfrac13,\tfrac13\right)", 34, BLUE), lambda: p.spot("a") + np.array([1.85, 0.25, 0]))
        self.play(*p.to(a=1), self.sa.animate.set_value(1.0), run_time=1.6)
        self.play(*self.furniture("A"), ta.show(), run_time=0.5)
        self.until_phrase("Եթե ասում է բե")
        half = tex(r"\tfrac12", 40, BLUE)
        halves = [half.copy().move_to([xs[3] - 0.05, y, 0]) for y in (up, down)]
        self.play(Create(frame_b), *[FadeIn(m) for m in halves], run_time=0.7)
        self.until_phrase("երեք քարտ")                                    # three cards of one suspect, together
        self.play(*[m.animate(rate_func=there_and_back).lit() for m in b], run_time=0.8)
        self.until_phrase("կետն ընկնում է")
        tb = Tag(self, tex("(1,0,0)", 34, BLUE), lambda: p.spot("b") + np.array([0.75, -0.42, 0]))
        self.play(*p.to(b=1), self.sb.animate.set_value(1.0), run_time=1.6)
        self.play(*self.furniture("B"), tb.show(), self.corner[0].hide(), run_time=0.5)
        self.until_phrase("Միջինը նորից")
        self.play(*p.to(seg=1, thin=1), ta.hide(), tb.hide(), run_time=1.1)
        p.flash(lambda: p.spot("mean"), BLUE, 0.7)
        self.play(*p.to(mean=1), *self.panel2.show(2), run_time=0.7)
        self.until_phrase("կարմիր հատվածը")
        self.play(*p.to(gap=1), run_time=1.2)
        self.play(*self.panel2.show(1), run_time=0.6)
        self.finish_beat()
        self.wait(2.0)
        self.leave(*f, frame_a, frame_b, *halves)

    # ================================================================ why; the cards at the end

    def b_why(self):
        self.beat("why")
        p, cx = self.p, 2.95
        p.view.fly(1.4, zoom=0.50, x=-4.55, y=-1.35)
        self.play(*self.clear(), *self.panel2.hide(), *self.furniture("A", "B", show=False), *[c.hide() for c in self.corner], run_time=1.0)
        self.until_phrase("գումարելիների գումար է")
        s = tex_parts(("H(X)=", r"-p_1\log_2 p_1", r"-\ldots-", r"p_n\log_2 p_n"), 44)
        at(s, cx, 2.75, 7.4)
        self.play(FadeIn(s, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("մինուս տե անգամ")
        gx, gy, wide, high = cx - 2.3, -1.65, 4.6, 5.2
        f = lambda t: -t * np.log2(t) if t > 1e-9 else 0.0
        c2p = lambda t, v: np.array([gx + wide * t, gy + high * v, 0])
        axes = VGroup(Line(c2p(0, 0), c2p(1.06, 0), color=MUTED, stroke_width=2.6), Line(c2p(0, 0), c2p(0, 0.62), color=MUTED, stroke_width=2.6))
        ticks = VGroup(tex("0", 30, MUTED).move_to(c2p(0, 0) + [0, -0.3, 0]), tex("1", 30, MUTED).move_to(c2p(1, 0) + [0, -0.3, 0]), tex("t", 34, MUTED).move_to(c2p(1.06, 0) + [0.25, 0, 0]))
        ts = np.sin(np.linspace(0, np.pi / 2, 120)) ** 2
        graph = VMobject(stroke_color=ORANGE, stroke_width=6).set_points_as_corners([c2p(t, f(t)) for t in ts])
        name = tex(r"-t\cdot\log_2 t", 42, ORANGE).move_to(c2p(0.78, 0.60))
        self.play(*pulse(s[1], s=1.15), FadeIn(axes), FadeIn(ticks), run_time=0.7)
        self.play(Create(graph), FadeIn(name), run_time=1.2)
        self.until_phrase("գոգավոր է")
        a, b = c2p(0.08, f(0.08)), c2p(0.8, f(0.8))
        chord = Line(a, b, color=BLUE, stroke_width=5)
        dots = [self.glow_dot(q, BLUE) for q in (a, b)]
        word = label(W["concave"], 26, ORANGE).move_to(c2p(0.42, 0.20))
        self.play(Create(chord), *[FadeIn(m) for m in dots], FadeIn(word), run_time=0.9)
        self.until_phrase("հին բաշխումը")
        mix = VGroup(tex(r"p=\textstyle\sum w_y\,q_y", 48), tex("w_y=P(y)>0", 34, MUTED)).arrange(RIGHT, buff=0.7).move_to([cx, 0.75, 0])
        self.play(*[FadeOut(m) for m in (axes, ticks, graph, name, chord, *dots, word)], run_time=0.4)
        # which point is which distribution: the letters of the formula stand on the dome
        self.who = [Tag(self, tex(s, 38, c), (lambda k=k, d=d: p.spot(k) + np.array([*d, 0])))
                    for s, c, k, d in (("p", INK, "old", (0.34, 0.08)), ("q_A", BLUE, "a", (0.0, 0.46)), ("q_B", BLUE, "b", (0.46, 0.06)))]
        self.play(FadeIn(mix, shift=UP * 0.08), *[t.show() for t in self.who], *p.to(bump_old=1, bump_a=1, bump_b=1), run_time=0.8)
        self.until_phrase("չի կարող մեծացնել")
        end = at(tex(r"H(X)\ \geq\ \textstyle\sum w_y\,H(q_y)=H(X\,|\,Y)", 48), cx, -0.75, 7.4)
        self.play(FadeIn(end, shift=UP * 0.08), *p.to(bump_a=0, bump_b=0, bump_mean=1), run_time=0.9)
        self.play(*p.to(bump_old=0, bump_mean=0), run_time=0.8)
        self.finish_beat()
        self.wait(1.2)                                                   # the general rule
        self.leave(s, mix, end)

    def b_takeaway(self):
        self.beat("takeaway")
        p = self.p
        ys, x0, z = (2.2, 0.1, -2.05), -6.15, 0.36
        frame = panel_box(13.3, 6.75).move_to([0, 0.1, 0])
        self.allow_overlap(frame)
        self.play(*self.clear(), *[t.hide() for t in self.who], *p.to(all=0), FadeIn(frame), run_time=0.4)
        minis = []
        for y in ys:
            m = Picture(self, pool=330, weight=0.68, zoom=z, x=x0 + SIDE * z / 2, y=y - 0.78)
            m.set(all=0, side=1, bits=1, drawn=1, old=1)
            minis.append(m)
        m1, m2, m3 = minis
        m1.set(a=1)
        for m in (m2, m3):
            m.put(a=1 / 3, b=0)
            m.set(a=1, b=1, seg=1, mean=1)
        tx = -2.45
        rows = [words(t, 27).move_to([tx, y + dy, 0], aligned_edge=LEFT) for t, y, dy in zip(TAKEAWAY, ys, (0, 0.35, 0.35))]
        f2 = tex(r"H(X\,|\,Y)\leq H(X)", 40).move_to([tx, ys[1] - 0.4, 0], aligned_edge=LEFT)
        f3 = tex(r"I(X;Y)=H(X)-H(X\,|\,Y)", 40, RED).move_to([tx, ys[2] - 0.55, 0], aligned_edge=LEFT)
        for m in (*rows, f2, f3):
            m.set_opacity(0.25)
        self.play(*[FadeIn(m) for m in (*rows, f2, f3)], *[a for m in minis for a in m.to(all=0.25)], run_time=0.4)
        self.until_phrase("Մեկ կոնկրետ վկայությունը")
        self.play(*m1.to(all=1), rows[0].animate.set_opacity(1), run_time=0.6)
        self.play(*m1.go(a=1 / 3), run_time=1.5)
        self.until_phrase("Բայց միջինում")
        self.play(*m2.to(all=1), rows[1].animate.set_opacity(1), f2.animate.set_opacity(1), run_time=0.5)
        self.play(*m2.to(bump_mean=1), rate_func=there_and_back, run_time=0.6)
        self.until_phrase("ըստ բոլոր հնարավոր")                           # other ends: the average stays below the curve
        self.play(*m2.go(a=0.70, b=0.05), run_time=1.15)
        self.play(*m2.go(a=1 / 3, b=0.0), run_time=1.1)
        self.until_phrase("այն չի աճում")
        self.play(*pulse(f2, s=1.15), run_time=0.9)
        self.until_phrase("որքանով է այն")                                # the third row line by line, with the voice
        self.play(*m3.to(all=1), rows[2][0].animate.set_opacity(1), run_time=0.7)
        self.until_phrase("միջինում փոքրանում")
        self.play(*m3.to(gap=1), run_time=1.2)
        self.until_phrase("ցույց է տալիս փոխադարձ ինֆորմացիան")
        self.play(rows[2][1].animate.set_opacity(1), f3.animate.set_opacity(1), run_time=0.7)
        self.play(*pulse(f3, s=1.1), run_time=0.8)
        self.until_phrase("միայն այն դեպքում")                            # the ends come together while the voice names the condition
        self.play(*m3.go(a=1 / 6, b=1 / 6), run_time=self.cue("անկախ են", lead=0.4))
        self.until_phrase("անկախ են")
        nil = VGroup(tex("I(X;Y)=0", 40, RED), words(W["independent"], 27, left=False)).arrange(DOWN, buff=0.2)
        at(nil, 5.4, ys[2] - 0.05, 2.0)
        self.play(*m3.to(seg=0, mean=0, a=0, b=0), FadeIn(nil, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.wait(1.8)                                                   # the whole card, with the last formula
        self.minis = minis
        self.leave(frame, *rows, f2, f3, nil)

    def b_task_ask(self):
        self.beat("task_ask")
        p = self.p
        p.places = p.flat
        p.view.jump(phi=90, theta=-90, zoom=ZOOM, persp=0, x=PX, y=PY)
        p.set(opened=0, floor=0, thin=0, seg=0, mean=0, gap=0, a=0, b=0, old=0, stem=0, tall=0, drawn=1, side=1, bits=1)
        p.put(o=1 / 8, a=1 / 8, b=1 / 8)
        self.until_phrase("ձեր հերթը")                                    # the first words of the clip: the head comes while the card goes
        head = at(label(W["your_turn"], 34), RL, 2.75, left=True)
        self.play(*self.clear(rate_func=first), *[m.k["all"].animate(rate_func=first).set_value(0) for m in self.minis],
                  FadeIn(head, shift=UP * 0.08, rate_func=then), run_time=0.8)
        self.play(*p.to(all=1), *self.furniture("0", "1", "one", "chance", "uncertainty"), run_time=0.7)
        self.until_phrase("մեկ ութերորդ է")
        p.flash(lambda: p.spot("old"))
        eighth = self.eighth = Tag(self, tex(r"\tfrac18", 40), lambda: p.spot("old_foot") + np.array([0, -0.46 - 0.24 * p["prop"], 0]))
        self.play(*p.to(old=1, stem=1), eighth.show(), run_time=0.8)
        self.until_phrase("դառնում է մեկ երկրորդ")
        self.play(*p.to(a=1), *p.go(a=0.5), self.t["chance"].hide(), run_time=1.3)
        half = self.half = Tag(self, tex(r"\tfrac12", 40, BLUE), lambda: p.spot("a_foot") + np.array([0, -0.46 - 0.3 * p["disc"], 0]))
        self.play(*self.furniture("A"), half.show(), run_time=0.4)
        self.until_phrase("բե վկայությունից հետո")
        self.play(*p.to(b=1), *p.go(b=0.0), run_time=1.0)
        self.play(*self.furniture("B"), *p.to(seg=1), run_time=0.7)
        self.until_phrase("Որքա՞ն է")
        t1 = at(words(W["task_1"], 27), RL, 1.55, 3.9, left=True)
        self.play(FadeIn(t1, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("որտե՞ղ է")
        t2 = at(words(W["task_2"], 27), RL, 0.45, 3.9, left=True)
        self.play(FadeIn(t2, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        stop = at(VGroup(pause_icon(INK), label(PAUSE, 25)).arrange(RIGHT, buff=0.25), 2.8, -2.1, 3.35, left=True)
        self.play(FadeIn(stop), run_time=0.5)
        self.finish_beat()
        self.think([6.6, -2.1, 0])                                       # the spot of `task_ask` in skew_lines_narrated.py
        self.leave(head, t1, t2, stop)

    def b_task_answer(self):
        self.beat("task_answer")
        p = self.p
        self.play(*self.clear(), run_time=0.5)
        self.until_phrase("պետք է մնա մեկ ութերորդ")
        f1 = at(tex(r"\tfrac18=w\cdot\tfrac12+(1-w)\cdot 0", 42), RC, 2.6, 3.95)
        self.play(*p.to(beam=1, prop=1), self.t["0"].hide(), FadeIn(f1, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("կշիռը մեկ քառորդ է")
        f2 = at(tex(r"P(A)=w=\tfrac14", 42, BLUE), RC, 1.75)
        self.play(*p.to(disc=1), FadeIn(f2, shift=UP * 0.08), run_time=0.9)
        self.until_phrase("Բե-ից դեպի ա")                                 # the way from B to A
        A, B = p.spot("a"), p.spot("b")
        way = Line(B, A, color=INK, stroke_width=9)
        self.play(Create(way), run_time=1.1)
        self.play(FadeOut(way), run_time=0.35)
        self.until_phrase("ճանապարհի մեկ քառորդում է")
        n = np.array([-(A - B)[1], (A - B)[0], 0]) / np.linalg.norm(A - B)
        steps = VGroup(*[Line(B + k / 4 * (A - B) - 0.13 * n, B + k / 4 * (A - B) + 0.13 * n, color=BLUE, stroke_width=4) for k in (1, 2, 3)])
        self.play(LaggedStart(*[FadeIn(m) for m in steps], lag_ratio=0.35), run_time=0.9)
        p.flash(lambda: p.spot("mean"), BLUE, 0.7)
        self.play(*p.to(mean=1), FadeOut(steps[0]), run_time=0.6)          # the first step is the average itself
        steps.remove(steps[0])
        self.until_phrase("մնում է մեկ քառորդ բիթ")
        f3 = VGroup(tex(r"H(X\,|\,Y)=\tfrac14\cdot 1+\tfrac34\cdot 0", 40, BLUE), tex(r"=0{,}25", 40, BLUE)).arrange(DOWN, buff=0.14, aligned_edge=RIGHT)
        at(f3, RC, 0.72, 3.95)
        self.play(FadeIn(f3, shift=UP * 0.08), *p.to(bump_mean=1), run_time=0.8)
        self.until_phrase("Կարմիր հատվածի")
        f4 = at(VGroup(tex(r"H(X)\approx 0{,}54", 40), tex(r"I(X;Y)\approx 0{,}29", 40, RED)).arrange(DOWN, buff=0.2), RC, -0.5)
        self.play(*p.to(gap=1, bump_mean=0), run_time=1.0)
        self.play(FadeIn(f4, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        eight = VGroup(*[Person(k, h=0.72) for k in range(1, 9)]).arrange(RIGHT, buff=0.06).move_to([RC, -2.4, 0])
        fit(eight, 3.95)
        l, r, y = eight[0].get_left()[0], eight[1].get_right()[0], eight.get_top()[1] + 0.12
        over = VMobject(stroke_color=BLUE, stroke_width=4).set_points_as_corners([[l, y, 0], [l, y + 0.1, 0], [r, y + 0.1, 0], [r, y, 0]])
        a = tex("A", 32, BLUE).move_to([(l + r) / 2, y + 0.32, 0])
        word = VGroup(label(W["check"], 22), tex(r"\tfrac28=\tfrac14", 36)).arrange(RIGHT, buff=0.3)
        at(word, RC, -3.15, 3.95)
        self.play(FadeIn(eight), FadeIn(word), run_time=0.6)
        self.play(Create(over), FadeIn(a), run_time=0.5)
        self.wait(1.9)
        self.leave(f1, f2, f3, f4, steps, eight, over, a, word)

    def b_question(self):
        self.beat("question")
        p = self.p
        self.until_phrase("Եվ մի հարց")
        home = label(W["home"], 36).move_to([0, 3.15, 0])
        self.play(*self.clear(), *p.to(all=0), *[t.hide() for t in (self.eighth, self.half)], *self.furniture("0", "1", "one", "uncertainty", "A", "B", show=False), run_time=0.5)
        self.play(FadeIn(home, shift=UP * 0.1), run_time=0.5)
        self.until_phrase("պատասխանը գրեք")
        say = label(W["comments"], 26, MUTED).move_to([0, 2.5, 0])
        self.play(FadeIn(say), run_time=0.6)
        self.until_phrase("Մեղավոր լինելու հավանականությունը")
        people = [Person(i + 1).stand(-5.6 + 1.05 * i, -0.05, 1.35) for i in range(6)]
        ask = at(label(W["guilty?"], 28), -6.05, 1.75, left=True)
        chance = at(tex(r"P(X=2)=\tfrac16", 42), -6.05, -0.6, left=True)
        self.play(*[FadeIn(m) for m in people], FadeIn(ask), run_time=0.8)
        self.until_phrase("նորից մեկ վեցերորդ է")
        self.play(FadeIn(chance, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("կարող է նաև սխալվել")
        witness, err = Person().stand(2.6, -0.05, 1.6), at(words(W["may_err"], 28), 3.45, 1.1, 3.4, left=True)
        slips = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.06, width=0.72, height=0.52, stroke_color=BLUE, stroke_width=3).set_fill(BG, opacity=1), tex(s, 34, BLUE)) for s in "AB"]).arrange(RIGHT, buff=0.25)
        at(slips, 3.45, 0.25, left=True)
        self.play(FadeIn(witness), FadeIn(err), FadeIn(slips), run_time=0.8)
        self.until_phrase("նույն մեղավորի դեպքում")                       # one culprit ...
        self.play(*[m.animate.look(0.45) for m in people[1:]], run_time=0.8)
        self.until_phrase("երկու վկայությունն էլ")                        # ... and both testimonies
        self.play(*pulse(*slips, s=1.35), *[m.animate.look(1) for m in people[1:]], run_time=1.0)
        self.until_phrase("Կարո՞ղ է դրանցից մեկը")
        e1 = at(words(W["end_1"], 28), -6.05, -1.6, left=True)
        e2 = at(label(W["end_2"], 28), -6.05, -2.45, left=True)
        self.play(FadeIn(e1, shift=UP * 0.08), run_time=0.6)
        self.play(*pulse(slips[0], s=1.3), run_time=0.6)
        # what may change and what must not: the two words of the question are underlined when the voice says them
        n = len(W["end_1"][1].split(" ")[0]) - 1                         # letters of the first word, without its comma
        last = len(W["end_1"][1].split(" ")[-1])
        under = [Line([m.get_left()[0], e1[1].get_bottom()[1] - 0.09, 0], [m.get_right()[0], e1[1].get_bottom()[1] - 0.09, 0], color=INK, stroke_width=4)
                 for m in (VGroup(*e1[1].submobjects[:n]), VGroup(*e1[1].submobjects[-last:]))]
        self.until_phrase("փոխել հավանականությունը")
        self.play(Create(under[0]), *pulse(chance, s=1.15), run_time=1.0)
        self.until_phrase("անորոշությունը թողնել")
        self.play(Create(under[1]), run_time=1.0)
        self.until_phrase("կառուցեք օրինակ")
        self.play(FadeIn(e2, shift=UP * 0.08), run_time=0.7)
        self.finish_beat()
        credit = words(W["credit_end"], 22, MUTED, 0.09, left=False).move_to([0, -3.4, 0])
        self.play(FadeIn(credit), run_time=0.7)
        self.wait(3.3)
