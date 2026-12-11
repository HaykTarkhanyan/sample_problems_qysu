"""Shared helpers for the 100 prisoners video (plan: standalone_videos/prisoners_100/PLAN.md).

Boxes with a lid, a number and a slip that pops out; prisoner figures (a head on an orange jumpsuit with the number);
arrows from a box to the box its slip names (right-going above a row, left-going below); boxes laid out on rings, one
per loop, with arrows that follow the ring; and the pure functions the check script uses too (cycles, walk, wins,
swap_slips, simulate, guessing). Palette, fonts and the narrated base scene come from `_discrete.py`.

Quick look at the helpers (from animations/, a few seconds):
    uv run python tools/render_check.py scenes/_prisoners.py PrisonersHelpersDemo
"""
import random
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, ORIGIN, RIGHT, TAU, UP, Arc, Circle, CurvedArrow, FadeIn, FadeOut, Line, Rectangle,
    RoundedRectangle, Succession, VGroup,
)

from _discrete import BG, BLUE, INK, MUTED, ORANGE, RED, label, tex  # noqa: E402,F401

# ---------- the arrangements (box -> slip, both 1-based)

def arr100(seed=509):
    """ARR100: the first shuffle of random.Random(509), also game 1 of the simulation."""
    rng = random.Random(seed)
    p = list(range(100))
    rng.shuffle(p)
    return {i + 1: p[i] + 1 for i in range(100)}


S8 = {1: 5, 2: 7, 3: 8, 4: 4, 5: 3, 6: 1, 7: 2, 8: 6}
T8 = {1: 5, 5: 3, 3: 8, 8: 6, 6: 2, 2: 7, 7: 4, 4: 1}


def cycles(perm):
    """Loops of a permutation given as {box: slip} or a 0-based list; each loop in walking order, loops ordered by
    their first box in the dict's order."""
    p = perm if isinstance(perm, dict) else {i: s for i, s in enumerate(perm)}
    seen, out = set(), []
    for start in p:
        if start in seen:
            continue
        loop, j = [], start
        while j not in seen:
            seen.add(j)
            loop.append(j)
            j = p[j]
        out.append(loop)
    return out


def walk(perm, prisoner, tries):
    """Boxes a prisoner opens with the loop strategy, and the try on which the number is found (None if not)."""
    opened, box = [], prisoner
    for t in range(1, tries + 1):
        opened.append(box)
        if perm[box] == prisoner:
            return opened, t
        box = perm[box]
    return opened, None


def wins(perm, tries):
    return all(len(c) <= tries for c in cycles(perm))


def swap_slips(perm, a, b):
    q = dict(perm)
    q[a], q[b] = perm[b], perm[a]
    return q


