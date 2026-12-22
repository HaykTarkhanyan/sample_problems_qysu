"""Test shot for the elimination video: the four turns of Example 5.11, silent (linear_algebra/elimination/BRIEF.md).

Three planes with the common point (3, -1, 2). Each row operation turns one plane about the line it shares with another
one: R3 + R1, R2 - 2 R3, R2 - R1 (then divided by -2), R1 - R2, until the equations read x = 3, y = -1, z = 2.

Quick look (from animations/, 480p15; about 30 s of video, 3-4 min on the laptop):
    python tools/non_essential/with_lock.py <venv python> tools/render_check.py scenes/elimination_hero.py EliminationHero
Final: 1080p60 on Google Cloud (animations/cloud/README.md, quality=h).

How the picture stays readable:
- one clock drives the camera along one smooth path (`PathView`), so it never stops and starts between two moves; every
  turn logs how far its two planes stay from edge-on;
- a turn is even in the angle, not in the multiple c; c is computed from the angle and shown under the equation;
- the turning plane has a bright edge, a square grid laid along the hinge and a short trail that closes when it stops;
  the two planes of the hinge are bright, the third one is a ghost, in the picture and in the equations alike.
"""
import sys
from pathlib import Path

import numpy as np
from scipy.interpolate import PchipInterpolator

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, DR, LEFT, RIGHT, UP, Circle, Dot, FadeIn, FadeOut, MathTex, RoundedRectangle, ValueTracker, VGroup, VMobject,
    linear, logger,
)
from manim.utils.rate_functions import ease_in_out_sine, ease_out_cubic, ease_out_sine, smooth, squish_rate_func  # noqa: E402

import _la3d  # noqa: E402
from _la3d import (  # noqa: E402
    BLUE, INK, MUTED, ORANGE, RED, Glyphs, HouseScene, LiveRow, Pool, SpaceMixin, View, _Poly, _Seg, _Sprite, clip_line,
    clip_plane, fit, label, meet, number_text, tex,
)

P = np.array([3.0, -1.0, 2.0])
R1 = np.array([0.0, 1, 1, 1])
R2 = np.array([2.0, -1, 1, 9])
R3 = np.array([1.0, -1, -1, 2])
STEEP = np.arctan(np.sqrt(2.0))                 # the angle of turns 1 and 2; turns 3 and 4 are 45 degrees


# ---------------------------------------------------------------- the four turns: s in [0, 1] is even in the angle

def c1(s):
    return 1 - np.tan(STEEP * (1 - s)) / np.sqrt(2)          # R3 + c R1


def c2(s):
    return 2 - np.sqrt(2) * np.tan(STEEP * (1 - s))          # R2 - c R3, with R3: x = 3


def c3(s):
    return np.tan(np.pi / 4 * s)                             # R2 - c R1, with R2: -y + z = 3


def c4(s):
    return 1 - np.tan(np.pi / 4 * (1 - s))                   # R1 - c R2, with R2: y = -1


X3, YZ, Y1 = np.array([1.0, 0, 0, 3]), np.array([0.0, -1, 1, 3]), np.array([0.0, 1, 0, -1])


def row3(s1):
    return R3 + c1(s1) * R1


def row2(s2, s3):
    return R2 - c2(s2) * X3 if s3 <= 0 else YZ - c3(s3) * R1


def row1(s4):
    return R1 - c4(s4) * Y1


# ---------------------------------------------------------------- finer drawing than _la3d (for this file only)

_cut_along_planes = _la3d.paint_order


def paint_order(polys, segs, sprites, eye, depth):
    """_la3d.paint_order without its last step: there every line of a cell is cut into 24 overlapping pieces, and on
    see-through lines the overlaps show as a row of beads. Here a line of a cell stays whole."""
    if polys:
        return _cut_along_planes(polys, segs, sprites, eye, depth)      # calls this function again for each cell
    items = [*segs, *sprites]
    if not items:
        return []
    z = depth(np.array([(i.p + i.q) / 2 if isinstance(i, _Seg) else i.p for i in items]))
    z[len(segs):] += 1e-3                                              # a dot on a line is drawn over it
    return [items[i] for i in np.argsort(z, kind="stable")]


