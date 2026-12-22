"""Parts of the elimination video (scenes/elimination_narrated.py): the stage with the three planes of Example 5.11, the
flat pictures with two lines, the rows with their cards, small marks. No Armenian text here; it is in the scene file.

Everything that comes and goes has a tracker `op` (Shown, Row, Operation, the items of a Space), so one play can take a plain
dictionary {tracker: value} from several places and nothing is animated twice (`ElimBase.go`).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DEGREES, DOWN, LEFT, RIGHT, UP, Arc, Circle, Create, DashedVMobject, FadeOut, Line, MathTex, RoundedRectangle,
    ValueTracker, VGroup, VMobject, Wait, config, linear, logger, smooth, squish_rate_func, there_and_back,
)

from _la3d import (  # noqa: E402
    BG, BLUE, INK, MUTED, ORANGE, RED, Glyphs, LA3DNarrated, LiveRow, Operation, PathView, Pool, Turn, View, _CIRCLE,
    _corners, _Raw, _Seg, _Sprite, clip_line, label, number_text, tex, whole_frames,
)
from elimination_cues import Cues  # noqa: E402

# ---------------------------------------------------------------- places on the screen (from the test shot)
LEFT_X, UP_Y = -3.42, 0.36                          # the middle of the picture
X0 = 0.85                                           # left end of the panel with the rows
YS = (1.95, 0.35, -1.25)                            # baselines of the rows R1, R2, R3
PANEL = 3.7                                         # the middle of the panel
OP_DY = -0.52                                       # the operation line under a row
COLORS = (BLUE, ORANGE, RED)

# ---------------------------------------------------------------- Example 5.11
P = np.array([3.0, -1.0, 2.0])
R1, R2, R3 = np.array([0.0, 1, 1, 1]), np.array([2.0, -1, 1, 9]), np.array([1.0, -1, -1, 2])
X3, YZ, Y1 = np.array([1.0, 0, 0, 3]), np.array([0.0, -1, 1, 3]), np.array([0.0, 1, 0, -1])
STEEP = np.arctan(np.sqrt(2.0))                     # the angle of turns 1 and 2; turns 3 and 4 are 45 degrees


def c1(s):
    return 1 - np.tan(STEEP * (1 - s)) / np.sqrt(2)          # R3 + c R1, even in the angle


def c2(s):
    return 2 - np.sqrt(2) * np.tan(STEEP * (1 - s))          # R2 - c R3, with R3: x = 3


def c3(s):
    return np.tan(np.pi / 4 * s)                             # R2 - c R1, with R2: -y + z = 3


def c4(s):
    return 1 - np.tan(np.pi / 4 * (1 - s))                   # R1 - c R2, with R2: y = -1


def even(n0, n1, c_end):
    """c(s) for the row n0 + c n1 with an even turn: the angle of the normal grows evenly from c = 0 to c = c_end."""
    n0, n1 = np.asarray(n0, float), np.asarray(n1, float)
    u = n0 / np.linalg.norm(n0)
    end = n0 + c_end * n1
    v = end - (end @ u) * u
    v = v / np.linalg.norm(v)
    whole = np.arctan2(end @ v, end @ u)

    def c(s):
        if s <= 0 or s >= 1:
            return 0.0 if s <= 0 else float(c_end)
        m = np.cos(whole * s) * u + np.sin(whole * s) * v        # n0 + c n1 = k m, solved for c in the plane of u and v
        w = np.array([-(m @ v), m @ u])
        return float(-(np.array([n0 @ u, n0 @ v]) @ w) / (np.array([n1 @ u, n1 @ v]) @ w))
    return c


# ---------------------------------------------------------------- things that show and hide by a tracker

class Shown(VGroup):
    """Static things whose opacity follows the tracker op. slide = a vector: they arrive from there."""

    def __init__(self, *mobs, at=0.0, slide=None):
        super().__init__(*mobs)
        self.op = ValueTracker(at)
        self.base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in self.get_family() if len(m.points)]
        self.home, self.slide, self.last = self.get_center(), slide, None
        self.add_updater(Shown.follow)
        self.follow()

    def follow(self):
        a = self.op.get_value()
        if a == self.last:
            return
        self.last = a
        for m, f, s in self.base:
            m.set_fill(opacity=f * a)
            m.set_stroke(opacity=s * a)
        if self.slide is not None:
            self.move_to(self.home + (1 - a) * np.asarray(self.slide, float))


class Row(LiveRow):
    """A LiveRow in the style of the test shot. close_by (0..1) brings the = next to the last letter that is left (for a
    finished row: 'x = 3' instead of 'x      = 3'); lift moves the row up."""

    def __init__(self, get_row, at, color, size=42, step=1.12, **kw):
        self.close_by, self.lift = ValueTracker(0.0), ValueTracker(0.0)
        super().__init__(get_row, at, size=size, color=color, step=step, **kw)
        self.op.set_value(0.0)
        self.redo(self)                                            # drawn hidden: nothing redraws it in a still wait

    def redo(self, _):
        r, g, a, k = self.get_row(), self.g, self.op.get_value(), self.close_by.get_value()
        out, before, x0, y0, last = [], 0.0, self.at[0], self.at[1] + self.lift.get_value(), None
        if a < 0.003:
            return self.draw([])
        for i, v in enumerate(r[:-1]):
            if abs(v) < 1e-6:
                continue
            last = i
            o = min(1.0, abs(v) / self.fade_below) if self.fade_below else 1.0
            s = "" if abs(abs(v) - 1) < 1e-6 else number_text(v, self.digits)
            right = x0 + (i + 1) * self.step
            left = right - g.width("xyzt"[i]) - g.width(s)
            out += g.text(s + "xyzt"[i], left, y0, self.col, a * o)[0]
            sign = o if v < 0 else min(o, before)
            if sign > 0:
                out += g.text("-" if v < 0 else "+", left - g.width("+") * 1.12, y0, self.col, a * sign)[0]
            before = max(before, o)
        x = x0 + (len(r) - 1) * self.step
        if last is None:
            out += g.text("0", x - g.width("0"), y0, self.col, a)[0]
        else:
            x += k * (x0 + (last + 1) * self.step - x)
        more, x = g.text("=", x + 0.12, y0, self.col, a)
        d = r[-1]
        more2, _ = g.text(("-" if d < -1e-6 else "") + number_text(d, self.digits), x + 0.12, y0, self.col, a)
        self.draw([*out, *more, *more2])

    def letter(self, i):
        """The middle of letter i on the screen."""
        g = self.g
        return np.array([self.at[0] + (i + 1) * self.step - g.width("xyzt"[i]) / 2, self.at[1] + 0.1, 0])

    def span(self, i, value=1.0):
        """Left and right end of term i with its coefficient and sign."""
        g = self.g
        right = self.at[0] + (i + 1) * self.step
        s = "" if abs(abs(value) - 1) < 1e-6 else number_text(value, self.digits)
        return right - g.width("xyzt"[i]) - g.width(s) - g.width("+") * 1.12, right


class Number(Pool):
    """A live number get() with its left end and baseline at `at`, shown and hidden by op."""

    def __init__(self, get, at, size=38, digits=2, color=INK):
        super().__init__(12)
        self.op = ValueTracker(0.0)
        g = Glyphs.of(size)

        def redo(m):
            v, a = float(get()), self.op.get_value()
            s = number_text(v, digits)
            s = ("-" if v < 0 and float(s.replace(",", ".")) != 0 else "") + s
            m.draw(g.text(s, at[0], at[1], color, a)[0] if a > 0.003 else [])
        redo(self)
        self.add_updater(redo)


class GrowingCard(VMobject):
    """A frame whose lower edge follows the tracker `bottom` (the takeaway card grows with its lines)."""

    def __init__(self, x0, x1, top, bottom, color=MUTED, width=2.0, radius=0.16):
        super().__init__(stroke_color=color, stroke_width=width)
        self.op, self.bottom = ValueTracker(0.0), ValueTracker(bottom)

        def follow(m):
            y = self.bottom.get_value()
            m.set_points(RoundedRectangle(corner_radius=radius, width=x1 - x0, height=top - y).points)
            m.move_to([(x0 + x1) / 2, (top + y) / 2, 0]).set_stroke(opacity=self.op.get_value())
        follow(self)
        self.add_updater(follow)


def box(x0, x1, y0, y1, color=INK, width=2.5, dashed=False, radius=0.08):
    """A frame drawn round something on purpose. A plain path, not a Rectangle: the layout check then still reports a frame
    that cuts a text, but not everything that is inside it."""
    r = RoundedRectangle(corner_radius=radius, width=x1 - x0, height=y1 - y0).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
    m = VMobject(stroke_color=color, stroke_width=width).set_points(r.points)
    return DashedVMobject(m, num_dashes=26, dashed_ratio=0.55) if dashed else m


def plated(mob, pad=0.05, a=0.88):
    """A number or a name on a patch of background, so a line behind it does not cut through it."""
    back = VMobject(stroke_width=0).set_points(_corners(np.array(
        [mob.get_corner(c) + pad * c for c in (DOWN + LEFT, DOWN + RIGHT, UP + RIGHT, UP + LEFT)]), closed=True))
    return VGroup(back.set_fill(BG, opacity=a), mob)


def around(mob, pad=0.12, **kw):
    return box(mob.get_left()[0] - pad, mob.get_right()[0] + pad, mob.get_bottom()[1] - pad, mob.get_top()[1] + pad, **kw)


def check(at=None, size=40):
    m = tex(r"\checkmark", size, INK)
    return m if at is None else m.move_to(at)


def cross(at=None, r=0.15, width=6):
    m = VGroup(Line([-r, -r, 0], [r, r, 0]), Line([-r, r, 0], [r, -r, 0])).set_stroke(INK, width)
    return m if at is None else m.move_to(at)


def row_name(i, y, color, size=40):
    return MathTex(f"R_{i + 1}", font_size=size, color=color).move_to((X0 + 0.2, y + 0.13, 0))


def row_card(y, color, middle=PANEL, width=6.1):
    return RoundedRectangle(corner_radius=0.14, width=width, height=1.42, stroke_width=1.6, stroke_color=color) \
        .set_fill(color, opacity=0.11).set_stroke(opacity=0.8).move_to((middle, y - 0.13, 0)).set_z_index(-1)


def under(y, x=X0 + 0.62):
    """Where the operation line of the row with baseline y starts."""
    return np.array([x, y + OP_DY, 0])


def op_tex(parts, y, size=36, x=X0 + 0.62):
    """A static operation line; parts = [(tex, colour), ...]."""
    m = MathTex(*[p for p, _ in parts], font_size=size)
    for piece, (_, c) in zip(m, parts):
        piece.set_color(c)
    return m.move_to(under(y, x), aligned_edge=LEFT)


# ---------------------------------------------------------------- marks inside a Space

def square(sp, point, r=0.1):
    """A sample point: a small hollow square. The glowing dot is only ever the solution."""
    def build(a, _):
        q = sp.w(point() if callable(point) else point)

        def draw(view):
            c = view.screen(q)[0]
            path = _corners(c + r * np.array([[-1, -1, 0], [1, -1, 0], [1, 1, 0], [-1, 1, 0]]), closed=True)
            return [_Raw(path, BG, 0.75 * a, INK, 3.2, a)]
        return [_Sprite(q, draw, True)]
    return sp._add(build)


def circle(sp, point, r=0.2, width=3.5):
    """A ring round a point."""
    def build(a, _):
        q = sp.w(point)
        return [_Sprite(q, lambda view: [_Raw(view.screen(q)[0] + r * _CIRCLE, None, 0, INK, width, a)], True)]
    return sp._add(build)


def chevron(sp, tip, d, size=0.2, color=INK, width=4.5):
    """The mark of parallel lines: an arrow head on the line at `tip`, along the direction d (screen units)."""
    d = np.asarray(d, float) / np.linalg.norm(d)
    n = np.array([-d[1], d[0], 0])

    def build(a, _):
        t = sp.w(tip)
        return [_Seg(t - size * d + s * 0.62 * size * n, t, color, width, a, 0, 0, True) for s in (1, -1)]
    return sp._add(build)


class FollowView(View):
    """The same direction of looking as another view, at another place of the screen and without perspective."""

    def __init__(self, main, **fixed):
        super().__init__(**fixed)
        self.main = main

    def get(self, name):
        return self.main().get(name) if name in ("phi", "theta") else super().get(name)


# ---------------------------------------------------------------- pictures

class Flat:
    """A flat picture: axes with ticks and lines a x + b y = d, drawn by a Space seen from above, so lines, glow and marks
    are those of the 3D pictures."""

    def __init__(self, scene, xr=(-1, 6), yr=(-1, 6), unit=0.8, middle=(LEFT_X, UP_Y), size=26, numbers=True):
        self.scene, (x0, x1), (y0, y1) = scene, xr, yr
        self.sp = sp = scene.space(origin=((x0 + x1) / 2, (y0 + y1) / 2, 0), unit=unit, box=((x0, y0, -1), (x1, y1, 1)),
                                   phi=0, theta=-90, persp=0, sx=middle[0], sy=middle[1], pool=600)
        self.axes = [sp.arrow((x0, 0, 0), (x1 + 0.25, 0, 0), MUTED, 2.5, tip=0.17),
                     sp.arrow((0, y0, 0), (0, y1 + 0.25, 0), MUTED, 2.5, tip=0.17)]
        self.xs, self.ys = [x for x in range(x0 + 1, x1) if x], [y for y in range(y0 + 1, y1) if y]
        t = 0.055 / unit
        self.axes += [sp.seg((x, -t, 0), (x, t, 0), MUTED, 2) for x in self.xs]
        self.axes += [sp.seg((-t, y, 0), (t, y, 0), MUTED, 2) for y in self.ys]
        self.names = scene.new(tex("x", 34, MUTED).move_to(sp.at((x1 + 0.25, 0, 0)) + 0.24 * DOWN + 0.02 * LEFT),
                               tex("y", 34, MUTED).move_to(sp.at((0, y1 + 0.25, 0)) + 0.24 * LEFT))
        x_num = [plated(tex(str(x), size, MUTED).move_to(sp.at((x, 0, 0)) + 0.26 * DOWN)) for x in self.xs]
        y_num = [plated(tex(str(y), size, MUTED).move_to(sp.at((0, y, 0)) + 0.25 * LEFT)) for y in self.ys]
        self.nums = scene.new(*x_num, *y_num) if numbers else None
        if numbers:
            scene.allow_overlap(self.nums)

    def ops(self, a=1.0):
        out = {i.op: a for i in self.axes}
        out[self.names.op] = a
        if self.nums is not None:
            out[self.nums.op] = a
        return out

    def ends(self, r):
        n = np.array([r[0], r[1], 0.0])
        if np.linalg.norm(n) < 1e-7:
            return None
        return clip_line(n * r[-1] / (n @ n), np.array([-n[1], n[0], 0]) / np.linalg.norm(n), self.sp.lo, self.sp.hi)

    def line(self, get_row, color, width=4.6, glow=0.35, top=False):
        """The line of a row; item.act (0..1) makes it the active one (thicker, brighter glow)."""
        sp, act = self.sp, ValueTracker(0.0)
        get = get_row if callable(get_row) else (lambda: get_row)

        def build(a, g):
            e = self.ends(get())
            if e is None or g < 1e-3:
                return []
            p, q, k = sp.w(e[0]), sp.w(e[1]), act.get_value()
            return [_Seg(p, p + g * (q - p), color, width + 1.0 * k, a, glow + 0.35 * k, 0, top)]
        item = sp._add(build)
        item.act, item.row, item.color = act, get, color
        return item

    def trail(self, row_at, turn, color):
        """Where a turning line has just been, and the place it started from (Space.trail for lines)."""
        sp = self.sp

        def build(a, _):
            u, out = turn.u.get_value(), []
            if u <= 0:
                return out
            rows = [(row_at(0.0), 0.45 * min(1.0, 6 * u))]
            for k, o in enumerate((0.50, 0.34, 0.22, 0.12), 1):
                lag = k * Turn.LAG / 4
                if turn.s() - turn.s(lag) > 1e-3:
                    rows.append((row_at(turn.s(lag)), o))
            for r, o in rows:
                e = self.ends(r)
                if e is not None:
                    out.append(_Seg(sp.w(e[0]), sp.w(e[1]), color, 1.8, o * a))
            return out
        return sp._add(build)

    def dot(self, p):
        return self.sp.dot((*p, 0), INK, 0.10, glow=1.0, top=True)

    def at(self, x, y):
        return self.sp.at((x, y, 0))


class Stage:
    """The three planes of Example 5.11, their rows, cards, operations, hinges and trails, as in the test shot."""
    TURNS = {1: (2, 0, 1), 2: (1, 2, 0), 3: (1, 0, 2), 4: (0, 1, 2)}      # turn: (plane that turns, fixed plane, ghost)

    def __init__(self, scene, phi=62, theta=118):
        self.scene = scene
        self.sp = sp = scene.space(origin=P, unit=1.02, box=2.0, phi=phi, theta=theta, persp=0.04, sx=LEFT_X, sy=UP_Y)
        self.box = sp.frame()
        self.small = small = scene.space(unit=0.58, box=1.0, pool=300)
        small.view = FollowView(lambda: sp.view, persp=0.0, sx=-6.05, sy=-3.02)
        self.axes, self.names = small.axes(1.15, at=(0, 0, 0), size=32, color=MUTED)
        self.axis_lit = [small.arrow((0, 0, 0), 1.15 * e, INK, 4.5, tip=0.2) for e in np.eye(3)]
        self.t = {k: Turn() for k in (1, 2, 3, 4)}
        self.swing, self.halved = ValueTracker(0.0), False
        t = self.t

        def row3():
            return R3 + (c1(t[1].s()) + self.swing.get_value()) * R1

        def row2():
            return R2 - c2(t[2].s()) * X3 if t[3].u.get_value() <= 0 else YZ - c3(t[3].s()) * R1

        def row1():
            return R1 - c4(t[4].s()) * Y1

        along2 = lambda: np.array([0.0, 1, 1] if t[2].u.get_value() < 1 + Turn.LAG - 1e-6 else [1.0, 0, 0])  # noqa: E731
        self.p = [sp.plane(row1, BLUE, along=(1, 0, 0)), sp.plane(row2, ORANGE, along=along2), sp.plane(row3, RED, along=(0, -1, 1))]
        p = self.p
        self.pairs = {(0, 1): sp.hinge(p[0], p[1], INK, 2.0, 0.0, False), (0, 2): sp.hinge(p[0], p[2], INK, 2.0, 0.0, False),
                      (1, 2): sp.hinge(p[1], p[2], INK, 2.0, 0.0, False)}
        self.trails = {1: sp.trail(lambda s: R3 + c1(s) * R1, t[1], RED), 2: sp.trail(lambda s: R2 - c2(s) * X3, t[2], ORANGE),
                       3: sp.trail(lambda s: YZ - c3(s) * R1, t[3], ORANGE), 4: sp.trail(lambda s: R1 - c4(s) * Y1, t[4], BLUE)}
        h13, h23, h12 = [sp.hinge(p[a], p[b], width=6, start=P) for a, b in ((0, 2), (1, 2), (0, 1))]
        self.hinges = {1: h13, 2: h23, 3: h12, 4: h12}
        self.glow = {1: sp.hinge(p[0], p[2], width=15, start=P), 3: sp.hinge(p[0], p[1], width=15, start=P)}  # for a pulse
        self.dot = sp.dot(P, INK, 0.10, glow=1.0, top=True)

        rows = (lambda: p[0].row(), lambda: p[1].row() * (-0.5 if self.halved else 1.0), lambda: p[2].row())
        self.cards = [scene.new(row_card(y, c)) for y, c in zip(YS, COLORS)]
        self.rows = [scene.keep(Row(get, (X0 + 0.5, y, 0), c)) for get, y, c in zip(rows, YS, COLORS)]
        self.name = [scene.new(row_name(i, y, c)) for i, (y, c) in enumerate(zip(YS, COLORS))]
        self.ops = {
            1: Operation("R_3", "+", lambda: c1(t[1].s()) + self.swing.get_value(), "R_1", under(YS[2]), (RED, BLUE)),
            2: Operation("R_2", "-", lambda: c2(t[2].s()), "R_3", under(YS[1]), (ORANGE, RED)),
            3: Operation("R_2", "-", lambda: c3(t[3].s()), "R_1", under(YS[1]), (ORANGE, BLUE)),
            4: Operation("R_1", "-", lambda: c4(t[4].s()), "R_2", under(YS[0]), (BLUE, ORANGE))}
        for o in self.ops.values():
            scene.keep(o)
        self.by_two = scene.new(op_tex([("R_2", ORANGE), (r":(-2)", INK)], YS[1]))
        self.walls = [sp.tag(tex(s, 36, c), q, direction=d, buff=0.14) for s, c, q, d in (
            ("z=2", BLUE, (1, -3, 2), RIGHT), ("y=-1", ORANGE, (1, -1, 0), DOWN + RIGHT), ("x=3", RED, (3, 1, 0), LEFT * 0.6 + DOWN))]

    # ---- targets for ElimBase.go
    def frame(self, a=1.0):
        return {self.box.op: a, **{i.op: a for i in self.axes}, **{n.op: a for n in self.names}}

    def focus(self, k, op=True):
        """Everything as it has to be for turn k: the hinge lit, its two planes bright, the third a ghost, the card behind
        the row that changes with its operation. op=False: without the card and the operation; start(k) brings them."""
        moving, fixed, ghost = self.TURNS[k]
        out = {}
        for i in range(3):
            out[self.p[i].op] = 0.25 if i == ghost else 1.0
            out[self.p[i].act] = 1.0 if i == moving else 0.0
            out[self.rows[i].op] = out[self.name[i].op] = 0.35 if i == ghost else 1.0
            out[self.cards[i].op] = 1.0 if i == moving and op else 0.0
        for j, o in self.ops.items():
            out[o.op] = 1.0 if j == k and op else 0.0
        for j, h in self.hinges.items():
            if h is self.hinges[k]:
                if h.op.get_value() < 0.5:
                    h.op.set_value(1.0)
                    h.grown.set_value(0.0)
                    out[h.grown] = 1.0
                out[h.op] = 1.0
            elif h.op not in out:
                out[h.op] = 0.0
        for pair, line in self.pairs.items():
            out[line.op] = 0.0 if ghost not in pair else 0.12
        return out

    def start(self, k):
        """The card of the row that changes and its operation, together: a card never stands half empty."""
        return on(self.ops[k], self.cards[self.TURNS[k][0]])

    def rest(self, k=None):
        """After turn k: no active plane, no operation, the trail gone; the hinge goes too unless k is None."""
        out = {q.act: 0.0 for q in self.p}
        out.update({o.op: 0.0 for o in self.ops.values()})
        out.update({f.op: 0.0 for f in self.trails.values()})
        return out

    def bright(self, a=0.5):
        """All three planes and rows bright, thin lines where they cross, no hinge, no card."""
        out = self.rest()
        for i in range(3):
            out.update({self.p[i].op: 1.0, self.rows[i].op: 1.0, self.name[i].op: 1.0, self.cards[i].op: 0.0})
        out.update({line.op: a for line in self.pairs.values()})
        out.update({h.op: 0.0 for h in self.hinges.values()})
        return out


# ---------------------------------------------------------------- the scene base

class ElimBase(LA3DNarrated):
    """Timing by the narration, one dictionary of targets per play, camera paths that run across plays."""

    def setup(self):
        super().setup()
        self.clock = ValueTracker(0.0)
        self.flights = {}                                          # space: (start, end) of its camera path
        self.spaces, self.anchors = [], []

    # ---- making things
    def space(self, **kw):
        sp = super().space(**kw)
        self.spaces.append(sp)
        return sp

    def keep(self, mob):
        self.add(mob)
        return mob

    def new(self, *mobs, slide=None):
        return self.keep(Shown(*mobs, slide=slide))

    # ---- playing
    def go(self, *what, t=0.6, rate=None):
        """One play from dictionaries {tracker: value} (a later one wins) and animations."""
        targets, anims = {}, []
        for w in what:
            targets.update(w) if isinstance(w, dict) else anims.append(w)
        kw = {} if rate is None else {"rate_func": rate}
        anims = [k.animate(**kw).set_value(v) for k, v in targets.items() if abs(k.get_value() - v) > 1e-9] + anims
        if anims:
            self.play(*anims, run_time=t)
        else:
            self.wait(t)

    def play(self, *args, **kw):
        if any(isinstance(a, Wait) for a in args):
            return super().play(*args, **kw)
        now, t = self.renderer.time, kw.get("run_time")
        if t is None:
            raise ValueError("every play of this scene needs its run_time")
        if any(a < now + t and now < b for a, b in self.flights.values()):
            args = (*args, self.clock.animate(rate_func=linear).set_value(now + whole_frames(t)))
        super().play(*args, **kw)
        self.clock.set_value(self.renderer.time)

    def wait(self, duration=1.0, **kw):
        now = self.renderer.time
        end = max([b for a, b in self.flights.values() if now < b], default=now)
        fly = min(duration, end - now)
        if fly > 0.05:                                             # the camera is under way: these frames differ
            self.play(self.clock.animate(rate_func=linear).set_value(now + fly), run_time=fly)
            duration -= fly
        if duration > 0.05:
            super().wait(duration, **kw)
            self.clock.set_value(self.renderer.time)

    def fly(self, sp, *stops):
        """Send the camera of sp through stops (seconds from now, {phi: ..., theta: ..., ...}), starting and ending at rest.
        It goes on through the following plays and waits."""
        now = self.renderer.time
        self.clock.set_value(now)
        names = sorted({n for _, d in stops for n in d})
        fixed = {n: sp.view.get(n) for n in View.NAMES}
        end = now + stops[-1][0]
        keys = {n: [(now - 1, fixed[n]), (now, fixed[n])] + [(now + t, d[n]) for t, d in stops if n in d] for n in names}
        for v in keys.values():
            v.append((end + 1, v[-1][1]))
        sp.view = PathView(self.clock, keys, **fixed)
        self.flights = {s: f for s, f in self.flights.items() if f[1] > now}
        self.flights[sp] = (now, end)

    def beat(self, key):
        seconds = super().beat(key)
        self.cue = Cues(self._beats[key]["text"], Path(self.NARRATION_DIR) / self._beats[key]["file"])
        return seconds

    def until_phrase(self, phrase, lead=0.3):
        """As in scenes/narration.py, but the word's time comes from the pauses of the clip (elimination_cues.py), not from
        its share of the text. Every anchor is noted in self.anchors for linear_algebra/elimination/cue_check.py."""
        i = self._beats[self._key]["text"].find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in beat {self._key!r}")
        due, now = self._t0 + self.cue.at(i) - lead, self.renderer.time
        self.anchors.append((self._key, phrase, self._t0, due, now))
        if now - due > 0.35:
            logger.warning(f"LATE by {now - due:.1f} s in {self._key} at '{phrase}'")
        if due - now > 1 / config.frame_rate:
            self.wait(due - now)

    def finish_beat(self):
        over = self.renderer.time - self._beat_end
        if over > 0.3:
            logger.warning(f"LATE: {self._key} runs {over:.1f} s over its clip")
        super().finish_beat()

    def leave(self):
        """Call this before building the picture of a new chapter: what is on the screen now goes in arrive()."""
        self.past = (self.spaces, [m for m in self.mobjects if hasattr(m, "op")])
        self.spaces = []

    def dissolve(self, old, new, t=1.0):
        """One picture into the next: the targets `old` run first, the targets `new` start before the old ones are gone."""
        first, second = squish_rate_func(smooth, 0, 0.75), squish_rate_func(smooth, 0.2, 1)
        self.play(*[k.animate(rate_func=first).set_value(v) for k, v in old.items() if abs(k.get_value() - v) > 1e-6],
                  *[k.animate(rate_func=second).set_value(v) for k, v in new.items()], run_time=t)

    def arrive(self, *targets, t=1.0):
        """The new picture (targets) comes in while everything that was there at leave() goes."""
        spaces, mobs = self.past
        new = {}
        for w in targets:
            new.update(w)
        self.dissolve({k: 0.0 for k in [i.op for sp in spaces for i in sp.items] + [m.op for m in mobs]}, new, t)
        self.remove(*[sp.mob for sp in spaces], *mobs)
        self.flights = {sp: f for sp, f in self.flights.items() if sp in self.spaces}

    # ---- small gestures
    def ripple(self, sp, p, k=5.5):
        """A ring that spreads from a point of the picture; returns the animation."""
        r = Circle(radius=0.14, color=INK, stroke_width=4).move_to(sp.at(p))
        return r.animate(rate_func=lambda t: np.sin(np.pi / 2 * t)).scale(k).set_stroke(width=0.5, opacity=0)

    def think(self, prompt, seconds):
        """The thinking time after the clip: a ring fills beside the pause sign."""
        self.finish_beat()
        ring = Arc(radius=0.24, start_angle=90 * DEGREES, angle=-360 * DEGREES, color=INK, stroke_width=6)
        ring.next_to(prompt, RIGHT, buff=0.3)
        self.play(Create(ring, rate_func=linear), run_time=seconds)
        self.play(FadeOut(ring), run_time=0.3)


def on(*things, a=1.0):
    return {x.op: a for x in things}


def off(*things):
    return on(*things, a=0.0)


def pulse(tracker, v=1.0):
    return tracker.animate(rate_func=there_and_back).set_value(v)


def pause_sign(words):
    bars = VGroup(*[Line(0.2 * DOWN, 0.2 * UP, color=INK, stroke_width=9) for _ in range(2)]).arrange(RIGHT, buff=0.13)
    return VGroup(bars, label(words, 28, INK)).arrange(RIGHT, buff=0.28)


class TwoRows:
    """The rows R1, R2 of a flat picture in the places of the 3D beats, with their names and cards."""

    def __init__(self, scene, get1, get2):
        self.rows = [scene.keep(Row(g, (X0 + 0.5, y, 0), c)) for g, y, c in zip((get1, get2), YS, COLORS)]
        self.name = [scene.new(row_name(i, y, c)) for i, (y, c) in enumerate(zip(YS[:2], COLORS))]
        self.cards = [scene.new(row_card(y, c)) for y, c in zip(YS[:2], COLORS)]
        self.flash = [scene.new(box(X0 - 0.06, 5.2, y - 0.24, y + 0.5)) for y in YS[:2]]

    def ops(self, i, a=1.0):
        return {self.rows[i].op: a, self.name[i].op: a}


class System:
    """One of the two systems of Examples 5.12 and 5.13 in a small box, with its three rows above. a, b: the turns
    R2 - 2 R1 and R3 - 3 R1; then R3 - c R2 with the tracker c."""

    def __init__(self, scene, middle, last, view, rows_y=(3.25, 2.6, 1.95), unit=0.69, y=-0.42, size=32):
        self.q1, self.q2 = np.array([1.0, -1, 2, 1]), np.array([2.0, 1, 1, 2])
        self.q3, self.x, self.y = np.array([3.0, 0, 3, last]), middle, y
        self.f2, self.f3 = self.q2 - 2 * self.q1, self.q3 - 3 * self.q1
        self.a, self.b, self.c = Turn(), Turn(), ValueTracker(0.0)
        self.c_a, self.c_b = even(self.q2[:3], -self.q1[:3], 2.0), even(self.q3[:3], -self.q1[:3], 3.0)
        self.middle = np.array([0.5, 0.5, 0.5])
        self.sp = sp = scene.space(origin=self.middle, unit=unit, box=2.0, persp=0.03, sx=middle, sy=y, **view)
        self.box = sp.frame()

        def row3():
            if self.b.u.get_value() < 1:
                return self.q3 - self.c_b(self.b.s()) * self.q1
            return self.f3 - self.c.get_value() * self.f2

        def row2():
            return self.q2 - self.c_a(self.a.s()) * self.q1

        self.p = [sp.plane(self.q1, BLUE, along=(-1, 1, 1)), sp.plane(row2, ORANGE, along=(-1, 1, 1)),
                  sp.plane(row3, RED, along=(-1, 1, 1))]
        self.t2 = sp.trail(lambda s: self.q2 - self.c_a(s) * self.q1, self.a, ORANGE)
        self.t3 = sp.trail(lambda s: self.q3 - self.c_b(s) * self.q1, self.b, RED)
        self.h12 = sp.hinge(self.p[0], self.p[1], width=5, start=self.middle)
        n1, n3 = self.q1[:3], self.q3[:3]
        d = np.cross(n1, n3)
        on_13 = np.linalg.solve(np.array([n1, n3, d]), np.array([self.q1[3], self.q3[3], d @ self.middle]))
        self.h13 = sp.hinge(self.p[0], self.p[2], width=5, start=on_13)
        self.rows, self.name = [], []
        for i, (yy, c) in enumerate(zip(rows_y, COLORS)):
            self.rows.append(scene.keep(Row(self.p[i].row, (middle - 2.35, yy, 0), c, size=size, step=1.36)))
            self.name.append(scene.new(MathTex(f"R_{i + 1}", font_size=size, color=c).move_to((middle - 2.62, yy + 0.1, 0))))
        self.rows_y = rows_y

    def ops(self, i, a=1.0):
        return {self.rows[i].op: a, self.name[i].op: a}

    def fine(self):
        """From here row 3 counts with two decimals and keeps small coefficients at full strength: for the slide
        3(1 - c)(y - z) = d, where 0,03 still means a plane."""
        self.rows[2].digits, self.rows[2].fade_below = 2, 0

    def dim(self, a):
        """The whole system at the strength a (planes, rows, frame)."""
        out = {self.box.op: a}
        for i in range(3):
            out.update(self.ops(i, a))
            out[self.p[i].op] = a
        return out