def simulate(n, games, seed):
    """Running wins after each game, and per game how many prisoners find their number with the loops."""
    rng = random.Random(seed)
    w, marks, found = 0, [], []
    for _ in range(games):
        p = list(range(n))
        rng.shuffle(p)
        longest = max(len(c) for c in cycles(p))
        w += longest <= n // 2
        marks.append(w)
        found.append(n if longest <= n // 2 else n - longest)
    return marks, found


def guessing(n, games, seed):
    """Per game, how many of n prisoners find their number when each opens half the boxes at random."""
    rng = random.Random(seed)
    return [bin(rng.getrandbits(n)).count("1") for _ in range(games)]


A100 = arr100()
assert sorted((len(c) for c in cycles(A100)), reverse=True) == [32, 30, 20, 6, 6, 3, 2, 1]
assert [A100[b] for b in (3, 27, 58, 91)] == [1, 59, 49, 35]
assert walk(A100, 27, 50) == ([27, 59, 38, 57, 33, 97], 6)
assert cycles(S8) == [[1, 5, 3, 8, 6], [2, 7], [4]]
assert cycles(T8) == [[1, 5, 3, 8, 6, 2, 7, 4]]


# ---------- boxes, slips, prisoners

class Figure(VGroup):
    """A prisoner figure: [0] body, [1] head, [2] number. Recolour with `fig.animate.fill_body(...)` (animating
    fig[0] alone would draw the body over the number)."""

    def fill_body(self, color, opacity=1.0):
        self[0].set_fill(color, opacity=opacity)
        return self


class Slip(VGroup):
    """A slip: [0] paper, [1] number. Recolour with `slip.animate.fill_paper(...)`, for the same reason.
    It always sits on or over its box, so the layout check (HouseScene) does not report its overlaps."""

    layout_ok = True

    def fill_paper(self, color, opacity=1.0):
        self[0].set_fill(color, opacity=opacity)
        return self


class Box(VGroup):
    """A box: body, lid and its number on the front. `open_anims(slip)` lifts the lid and shows the slip above it."""

    def __init__(self, number, w=1.0, h=0.8, num_size=None, stroke=None, show_number=True):
        super().__init__()
        self.number, self.w, self.h = number, w, h
        sw = stroke if stroke is not None else max(1.2, 3.2 * min(w, 1.0))
        self.body = RoundedRectangle(corner_radius=min(w, h) * 0.12, width=w, height=h, stroke_color=MUTED,
                                     stroke_width=sw).set_fill(BG, opacity=1)
        self.lid = RoundedRectangle(corner_radius=min(w, h) * 0.06, width=w * 1.08, height=h * 0.16,
                                    stroke_color=MUTED, stroke_width=sw).set_fill(MUTED, opacity=0.45)
        self.lid.move_to(self.body.get_top())
        self.add(self.body, self.lid)
        self.num = None
        if show_number:
            self.num = tex(str(number), num_size or 32 * h / 0.8, INK)
            self.num.move_to(self.body.get_center() + DOWN * h * 0.06)
            if self.num.width > w * 0.8:
                self.num.scale_to_fit_width(w * 0.8)
            self.add(self.num)

    def slip(self, value, color=INK, size=None, side=UP):
        """A slip (paper) with a number, placed above the box (or beside it), sized from the box's current size."""
        bw, bh = self.body.width, self.body.height
        w = max(bw * 0.7, 0.18)
        paper = RoundedRectangle(corner_radius=w * 0.08, width=w, height=w * 0.64, stroke_width=0)
        paper.set_fill(color, opacity=1)
        t = tex(str(value), size or 40, BG)
        t.scale_to_fit_height(paper.height * 0.62)
        if t.width > paper.width * 0.8:
            t.scale_to_fit_width(paper.width * 0.8)
        s = Slip(paper, t)
        s.next_to(self.body, side, buff=bh * 0.3)
        return s

    def open_anims(self, slip):
        """Lift and tilt the lid; the slip rises out of the box."""
        bh = self.body.height
        self.lid.save_state()
        return [self.lid.animate.rotate(0.5, about_point=self.lid.get_left()).shift(UP * bh * 0.08),
                FadeIn(slip, target_position=self.body.get_center(), scale=0.4)]

    def close_anims(self, slip):
        from manim import Restore
        return [Restore(self.lid), FadeOut(slip, target_position=self.body.get_center(), scale=0.4)]

    def reset_lid(self):
        """Animation that puts the lid back closed on the body wherever the box is now (after moves and scaling,
        when Restore would send it to the old place)."""
        from manim import Transform
        bw, bh = self.body.width, self.body.height
        lid = RoundedRectangle(corner_radius=min(bw, bh) * 0.06, width=bw * 1.08, height=bh * 0.16,
                               stroke_color=MUTED, stroke_width=self.lid.get_stroke_width())
        lid.set_fill(MUTED, opacity=0.45).move_to(self.body.get_top())
        return Transform(self.lid, lid)

    def fill_body(self, color, opacity=1.0):
        """Recolour the body. Animate it through the box (`box.animate.fill_body(...)`), never as
        `box.body.animate...`: animating the body alone draws it again on top of the number, which then disappears
        (draft 3 of the 100 prisoners video: the whole room lost its numbers)."""
        self.body.set_fill(color, opacity=opacity)
        return self

    def stroke_body(self, color):
        self.body.set_stroke(color=color)
        return self

    def flick(self, color=MUTED, run=0.5):
        """A quick open-and-shut for a small box: the body lights up and goes back (number stays on top)."""
        return Succession(self.animate(run_time=run / 2).fill_body(color, 0.7),
                          self.animate(run_time=run / 2).fill_body(BG, 1.0))


def prisoner(number=None, h=0.6, color=ORANGE, show_number=True):
    """A prisoner: a head on an orange jumpsuit with the number. Total height h."""
    body = RoundedRectangle(corner_radius=h * 0.12, width=h * 0.62, height=h * 0.58, stroke_width=0)
    body.set_fill(color, opacity=1)
    head = Circle(radius=h * 0.18, stroke_width=0).set_fill(INK, opacity=1)
    head.next_to(body, UP, buff=h * 0.04)
    g = Figure(body, head)
    if show_number and number is not None:
        # owner, draft 2: "the contrast of 1 on yellow isnt very good" -> bold digits, as large as the body allows
        n = tex(rf"\mathbf{{{number}}}", 40, BG)
        n.scale_to_fit_height(h * 0.34)
        if n.width > h * 0.54:
            n.scale_to_fit_width(h * 0.54)
        n.move_to(body)
        g.add(n)
    return g


def check_mark(target, color=BLUE, size=None):
    m = tex(r"\checkmark", size or max(20, int(60 * target.height)), color)
    m.next_to(target, RIGHT, buff=0.06).shift(UP * target.height * 0.25)
    return m


def cross_mark(target, color=RED, size=None):
    m = tex(r"\times", size or max(20, int(70 * target.height)), color)
    m.next_to(target, RIGHT, buff=0.06).shift(UP * target.height * 0.25)
    return m


# ---------- arrows

def row_arrow(a, b, color=MUTED, width=3.0, tip=0.16, gap=0.06, angle=None):
    """Arrow from box a to box b in a row: right-going from top to top (bulging up), left-going from bottom to bottom
    (bulging down); a box to itself is a small hook under it."""
    if a is b:
        return self_hook(a, color, width, tip)
    ang = -TAU / 4 if angle is None else angle
    if b.get_x() > a.get_x():
        s, e = a.body.get_top() + UP * gap, b.body.get_top() + UP * gap
    else:
        s, e = a.body.get_bottom() + DOWN * gap, b.body.get_bottom() + DOWN * gap
    return CurvedArrow(s, e, angle=ang, color=color, stroke_width=width, tip_length=tip)


def self_hook(box, color=MUTED, width=3.0, tip=0.14):
    r = box.body.height * 0.32
    c = box.body.get_bottom() + DOWN * r * 0.9
    arc = Arc(radius=r, start_angle=TAU * 0.15, angle=-TAU * 0.8, arc_center=c, color=color, stroke_width=width)
    arc.add_tip(tip_length=tip, tip_width=tip)
    return arc


def ring_points(n, centre, radius, start_deg=90):
    """n points on a circle, clockwise from start_deg."""
    c = np.array([centre[0], centre[1], 0.0])
    return [c + radius * np.array([np.cos(np.deg2rad(start_deg - 360 * k / n)),
                                    np.sin(np.deg2rad(start_deg - 360 * k / n)), 0]) for k in range(n)]


def ring_arrows(n, centre, radius, box_size, start_deg=90, color=MUTED, width=3.0, tip=0.14, every=1):
    """Arrows along a ring of n boxes (clockwise), from each box to the next; `every` > 1 draws only some of them
    (big rings) and joins the rest with plain arcs, so the direction still reads."""
    c = np.array([centre[0], centre[1], 0.0])
    if n == 1:
        b = Rectangle(width=box_size, height=box_size).move_to(ring_points(1, centre, radius, start_deg)[0])
        r = box_size * 0.45
        arc = Arc(radius=r, start_angle=TAU * 0.15, angle=-TAU * 0.8, arc_center=b.get_bottom() + DOWN * r * 0.9,
                  color=color, stroke_width=width)
        arc.add_tip(tip_length=tip, tip_width=tip)
        return VGroup(arc)
    step = TAU / n
    gap = min(step * 0.42, (box_size * 0.62) / radius)
    out = VGroup()
    for k in range(n):
        th = np.deg2rad(start_deg) - k * step
        arc = Arc(radius=radius, start_angle=th - gap, angle=-(step - 2 * gap), arc_center=c, color=color,
                  stroke_width=width)
        if k % every == 0:
            arc.add_tip(tip_length=tip, tip_width=tip)
        out.add(arc)
    return out


def straight_arrow(a, b, color=ORANGE, width=4.0, buff=0.1, tip=0.18):
    from manim import Arrow
    return Arrow(a.get_center(), b.get_center(), color=color, stroke_width=width, buff=buff,
                 max_tip_length_to_length_ratio=0.25, tip_length=tip)


def coin(r=0.07, color=MUTED):
    return Circle(radius=r, stroke_color=INK, stroke_width=1).set_fill(color, opacity=1)


def dot_ring(n, centre, radius, color=MUTED, r=0.045):
    from manim import Dot
    return VGroup(*[Dot(p, radius=r, color=color) for p in ring_points(n, centre, radius)])


def mini_perm(perm4, size=0.95, color=INK, arrow_color=MUTED):
    """4 dots on a square with the permutation's arrows (0-based list); a fixed point is a lone dot."""
    from manim import Arrow, Dot
    pts = [np.array(p) * size * 0.28 for p in ((-1, 1, 0), (1, 1, 0), (1, -1, 0), (-1, -1, 0))]
    g = VGroup(*[Dot(p, radius=0.045, color=color) for p in pts])
    arrows = VGroup()
    for i, j in enumerate(perm4):
        if i == j:
            continue
        if perm4[j] == i and j < i:
            continue                       # a swap: one double-headed line, drawn once
        if perm4[j] == i:
            ln = Line(pts[i], pts[j], color=arrow_color, stroke_width=2.2, buff=0.07)
            ln.add_tip(tip_length=0.07, tip_width=0.07)
            ln.add_tip(tip_length=0.07, tip_width=0.07, at_start=True)
            arrows.add(ln)
        else:
            arrows.add(Arrow(pts[i], pts[j], color=arrow_color, stroke_width=2.2, buff=0.07, tip_length=0.08,
                             max_tip_length_to_length_ratio=0.3))
    return VGroup(arrows, g)


# ---------- a quick look

from _template import HouseScene  # noqa: E402


class PrisonersHelpersDemo(HouseScene):
    def construct(self):
        row = VGroup(*[Box(i) for i in range(1, 9)]).arrange(RIGHT, buff=0.5).move_to([0, 0.6, 0])
        boxes = {i + 1: b for i, b in enumerate(row)}
        self.play(FadeIn(row), run_time=0.5)
        arrows = VGroup(*[row_arrow(boxes[i], boxes[S8[i]]) for i in S8])
        self.play(FadeIn(arrows), run_time=0.8)
        s = boxes[3].slip(8)
        self.play(*boxes[3].open_anims(s), run_time=0.6)
        p = prisoner(27, h=0.8).move_to([-5, -2, 0])
        self.play(FadeIn(p), run_time=0.4)
        ring = ring_arrows(5, (3.5, -2.2), 1.0, 0.4)
        self.play(FadeIn(ring), FadeIn(mini_perm([1, 0, 3, 2]).move_to([0, -2.2, 0])), run_time=0.6)
        self.play(*boxes[3].close_anims(s), run_time=0.6)
        self.wait(0.5)