_la3d.paint_order = paint_order
GLOW = [(1 - i / 10, 0.035) for i in range(10)]                         # (share of the full width, opacity): no steps


class FineSpace(_la3d.Space):
    """Space with a soft glow round lines and dots instead of two or three visible steps."""

    def _stroke(self, s):
        if s.glow <= 0:
            return super()._stroke(s)
        ends = self.view.screen(np.array([s.p, s.q]))
        if np.linalg.norm(ends[1] - ends[0]) < 1e-6:
            return []
        layers = [(s.width * (1 + 6 * k), s.opacity * s.glow * o) for k, o in GLOW] + [(s.width, s.opacity)]
        return [VMobject(stroke_color=s.color, stroke_width=w, stroke_opacity=o).set_points_as_corners(ends)
                for w, o in layers]

    def glowing_dot(self, p, color=INK, radius=0.10):
        q = self.w(p)

        def draw_at(a):
            def draw(view):
                c = view.screen(q)[0]
                return [Dot(c, radius=radius * (1 + 2.4 * k), color=color, fill_opacity=1.6 * o * a) for k, o in GLOW] + [
                    Dot(c, radius=radius, color=color, fill_opacity=a)]
            return draw
        return self._add(lambda a, _: [_Sprite(q, draw_at(a), True)])


# ---------------------------------------------------------------- helpers

class PathView(View):
    """A camera whose phi, theta, ... follow keys (time, value) of one clock, smoothly and without overshoot."""

    def __init__(self, clock, keys, **fixed):
        super().__init__(**fixed)
        self.clock = clock
        self.path = {k: PchipInterpolator(*np.array(v, float).T) for k, v in keys.items()}
        self.last = {k: (v[0][0], v[-1][0]) for k, v in keys.items()}

    def at_time(self, name, t):
        return float(self.path[name](np.clip(t, *self.last[name])))

    def get(self, name):
        return self.at_time(name, self.clock.get_value()) if name in self.path else super().get(name)


class Turn:
    """One turn: a tracker u that runs evenly in time from 0 to 1 + LAG; s(u) is the eased share of the angle."""
    LAG = 0.22

    def __init__(self):
        self.u = ValueTracker(0.0)

    def s(self, lag=0.0):
        return float(ease_in_out_sine(np.clip(self.u.get_value() - lag, 0.0, 1.0)))


class FadingRow(LiveRow):
    """A LiveRow whose terms fade on the last bit of their way to 0 instead of ending on '0,0z'; the plus of a term
    goes together with the last term before it."""

    def redo(self, _):
        r, g, a = self.get_row(), self.g, self.op.get_value()
        out, before, (x0, y0) = [], 0.0, self.at[:2]
        for i, v in enumerate(r[:-1]):
            if abs(v) < 1e-6:
                continue
            var, o = "xyzt"[i], min(1.0, abs(v) / 0.3)
            s = "" if abs(abs(v) - 1) < 1e-6 else number_text(v, self.digits)
            right = x0 + (i + 1) * self.step
            left = right - g.width(var) - g.width(s)
            out += g.text(s + var, left, y0, self.col, a * o)[0]
            sign = o if v < 0 else min(o, before)
            if sign > 0:
                out += g.text("-" if v < 0 else "+", left - g.width("+") * 1.12, y0, self.col, a * sign)[0]
            before = max(before, o)
        x = x0 + (len(r) - 1) * self.step
        more, x = g.text("=", x + 0.12, y0, self.col, a)
        d = r[-1]
        more2, _ = g.text(("-" if d < -1e-6 else "") + number_text(d, self.digits), x + 0.12, y0, self.col, a)
        self.draw([*out, *more, *more2])


