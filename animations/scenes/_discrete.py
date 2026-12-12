"""Shared helpers for the discrete-math counting videos (plan: discrete/videos/PLAN.md).

Lattice grids and monotone paths with their R/U words, rows of slots ("choose the places"), rows of stars and bars,
the triangle of solution dots of y1 + y2 + y3 = n, and the cards every video uses (pause prompt, takeaway, your
turn). Palette, fonts and HouseScene come from `_template.py` through `_analysis.py`.

Quick look at all helpers (from animations/, a few seconds of video):
    uv run python tools/render_check.py scenes/_discrete.py DiscreteHelpersDemo
"""
import sys
from math import comb
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, ORIGIN, RIGHT, UP, Arc, Create, Dot, FadeIn, FadeOut, Line, RoundedRectangle, Star, TAU,
    VGroup, VMobject,
)

from _analysis import BG, BLUE, INK, MUTED, ORANGE, RED, fit, label, tex, title  # noqa: E402,F401
from _template import HouseScene  # noqa: E402
from narration import NarratedScene  # noqa: E402

PAUSE_TEXT = "Կանգնեցրեք տեսանյութը և փորձեք"
YOUR_TURN = "Ձեր հերթն է"


# ---------- lattice grid and paths

class Grid(VGroup):
    """An a x b lattice (a steps to the right, b up) with nodes. `p(x, y)` is the point of node (x, y) wherever
    the grid has been moved or scaled to (two invisible reference points travel with it)."""

    def __init__(self, a, b, unit=0.55, color=MUTED, stroke_width=2, node_radius=0.035):
        super().__init__()
        self.a, self.b = a, b
        self.lines = VGroup(*[Line(np.array([x * unit, 0, 0]), np.array([x * unit, b * unit, 0]))
                              for x in range(a + 1)],
                            *[Line(np.array([0, y * unit, 0]), np.array([a * unit, y * unit, 0]))
                              for y in range(b + 1)])
        self.lines.set_stroke(color=color, width=stroke_width, opacity=0.8)
        self.nodes = VGroup(*[Dot(np.array([x * unit, y * unit, 0]), radius=node_radius, color=color)
                              for x in range(a + 1) for y in range(b + 1)])
        self._o = Dot(ORIGIN, radius=0, fill_opacity=0, stroke_opacity=0)
        self._e = Dot(np.array([unit, unit, 0]), radius=0, fill_opacity=0, stroke_opacity=0)
        self.add(self.lines, self.nodes, self._o, self._e)

    @property
    def unit(self):
        return self._e.get_center()[0] - self._o.get_center()[0]

    def p(self, x, y):
        return self._o.get_center() + self.unit * np.array([x, y, 0])

    def node(self, x, y):
        return self.nodes[x * (self.b + 1) + y]


def walk(word, start=(0, 0)):
    """The lattice points a word visits, start included: R = one step right, U = one step up."""
    x, y = start
    pts = [(x, y)]
    for s in word:
        if s == "R":
            x += 1
        elif s == "U":
            y += 1
        else:
            raise ValueError(f"step {s!r} in {word!r}: only R and U")
        pts.append((x, y))
    return pts


def path_mob(grid, word, color=BLUE, width=7, start=(0, 0)):
    """The whole path as one polyline."""
    m = VMobject(stroke_color=color, stroke_width=width)
    m.set_points_as_corners([grid.p(x, y) for x, y in walk(word, start)])
    return m


def path_steps(grid, word, color=BLUE, width=7, start=(0, 0)):
    """The path as one Line per step, so each step can be drawn together with its letter."""
    pts = walk(word, start)
    return VGroup(*[Line(grid.p(*a), grid.p(*b), color=color, stroke_width=width) for a, b in zip(pts, pts[1:])])


def word_tex(word, size=40, color=INK):
    """A word of R and U as a MathTex with one part per letter (letter i is word_tex(...)[i]). Upright letters with
    equal gaps: italic R and U kerned unevenly (RU RUU ...) in the first demo render."""
    return tex_parts([rf"\mathrm{{{c}}}" for c in word], size=size, color=color, sep=r"\;")


def tex_parts(parts, size=36, color=INK, sep=" "):
    from manim import MathTex
    return MathTex(*parts, font_size=size, color=color, arg_separator=sep)


def all_words(a, b):
    """All words with a R's and b U's in lexicographic order (R before U)."""
    from itertools import combinations
    n = a + b
    out = ["".join("R" if i in pos else "U" for i in range(n)) for pos in combinations(range(n), a)]
    assert len(out) == comb(n, a)
    return out


def pascal_counts(a, b):
    """Number of monotone paths from (0,0) to every node (x, y), x <= a, y <= b, by left + below."""
    c = {}
    for x in range(a + 1):
        for y in range(b + 1):
            c[x, y] = 1 if x == 0 or y == 0 else c[x - 1, y] + c[x, y - 1]
    assert c[a, b] == comb(a + b, a)
    return c


# ---------- slots ("choose the places")

def slots(n, w=0.62, h=0.72, buff=0.14, numbers=True):
    """n empty boxes in a row, with their place numbers 1..n under them (MUTED)."""
    boxes = VGroup(*[RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=MUTED, stroke_width=2.5)
                     for _ in range(n)]).arrange(RIGHT, buff=buff)
    if not numbers:
        return VGroup(boxes)
    nums = VGroup(*[tex(str(i + 1), 26, MUTED).next_to(b, DOWN, buff=0.12) for i, b in enumerate(boxes)])
    return VGroup(boxes, nums)


# ---------- stars and bars

def star_mob(color=ORANGE, r=0.2):
    return Star(5, outer_radius=r, density=2, color=color, fill_opacity=1, stroke_width=0)


def bar_mob(color=INK, h=0.62, width=7):
    return Line(DOWN * h / 2, UP * h / 2, color=color, stroke_width=width)


def counts_to_row(counts):
    """(2,1,3) -> '**|*|***'."""
    return "|".join("*" * c for c in counts)


def row_to_counts(row):
    return tuple(len(p) for p in row.split("|"))


def star_row(row, spacing=0.62, star_color=ORANGE, bar_color=INK):
    """Symbols of a row like '**|*|***', one per place, the places `spacing` apart (so a bar that moves to
    another place lines up with the stars)."""
    g = VGroup()
    for i, s in enumerate(row):
        m = star_mob(star_color) if s == "*" else bar_mob(bar_color)
        g.add(m.move_to(RIGHT * i * spacing))
    return g


# ---------- the triangle of solution dots

class DotTriangle(VGroup):
    """All non-negative integer solutions of y1 + y2 + y3 = n as dots. Corner "y1 = n" is at the top, "y2 = n" at
    the bottom left, "y3 = n" at the bottom right, so a dot's y1 is its row counted from the bottom side, and in
    general y_i is its distance (in rows) from the side opposite corner i. `pos(y)` follows moves and scaling."""

    def __init__(self, n, side=5.6, radius=0.055, color=BLUE):
        super().__init__()
        self.n = n
        h = side * np.sqrt(3) / 2
        corners = [np.array([0, h * 2 / 3, 0]), np.array([-side / 2, -h / 3, 0]), np.array([side / 2, -h / 3, 0])]
        self._c = VGroup(*[Dot(c, radius=0, fill_opacity=0, stroke_opacity=0) for c in corners])
        self.coords = [(a, b, n - a - b) for a in range(n + 1) for b in range(n + 1 - a)]
        self.dots = VGroup(*[Dot(self._raw(y, corners), radius=radius, color=color) for y in self.coords])
        self._index = {y: i for i, y in enumerate(self.coords)}
        self.add(self._c, self.dots)

    def _raw(self, y, corners):
        return sum(yi * c for yi, c in zip(y, corners)) / self.n

    def corner(self, i):
        return self._c[i].get_center()

    def pos(self, y):
        return self._raw(y, [self.corner(i) for i in range(3)])

    def dot(self, y):
        return self.dots[self._index[tuple(y)]]

    def where(self, pred):
        """The dots whose coordinates satisfy pred((y1, y2, y3)), as a VGroup (the dots themselves, not copies)."""
        return VGroup(*[d for y, d in zip(self.coords, self.dots) if pred(y)])

    def cut_line(self, i, m, color=RED, width=4, extend=0.35):
        """The line y_i = m - 0.5 between the rows y_i = m - 1 and y_i = m: everything beyond it (towards corner i)
        has y_i >= m. Drawn halfway between rows so it never runs over a dot."""
        j, k = [t for t in range(3) if t != i]
        a = np.zeros(3)
        b = np.zeros(3)
        a[i] = b[i] = m - 0.5
        a[j], b[k] = self.n - (m - 0.5), self.n - (m - 0.5)
        pa, pb = self.pos(a), self.pos(b)
        d = (pb - pa) / np.linalg.norm(pb - pa)
        return Line(pa - d * extend, pb + d * extend, color=color, stroke_width=width)