class Operation(VGroup):
    """'R3 + 0,43 R1' with a live multiple between the two names; show() / hide() fade all of it."""

    def __init__(self, target, sign, get, source, at, colors, size=36):
        super().__init__()
        self.op = ValueTracker(0.0)
        self.parts = VGroup(MathTex(target, font_size=size, color=colors[0]), MathTex(sign, font_size=size, color=INK),
                            MathTex(source, font_size=size, color=colors[1]))
        g = Glyphs.of(size)
        a, b, c = self.parts
        a.move_to(at, aligned_edge=LEFT)
        base = a[0][0].get_bottom()[1]                              # the baseline: the foot of the letter R
        b.next_to(a, RIGHT, buff=0.14).set_y(a[0][0].get_center()[1])
        c.next_to(b, RIGHT, buff=0.14 + g.width("0,00") + 0.08)
        c.shift(UP * (base - c[0][0].get_bottom()[1]))
        middle = c.get_left()[0] - 0.08 - g.width("0,00") / 2
        self.number = Pool(8)
        self.add(self.parts, self.number)

        def redo(_):
            o = self.op.get_value()
            self.parts.set_opacity(o)
            s = number_text(get(), 2)
            self.number.draw(g.text(s, middle - g.width(s) / 2, base, INK, o)[0])
        redo(self)
        self.add_updater(redo)

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


def rigid_grid(q, centre, u, v, step):
    """Lines parallel to u and to v through the convex polygon q, `step` apart, counted from `centre`, so they turn
    with the plane like marks on glass (the lines of _la3d._grid move when the polygon changes its shape)."""
    pts = np.column_stack([(q - centre) @ u, (q - centre) @ v])
    out = []
    for axis in (0, 1):
        lo, hi = pts[:, axis].min(), pts[:, axis].max()
        for k in range(int(np.ceil(lo / step)), int(np.floor(hi / step)) + 1):
            s, hits = k * step, []
            for i in range(len(pts)):
                a, b = pts[i], pts[(i + 1) % len(pts)]
                if (a[axis] - s) * (b[axis] - s) < 0:
                    hits.append(a + (b - a) * (s - a[axis]) / (b[axis] - a[axis]))
            if len(hits) == 2:
                out.append(tuple(centre + h[0] * u + h[1] * v for h in hits))
    return out


def outline(sp, r, color, width, opacity, glow=0.0, shrink=1.0):
    q = sp.w(clip_plane(r[:3], r[3], sp.lo, sp.hi))
    q = sp.w(P) + shrink * (q - sp.w(P))
    return q, [_Seg(q[i], q[(i + 1) % len(q)], color, width, opacity, glow) for i in range(len(q))]


def turning_plane(sp, row, color, hinge_dir):
    """A plane that shows when it is the one that turns: item.act (0..1) brings the grid along the hinge, a thicker
    glowing edge and a slightly fuller colour. item.grow() opens it out of the common point."""
    act = ValueTracker(0.0)

    def build(a, grown):
        r, k = row(), act.get_value()
        if grown < 0.01:
            return []
        n = r[:3] / np.linalg.norm(r[:3])
        q, marks = outline(sp, r, color, 2.0 + 1.6 * k, a, 0.7 * k, grown)
        if k > 0.01:
            u = hinge_dir() / np.linalg.norm(hinge_dir())
            marks += [_Seg(*e, color, 1.3, 0.34 * a * k) for e in rigid_grid(q, sp.w(P), u, np.cross(n, u), sp.unit)]
        return [_Poly(q, n, float(q[0] @ n), color, (0.27 + 0.10 * k) * a, marks)]
    item = sp._add(build)
    item.act, item.row, item.color = act, row, color
    return item