# ---------- people as points, pairs as lines of two kinds (video 4)

FRIEND, STRANGER, UNKNOWN, OFF, INKED, HIDDEN = "friend", "stranger", "unknown", "off", "ink", "hidden"
KIND_STYLE = {   # (solid colour, solid width, solid opacity, dashed opacity); dashed is BLUE, width 5
    FRIEND: (ORANGE, 6, 1.0, 0.0), STRANGER: (BLUE, 5, 0.0, 1.0), UNKNOWN: (MUTED, 2.5, 1.0, 0.0),
    OFF: (MUTED, 2.0, 0.15, 0.0), INKED: (INK, 5, 1.0, 0.0), HIDDEN: (MUTED, 2.5, 0.0, 0.0),
}


def pentagon_points(centre=(-3.5, -0.45), radius=2.15):
    """A..E at 90, 162, 234, 306, 18 degrees round P, as the site's widget; P at the centre."""
    c = np.array([centre[0], centre[1], 0.0])
    pts = {n: c + radius * np.array([np.cos(np.deg2rad(a)), np.sin(np.deg2rad(a)), 0])
           for n, a in zip("ABCDE", (90, 162, 234, 306, 18))}
    pts["P"] = c
    return pts


def circle_points(names, centre, radius, start=90):
    c = np.array([centre[0], centre[1], 0.0])
    k = len(names)
    return {n: c + radius * np.array([np.cos(np.deg2rad(start + 360 * i / k)), np.sin(np.deg2rad(start + 360 * i / k)), 0])
            for i, n in enumerate(names)}


class PeopleGraph(VGroup):
    """Discs at the given points and, for every pair, a holder with a solid and a dashed line between the disc borders.
    A line changes kind by stroke opacity, colour and width of the two versions (a Transform between a Line and a
    DashedLine garbles). `kinds({pair: kind})` returns the animations; `fill(u, v, w, color)` the triangle area."""

    def __init__(self, points, disc=0.28, letters=True, stroke=3, letter_size=30):
        super().__init__()
        from manim import Circle, DashedLine, MathTex
        self.names = list(points)
        self.pts = {n: np.array([p[0], p[1], 0.0] if len(p) == 2 else p, dtype=float) for n, p in points.items()}
        self.lines = {}
        group = VGroup()
        for i, u in enumerate(self.names):
            for v in self.names[i + 1:]:
                a, b = self.pts[u], self.pts[v]
                d = (b - a) / np.linalg.norm(b - a)
                a2, b2 = a + d * disc, b - d * disc
                solid = Line(a2, b2, color=MUTED, stroke_width=2.5)
                dashed = DashedLine(a2, b2, color=BLUE, stroke_width=5, dash_length=0.14).set_stroke(opacity=0)
                h = VGroup(solid, dashed)
                self.lines[(u, v)] = h
                group.add(h)
        self.line_group = group
        self.discs = {}
        dg = VGroup()
        for n in self.names:
            c = Circle(radius=disc, color=INK, stroke_width=stroke).set_fill(BG, opacity=1).move_to(self.pts[n])
            m = VGroup(c, MathTex(n, font_size=letter_size, color=INK).move_to(c)) if letters else VGroup(c)
            self.discs[n] = m
            dg.add(m)
        self.disc_group = dg
        self.add(group, dg)

    def key(self, u, v):
        return (u, v) if (u, v) in self.lines else (v, u)

    def line(self, u, v):
        return self.lines[self.key(u, v)]

    def kind_anims(self, mapping):
        out = []
        for (u, v), k in mapping.items():
            col, w, so, do = KIND_STYLE[k]
            solid, dashed = self.line(u, v)
            out += [solid.animate.set_stroke(color=col, width=w, opacity=so), dashed.animate.set_stroke(opacity=do)]
        return out

    def set_kinds(self, mapping):
        """The same without animation (for building a picture before it is shown)."""
        for (u, v), k in mapping.items():
            col, w, so, do = KIND_STYLE[k]
            solid, dashed = self.line(u, v)
            solid.set_stroke(color=col, width=w, opacity=so)
            dashed.set_stroke(opacity=do)
        return self

    def all_pairs(self):
        return list(self.lines)

    def fill(self, u, v, w, color, opacity=0.25):
        from manim import Polygon
        poly = Polygon(self.pts[u], self.pts[v], self.pts[w], stroke_width=0, fill_color=color, fill_opacity=opacity)
        poly.set_z_index(-1)
        return poly

    def ring(self, u, color=ORANGE, r=0.4):
        from manim import Circle
        return Circle(radius=r, color=color, stroke_width=4).move_to(self.pts[u])

    def marker(self, u, r=0.28):
        """The chosen person: a disc filled INK with the letter in BG."""
        from manim import Circle, MathTex
        return VGroup(Circle(radius=r, stroke_width=0).set_fill(INK, opacity=1),
                      MathTex(u, font_size=30, color=BG)).move_to(self.pts[u])


def one_colour_triangles(colouring, names):
    """All triangles whose three lines have one kind, as (u, v, w, kind); colouring maps sorted pairs to kinds."""
    from itertools import combinations
    out = []
    for u, v, w in combinations(names, 3):
        ks = {colouring[tuple(sorted(p))] for p in ((u, v), (u, w), (v, w))}
        if len(ks) == 1:
            out.append((u, v, w, ks.pop()))
    return out


def proof_triangle(colouring, person, names):
    """The triangle the video's proof finds from `person`: the bigger group of its lines (3 or more), its first three
    ends in name order, a line of that kind among them closes a triangle with the person, otherwise the three ends
    form a triangle of the other kind. Returns (triangle, kind, the three ends, bigger kind)."""
    others = [n for n in names if n != person]
    by = {FRIEND: [], STRANGER: []}
    for n in others:
        by[colouring[tuple(sorted((person, n)))]].append(n)
    big = FRIEND if len(by[FRIEND]) >= 3 else STRANGER
    a, b, c = by[big][:3]
    for x, y in ((a, b), (a, c), (b, c)):
        if colouring[tuple(sorted((x, y)))] == big:
            return (person, x, y), big, (a, b, c), big
    return (a, b, c), (STRANGER if big == FRIEND else FRIEND), (a, b, c), big


def mini_star(kinds, spoke=0.38, centre=ORIGIN, thick=None):
    """A dot with five spokes of the given kinds (FRIEND solid ORANGE, STRANGER dashed BLUE); `thick` = the kind
    whose spokes are drawn thicker."""
    from manim import DashedLine
    g = VGroup(Dot(centre, radius=0.06, color=INK))
    for i, k in enumerate(kinds):
        ang = np.deg2rad(90 + 72 * i)
        end = np.array(centre) + spoke * np.array([np.cos(ang), np.sin(ang), 0])
        w = 6 if thick == k else 3.5
        g.add(Line(centre, end, color=ORANGE, stroke_width=w) if k == FRIEND else
              DashedLine(centre, end, color=BLUE, stroke_width=w, dash_length=0.07))
    return g