def trail(sp, row_at, turn, color):
    """Where the turning plane has just been: its outline a few moments ago (they close up when it stops), and a thin
    outline of the place it started from."""
    def build(a, _):
        u = turn.u.get_value()
        if u <= 0:
            return []
        out = outline(sp, row_at(0.0), color, 1.4, 0.45 * a * min(1.0, 6 * u))[1]
        for k, o in enumerate((0.50, 0.34, 0.22, 0.12), 1):
            lag = k * Turn.LAG / 4
            if turn.s() - turn.s(lag) > 1e-3:
                out += outline(sp, row_at(turn.s(lag)), color, 1.8, o * a)[1]
        return out
    return sp._add(build)


def lit_line(sp, plane_a, plane_b, width=6):
    """The hinge of two planes, growing out of the common point to both sides (two halves, always on top)."""
    halves = []
    for side in (0, 1):
        def ends(side=side):
            e = clip_line(*meet(plane_a.row(), plane_b.row()), sp.lo, sp.hi)
            return P, e[side]
        halves.append(sp._segment(ends, INK, width, 1.0, 0.0, True))
    return halves


# ---------------------------------------------------------------- the scene

CAPTIONS = ("Երեք հարթություն, մեկ ընդհանուր կետ",
            "Հարթությունը պտտվում է լուսավոր ուղղի շուրջը",
            "Նույն կետը, ավելի պարզ հավասարումներ")
CAMERA = {"phi": [(0, 62), (5.5, 69), (10, 77), (14, 79), (18.5, 78), (22, 53), (25.2, 53), (28.7, 63), (30, 63)],
          "theta": [(0, 118), (5.5, 131), (10, 128), (14.5, 124), (20, 124), (24.6, 126), (28.7, 119), (30, 119)]}
LEFT_X, UP_Y = -3.42, 0.36                          # the middle of the picture on the screen


class EliminationHero(SpaceMixin, HouseScene):
    TOP, GAP = 1.95, 1.6                            # the first equation's baseline and the distance between rows

    def go(self, *anims, t):
        """One play that also moves the clock of the camera on by t seconds."""
        now = self.clock.get_value()
        self.play(self.clock.animate(rate_func=linear).set_value(now + t), *anims, run_time=t)

    def play_turn(self, name, turn, plane, fixed, behind, t):
        """Turn `plane` about its line with the plane `fixed`; logs the smallest angle between a plane and the view."""
        t0, view = self.clock.get_value(), self.view
        behind.now()
        worst = 90.0
        for q in np.linspace(0, 1, 13):
            turn.u.set_value(q)
            p, h = np.radians(view.at_time("phi", t0 + q * t)), np.radians(view.at_time("theta", t0 + q * t))
            v = np.array([np.sin(p) * np.cos(h), np.sin(p) * np.sin(h), np.cos(p)])
            for r in (plane.row()[:3], fixed.row()[:3]):
                worst = min(worst, np.degrees(np.arcsin(abs(r @ v) / np.linalg.norm(r))))
        turn.u.set_value(0.0)
        logger.info(f"{name}: {t0:.1f}-{t0 + t:.1f} s, planes at least {worst:.0f} degrees from edge-on")
        self.go(turn.u.animate(rate_func=linear).set_value(1 + Turn.LAG), t=t * (1 + Turn.LAG))

    def construct(self):
        self.clock = ValueTracker(0.0)
        t1, t2, t3, t4 = (Turn() for _ in range(4))
        sp = FineSpace(self, origin=P, unit=1.02, box=2.0, pool=2600)
        self.add(sp.mob)
        sp.view = self.view = PathView(self.clock, CAMERA, persp=0.04, sx=LEFT_X, sy=UP_Y)

        box = sp.frame()
        small = self.space(unit=0.58, box=1.0, pool=240)             # the directions of the axes, below on the left
        small.view = PathView(self.clock, CAMERA, persp=0.0, sx=-6.05, sy=-3.02)
        axes, names = small.axes(1.15, at=(0, 0, 0), size=32, color=MUTED)
        p1 = turning_plane(sp, lambda: row1(t4.s()), BLUE, lambda: np.array([1.0, 0, 0]))
        p2 = turning_plane(sp, lambda: row2(t2.s(), t3.s()), ORANGE,
                           lambda: np.array([0.0, 1, 1] if t3.s() <= 0 and not self.second else [1.0, 0, 0]))
        p3 = turning_plane(sp, lambda: row3(t1.s()), RED, lambda: np.array([0.0, -1, 1]))
        self.second = False                                        # plane 2 is on its second turn (another hinge)
        cross = [sp.hinge(a, b, INK, width=2.0, glow=0.0, top=False) for a, b in ((p1, p2), (p1, p3), (p2, p3))]
        f1 = trail(sp, row3, t1, RED)
        f2 = trail(sp, lambda s: row2(s, 0), t2, ORANGE)
        f3 = trail(sp, lambda s: row2(1.0, s), t3, ORANGE)
        f4 = trail(sp, row1, t4, BLUE)
        h13, h23, h12 = lit_line(sp, p1, p3), lit_line(sp, p2, p3), lit_line(sp, p1, p2)
        dot = sp.glowing_dot(P)

        # the equations: one fixed place per row, a card behind the one that changes
        ys = [self.TOP - i * self.GAP for i in range(3)]
        x0 = 0.85
        halved = [False]                                           # row 2 after its division by -2
        cards = [RoundedRectangle(corner_radius=0.14, width=6.1, height=1.42, stroke_width=1.6, stroke_color=c)
                 .set_fill(c, opacity=0.11).set_stroke(opacity=0.8).move_to((3.7, y - 0.13, 0)).set_z_index(-1)
                 for c, y in zip((BLUE, ORANGE, RED), ys)]
        eq = [FadingRow(get, (x0 + 0.5, y, 0), size=42, color=c, step=1.12) for get, y, c in (
            (p1.row, ys[0], BLUE), (lambda: p2.row() * (-0.5 if halved[0] else 1), ys[1], ORANGE), (p3.row, ys[2], RED))]
        name = [MathTex(f"R_{i + 1}", font_size=40, color=c).move_to((x0 + 0.2, ys[i] + 0.13, 0))
                for i, c in enumerate((BLUE, ORANGE, RED))]
        for e in eq:
            e.op.set_value(0.0)
        self.add(*eq)
        at = [np.array([x0 + 0.62, y - 0.52, 0]) for y in ys]
        o1 = Operation("R_3", "+", lambda: c1(t1.s()), "R_1", at[2], (RED, BLUE))
        o2 = Operation("R_2", "-", lambda: c2(t2.s()), "R_3", at[1], (ORANGE, RED))
        o3 = Operation("R_2", "-", lambda: c3(t3.s()), "R_1", at[1], (ORANGE, BLUE))
        o4 = Operation("R_1", "-", lambda: c4(t4.s()), "R_2", at[0], (BLUE, ORANGE))
        self.add(o1, o2, o3, o4)
        half = MathTex("R_2", r":(-2)", font_size=36, color=INK).move_to(at[1], aligned_edge=LEFT)
        half[0].set_color(ORANGE)

        def dim(i, a):
            return [eq[i].op.animate.set_value(a), name[i].animate.set_opacity(a)]

        def card_to(i, old=None):
            """The card fades out at one row and in at the other (sliding, its frame cuts through the equations)."""
            out = [] if old is None else [FadeOut(cards[old], rate_func=squish_rate_func(smooth, 0, 0.5))]
            return [*out, FadeIn(cards[i], rate_func=squish_rate_func(smooth, 0.35, 1))]

        caps = [fit(label(t, 30)).to_edge(DOWN, buff=0.32) for t in CAPTIONS]

        def swap(old, new):
            """One caption out, then the next one in, within one play (a cross-fade of two texts is unreadable halfway)."""
            return [FadeOut(old, rate_func=squish_rate_func(smooth, 0, 0.4)),
                    FadeIn(new, rate_func=squish_rate_func(smooth, 0.5, 1))]

        def ripple():
            """A ring that spreads from the common point (the camera turns about it, so its place on the screen is fixed)."""
            r = Circle(radius=0.14, color=INK, stroke_width=4).move_to(sp.at(P))
            return r.animate(rate_func=ease_out_sine).scale(5.5).set_stroke(width=0.5, opacity=0)

        # one point, three planes through it
        self.go(box.show(), *[a.show() for a in axes], *[n.show() for n in names], t=0.8)
        self.go(dot.show(), ripple(), FadeIn(caps[0]), t=0.8)
        for i, p in enumerate((p1, p2, p3)):
            self.go(p.grow(rate_func=ease_out_cubic), eq[i].show(), FadeIn(name[i]), t=0.8)
        self.go(*[c.to(0.5) for c in cross], t=0.4)
        self.go(t=0.5)

        # turn 1: R3 + R1, hinge of 3 and 1
        self.go(p2.to(0.25), *dim(1, 0.35), *[h.grow() for h in h13], p3.act.animate.set_value(1), o1.show(),
                cross[0].to(0.12), cross[1].to(0), cross[2].to(0.12), *card_to(2), *swap(caps[0], caps[1]),
                t=1.2)
        self.play_turn("turn 1", t1, p3, p1, f1, 2.8)
        self.go(f1.hide(), o1.hide(), p3.act.animate.set_value(0), *[h.hide() for h in h13], cross[1].to(0.5), t=0.6)

        # turn 2: R2 - 2 R3, hinge of 2 and 3
        self.go(p1.to(0.25), *dim(0, 0.35), p2.to(1.0), *dim(1, 1.0), *[h.grow() for h in h23],
                p2.act.animate.set_value(1), o2.show(), cross[1].to(0.12), cross[2].to(0), *card_to(1, old=2), t=1.2)
        self.play_turn("turn 2", t2, p2, p3, f2, 2.8)
        self.go(f2.hide(), o2.hide(), p2.act.animate.set_value(0), *[h.hide() for h in h23], cross[2].to(0.5), t=0.6)
        self.second = True

        # turn 3: R2 - R1, hinge of 2 and 1 (it stays lit until the end of turn 4)
        self.go(p3.to(0.25), *dim(2, 0.35), p1.to(1.0), *dim(0, 1.0), *[h.grow() for h in h12],
                p2.act.animate.set_value(1), o3.show(), cross[0].to(0), cross[2].to(0.12), t=1.2)
        self.play_turn("turn 3", t3, p2, p1, f3, 2.5)

        # divided by -2: the equation changes, the plane does not
        self.go(f3.hide(), o3.hide(), t=0.4)
        self.go(eq[1].op.animate.set_value(0), FadeIn(half), t=0.35)
        halved[0] = True
        self.go(eq[1].op.animate.set_value(1), t=0.45)

        # turn 4: R1 - R2, the same hinge
        self.go(p2.act.animate.set_value(0), FadeOut(half), p1.act.animate.set_value(1), o4.show(), *card_to(0, old=1), t=1.2)
        self.play_turn("turn 4", t4, p1, p2, f4, 2.5)
        self.go(f4.hide(), o4.hide(), p1.act.animate.set_value(0), *[h.hide() for h in h12], cross[0].to(0.5),
                FadeOut(caps[1], rate_func=squish_rate_func(smooth, 0, 0.6)), FadeOut(cards[0]), t=0.7)

        # three walls and the same point
        walls = [sp.tag(tex(t, 36, c), q, direction=d, buff=0.14) for t, c, q, d in (
            ("x=3", RED, (3, 1, 0), LEFT * 0.6 + DOWN), ("y=-1", ORANGE, (1, -1, 0), DR), ("z=2", BLUE, (1, -3, 2), RIGHT))]
        self.go(p3.to(1.0), *dim(2, 1.0), *[c.to(0.5) for c in cross], *[w.show() for w in walls], FadeIn(caps[2]), t=1.0)
        self.go(ripple(), t=1.2)
        self.go(t=1.6)
        logger.info(f"end: {self.clock.get_value():.1f} s")