# ---------- cards

def framed(body, pad_w=0.7, pad_h=0.5, color=MUTED):
    frame = RoundedRectangle(corner_radius=0.15, width=body.width + pad_w, height=body.height + pad_h,
                             stroke_color=color, stroke_width=2.5).set_fill(BG, opacity=0.96).move_to(body)
    return VGroup(frame, body)


def pause_icon(color=ORANGE, h=0.42):
    bars = VGroup(*[Line(DOWN * h / 2, UP * h / 2, color=color, stroke_width=9) for _ in range(2)])
    return bars.arrange(RIGHT, buff=0.14)


def pause_card(question):
    """The pause prompt: the icon, PAUSE_TEXT and the question (a mobject), framed in ORANGE. Returns (card, ring);
    the ring (an empty arc) is grown by the scene over about 3 s with Create."""
    head = VGroup(pause_icon(), label(PAUSE_TEXT, 30, ORANGE)).arrange(RIGHT, buff=0.3)
    body = VGroup(head, question).arrange(DOWN, buff=0.35)
    card = framed(body, color=ORANGE)
    ring = Arc(radius=0.3, start_angle=TAU / 4, angle=-TAU, color=ORANGE, stroke_width=6)
    ring.next_to(card, RIGHT, buff=0.3)
    return card, ring


OPTION_LETTERS = ("ա", "բ", "գ")


def predict_card(question, options, compact=False, pause_lines=None, color=ORANGE):
    """The predict card of plan v2: PAUSE_TEXT, the question and three options lettered ա) բ) գ). Returns
    (card, rows); rows[i] is VGroup(letter, option) so the scene can mark the right one and tag the wrong ones.
    compact=True puts the header on two lines, for side panels about 6 units wide (Codex review of videos 4-5: the
    one-line header made the card 7.7 units wide, and shrinking it pushed the options under Text 22)."""
    # pause_lines: the header's wording as (first line, second line); the 100 prisoners video uses
    # ("Դադար տվեք", "և մտածեք") (owner, 2026-12-11); the default keeps the discrete videos' wording
    # color: ORANGE in the series; the Penney video passes INK because ORANGE means heads there (owner, Q5)
    first, second = pause_lines or ("Կանգնեցրեք տեսանյութը", "և փորձեք")
    if compact:
        words = VGroup(label(first, 24, color), label(second, 24, color))
        head = VGroup(pause_icon(color, h=0.5), words.arrange(DOWN, buff=0.06, aligned_edge=LEFT)).arrange(RIGHT, buff=0.25)
    else:
        text = f"{first} {second}" if pause_lines else PAUSE_TEXT
        head = VGroup(pause_icon(color), label(text, 28, color)).arrange(RIGHT, buff=0.3)
    rows = VGroup(*[VGroup(label(f"{l})", 28, color), o).arrange(RIGHT, buff=0.25)
                    for l, o in zip(OPTION_LETTERS, options)]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
    body = VGroup(head, question, rows).arrange(DOWN, buff=0.35)
    rows.align_to(body, LEFT).shift(RIGHT * 0.3)
    return fit(framed(body, color=color)), rows


def right_mark(row, color=BLUE):
    """A frame and a check mark for the right option."""
    from manim import SurroundingRectangle
    box = SurroundingRectangle(row, color=color, buff=0.1, stroke_width=3, corner_radius=0.08)
    tick = tex(r"\checkmark", 34, color).next_to(box, RIGHT, buff=0.15)
    return VGroup(box, tick)


def plate(mob, pad=0.06):
    """A number on a background plate, so a grid line behind it does not cut through the digits."""
    back = RoundedRectangle(corner_radius=0.05, width=mob.width + 2 * pad, height=mob.height + 2 * pad,
                            stroke_width=0).set_fill(BG, opacity=1).move_to(mob)
    return VGroup(back, mob)


def numbered(items, size=26, num_color=ORANGE, buff=0.3):
    """Rows '1. ...', where each item is a mobject (a label or a row of parts)."""
    rows = VGroup()
    for i, it in enumerate(items, 1):
        rows.add(VGroup(tex(f"{i}.", 30, num_color), it).arrange(RIGHT, buff=0.22))
    return rows.arrange(DOWN, buff=buff, aligned_edge=LEFT)


def your_turn_card(tasks, footer=None):
    """The call-to-action card: the heading YOUR_TURN, numbered tasks, an optional footer (answers, next video)."""
    parts = [label(YOUR_TURN, 34, ORANGE), numbered(tasks)]
    if footer is not None:
        parts.append(footer)
    body = VGroup(*parts).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    return fit(framed(body, color=ORANGE))


def takeaway_card(rows):
    body = VGroup(*rows).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
    return fit(framed(body))


# ---------- scene base

class DiscreteNarrated(NarratedScene, HouseScene):
    """Base of the three counting videos: narration sync from NarratedScene, frame warnings from HouseScene."""

    def fade_all(self, keep=(), run_time=0.7):
        gone = [m for m in self.mobjects if m not in keep]
        if gone:
            self.play(*[FadeOut(m) for m in gone], run_time=run_time)

    def phrase_time(self, phrase, lead=0.3):
        """The scene time at which the voice reaches `phrase` in the current beat (as until_phrase estimates it), for
        loops that run until a cue; the scene must still call until_phrase with the same literal so check_anchors
        sees it."""
        text = self._beats[self._key]["text"]
        i = text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        return self._t0 + i / len(text) * self._dur - lead

    def ring(self, card, seconds=6.0, color=ORANGE):
        """The thinking time after a predict card's question: a ring fills beside the card, then fades."""
        r = Arc(radius=0.32, start_angle=TAU / 4, angle=-TAU, color=color, stroke_width=7)
        for side in (RIGHT, DOWN, LEFT, UP):               # the first side with room (video 5: under the card it ran off)
            r.next_to(card, side, buff=0.2)
            if r.get_right()[0] <= 6.8 and r.get_left()[0] >= -6.8 and r.get_bottom()[1] >= -3.75 and r.get_top()[1] <= 3.1:
                break
        self.play(Create(r), run_time=seconds)
        self.play(FadeOut(r), run_time=0.3)

    def pause_prompt(self, question, at=None, seconds=3.0, keep=False):
        """Show the pause card (centred, or moved to `at`), grow the ring for `seconds`, and return the card so
        the scene can put the answer next to it. With keep=False the ring fades at the end."""
        card, ring = pause_card(question)
        if at is not None:
            VGroup(card, ring).move_to(at)
        self.play(FadeIn(card, shift=UP * 0.2), run_time=0.6)
        self.play(Create(ring), run_time=seconds)
        if not keep:
            self.play(FadeOut(ring), run_time=0.3)
        return card


class DiscreteHelpersDemo(HouseScene):
    """A few seconds showing each helper, for checking the layout of the helpers alone."""

    def construct(self):
        g = Grid(7, 8, unit=0.5).to_edge(LEFT, buff=0.6).shift(DOWN * 0.2)
        w = "RURUURURRURUURU"
        steps = path_steps(g, w)
        word = word_tex(w, 32).next_to(g, DOWN, buff=0.25)
        self.play(FadeIn(g), run_time=0.5)
        self.play(*[Create(s) for s in steps], FadeIn(word), run_time=1.5)
        tri = DotTriangle(22, side=5.0, radius=0.045).to_edge(RIGHT, buff=0.6).shift(UP * 0.4)
        self.play(FadeIn(tri), run_time=0.8)
        cut = tri.cut_line(0, 12)
        self.play(Create(cut), tri.where(lambda y: y[0] >= 12).animate.set_color(RED), run_time=1.0)
        row = star_row(counts_to_row((2, 1, 3))).next_to(tri, DOWN, buff=0.4)
        self.play(FadeIn(row), run_time=0.5)
        card, ring = pause_card(tex(r"\binom{4}{2}=\ ?", 40))
        self.play(FadeIn(card), Create(ring), run_time=1.0)
        self.wait(1.0)
