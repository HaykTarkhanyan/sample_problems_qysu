"""Shared 3D base for the linear algebra videos (linear_algebra/: skew lines, elimination).

A scene here is a flat scene: `Space` has its own small camera, projects the geometry itself and draws it as ordinary
2D mobjects. So titles, cards, `ring()`, `Circumscribe`, the layout check (`HOUSE_LAYOUT`) and `split_render` work as in
the flat videos, nothing has to be "fixed in the frame", and a camera move is just an animation of value trackers.
(`_ag3d.py` uses manim's ThreeDScene instead; it stays as it is for the analytic geometry videos.)

What `Space` adds:

- **exact order of transparent planes**: every plane is cut along the planes it crosses and the pieces are drawn back
  to front (a BSP tree, rebuilt every frame); lines and points behind a plane are seen through it;
- **planes clipped by one box** (`box=`), so a turning plane keeps clean edges and a plane that runs away leaves the box;
- **perspective as a number**: `persp=0` is orthographic (parallel lines stay parallel, lengths across the view are
  true), `persp=0.05` is manim's default look; it can be animated;
- everything takes book coordinates; `origin` and `unit` map them to the screen.

Use:
    class Hero(SpaceMixin, HouseScene) ...            # or LA3DNarrated for a narrated video
        sp = self.space(origin=(3, -1, 2), unit=0.9, box=2.4, phi=65, theta=-50)
        p1 = sp.plane(lambda: row1, BLUE); h = sp.hinge(p1, p2, ORANGE)
        self.play(p1.show(), p2.show()); self.play(h.show()); self.play(c.animate.set_value(1), *sp.cam(theta=-20))
Items are shown and hidden with item.show() / item.hide() / item.to(0.3) (never FadeIn: they are redrawn every frame).

Self-check of the geometry (from animations/, about 3 s, no render):  uv run python scenes/_la3d.py
Demo render (480p15):  uv run python tools/render_check.py scenes/_la3d.py LA3DDemo
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DEGREES, LEFT, RIGHT, UP, UR, WHITE, Dot, FadeIn, ManimColor, MathTex, Polygon, Text, ValueTracker, VGroup,
    VMobject, interpolate_color, linear, logger,
)

from _discrete import (  # noqa: E402,F401  (re-exported for the scene files)
    BG, BLUE, INK, MUTED, ORANGE, RED, DiscreteNarrated, HouseScene, fit, label, tex, title,
)

EPS = 1e-9
LIGHT = np.array([-0.35, -0.55, 0.76])


def _call(p):
    """p as a callable returning a float array (constants are wrapped)."""
    if callable(p):
        return lambda: np.asarray(p(), dtype=float)
    q = np.asarray(p, dtype=float)
    return lambda: q


# ---------------------------------------------------------------- pure geometry (checked at the bottom of the file)

def clip_plane(n, d, lo, hi):
    """The polygon {n.x = d} cut out by the box lo <= x <= hi, vertices in order; None if they do not meet."""
    n = np.asarray(n, dtype=float)
    size = np.linalg.norm(n)
    if size < EPS:
        return None
    n, d = n / size, d / size
    corners = np.array([[(lo, hi)[i][0], (lo, hi)[j][1], (lo, hi)[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)])
    s = corners @ n - d
    pts = [corners[i] for i in range(8) if abs(s[i]) < 1e-7]
    for a in range(8):
        for bit in (1, 2, 4):
            b = a | bit
            if b != a and abs(s[a]) >= 1e-7 and abs(s[b]) >= 1e-7 and s[a] * s[b] < 0:
                pts.append(corners[a] + (corners[b] - corners[a]) * s[a] / (s[a] - s[b]))
    if len(pts) < 3:
        return None
    pts = np.array(pts)
    c = pts.mean(axis=0)
    u = pts[np.argmax(np.linalg.norm(pts - c, axis=1))] - c
    u /= np.linalg.norm(u)
    v = np.cross(n, u)
    return pts[np.argsort(np.arctan2((pts - c) @ v, (pts - c) @ u))]


def clip_line(p, d, lo, hi):
    """End points of the line p + t d inside the box, or None."""
    t0, t1 = -np.inf, np.inf
    for i in range(3):
        if abs(d[i]) < EPS:
            if p[i] < lo[i] - 1e-7 or p[i] > hi[i] + 1e-7:
                return None
            continue
        a, b = sorted(((lo[i] - p[i]) / d[i], (hi[i] - p[i]) / d[i]))
        t0, t1 = max(t0, a), min(t1, b)
    return None if t1 - t0 < 1e-7 else (p + t0 * d, p + t1 * d)


def meet(row1, row2):
    """Point and direction of the line where the planes a x + b y + c z = d meet; None for parallel planes."""
    n1, n2 = np.asarray(row1[:3], float), np.asarray(row2[:3], float)
    d = np.cross(n1, n2)
    if np.linalg.norm(d) < 1e-7 * max(1.0, np.linalg.norm(n1) * np.linalg.norm(n2)):
        return None
    p = np.linalg.solve(np.array([n1, n2, d]), np.array([row1[3], row2[3], 0.0]))
    return p, d / np.linalg.norm(d)


class _Seg:
    def __init__(self, p, q, color, width, opacity=1.0, glow=0.0, halo=0.0, top=False):
        self.p, self.q, self.color, self.width = np.asarray(p, float), np.asarray(q, float), color, width
        self.opacity, self.glow, self.halo, self.top = opacity, glow, halo, top

    def part(self, p, q):
        return _Seg(p, q, self.color, self.width, self.opacity, self.glow, self.halo, self.top)


class _Sprite:
    """Something drawn flat at one point of space (a dot, an arrow tip): draw(view) returns mobjects."""

    def __init__(self, p, draw, top=False):
        self.p, self.draw, self.top = np.asarray(p, float), draw, top


class _Poly:
    def __init__(self, pts, n, d, color, opacity, marks=()):
        self.pts, self.n, self.d, self.color, self.opacity, self.marks = pts, n, d, color, opacity, list(marks)


def _split_poly(poly, n, d):
    """(part with n.x < d, part with n.x > d); the marks (edges, grid lines) are cut with it."""
    s = poly.pts @ n - d
    halves = []
    for sign in (-1, 1):
        out = []
        k = len(s)
        for i in range(k):
            a, b = s[i] * sign, s[(i + 1) % k] * sign
            if a >= -1e-9:
                out.append(poly.pts[i])
            if (a > 1e-9 and b < -1e-9) or (a < -1e-9 and b > 1e-9):
                out.append(poly.pts[i] + (poly.pts[(i + 1) % k] - poly.pts[i]) * a / (a - b))
        halves.append(np.array(out) if len(out) >= 3 else None)
    marks = [[], []]
    for m in poly.marks:
        lo, hi, on = _split_seg(m, n, d)
        marks[0] += lo + on
        marks[1] += hi
    return [None if h is None else _Poly(h, poly.n, poly.d, poly.color, poly.opacity, marks[i])
            for i, h in enumerate(halves)]


def _split_seg(seg, n, d):
    """(parts below, parts above, parts in the plane n.x = d)."""
    a, b = seg.p @ n - d, seg.q @ n - d
    if abs(a) < 1e-7 and abs(b) < 1e-7:
        return [], [], [seg]
    if a <= 1e-7 and b <= 1e-7:
        return [seg], [], []
    if a >= -1e-7 and b >= -1e-7:
        return [], [seg], []
    m = seg.p + (seg.q - seg.p) * a / (a - b)
    first, second = seg.part(seg.p, m), seg.part(m, seg.q)
    return ([first], [second], []) if a < 0 else ([second], [first], [])


def paint_order(polys, segs, sprites, eye, depth):
    """Everything back to front. polys split each other, segs and sprites; `eye` is the camera position and
    depth(points) grows towards the camera (it orders lines and points inside one cell)."""
    if not polys:
        pieces = []
        for s in segs:                                   # long lines in short pieces, sorted by depth: two lines that
            k = 24                                       # only seem to cross are drawn in the right order there
            ts = np.linspace(0, 1, k + 1)
            for i in range(k):
                a, b = ts[i], min(1.0, ts[i + 1] + 0.12 / k)            # a small overlap hides the joints
                pieces.append(s.part(s.p + a * (s.q - s.p), s.p + b * (s.q - s.p)))
        mids = [(p.p + p.q) / 2 for p in pieces] + [s.p for s in sprites]
        if not mids:
            return []
        z = depth(np.array(mids))
        z[len(pieces):] += 1e-3                          # a dot on a line is drawn over it
        items = pieces + list(sprites)
        return [items[i] for i in np.argsort(z, kind="stable")]
    root, rest = polys[0], polys[1:]
    n, d = root.n, root.d
    below, above, on = ([], [], []), ([], [], []), []
    for p in rest:
        s = p.pts @ n - d
        if np.all(np.abs(s) < 1e-7):
            on.append(p)
            continue
        lo, hi = _split_poly(p, n, d)
        if lo is not None and (lo.pts @ n - d).min() < -1e-7:
            below[0].append(lo)
        if hi is not None and (hi.pts @ n - d).max() > 1e-7:
            above[0].append(hi)
    for s in segs:
        lo, hi, flat = _split_seg(s, n, d)
        below[1].extend(lo)
        above[1].extend(hi)
        on.extend(flat)
    for s in sprites:
        v = s.p @ n - d
        (on if abs(v) < 1e-6 else below[2] if v < 0 else above[2]).append(s)
    far, near = (below, above) if eye @ n - d >= 0 else (above, below)
    return paint_order(*far, eye, depth) + [root] + on + paint_order(*near, eye, depth)


# ---------------------------------------------------------------- camera

class View:
    """phi, theta as in manim (phi = 0 looks straight down, theta = -90 puts x to the right; phi = 90, theta = -90
    looks along +y with x to the right and z up). persp = 1 / focal distance; 0 is orthographic. sx, sy move the
    picture on the screen."""

    NAMES = ("phi", "theta", "zoom", "persp", "sx", "sy")

    def __init__(self, phi=65, theta=-50, zoom=1.0, persp=0.04, sx=0.0, sy=0.0):
        self.t = {k: ValueTracker(v) for k, v in zip(self.NAMES, (phi, theta, zoom, persp, sx, sy))}

    def get(self, name):
        return self.t[name].get_value()

    def rot(self):
        a, b = -self.get("phi") * DEGREES, -self.get("theta") * DEGREES - np.pi / 2
        rx = np.array([[1, 0, 0], [0, np.cos(a), -np.sin(a)], [0, np.sin(a), np.cos(a)]])
        rz = np.array([[np.cos(b), -np.sin(b), 0], [np.sin(b), np.cos(b), 0], [0, 0, 1]])
        return rx @ rz

    def depth(self, pts):
        return np.atleast_2d(pts) @ self.rot()[2]

    def screen(self, pts):
        p = np.atleast_2d(np.asarray(pts, dtype=float)) @ self.rot().T
        k = self.get("zoom") / np.maximum(1 - self.get("persp") * p[:, 2], 0.05)
        return np.column_stack([p[:, 0] * k + self.get("sx"), p[:, 1] * k + self.get("sy"), np.zeros(len(p))])

    def eye(self):
        return self.rot()[2] / max(self.get("persp"), 1e-5)


# ---------------------------------------------------------------- items

class Pool(VGroup):
    """A group whose picture changes every frame. manim flattens the family of every moving mobject when an animation
    starts and draws that list until it ends, so submobjects swapped during the animation leave their old picture on the
    screen (seen in the first demo render). Pool therefore keeps the same empty shapes for good and copies the new
    points and styles into them."""

    STYLE = ("fill_rgbas", "stroke_rgbas", "background_stroke_rgbas", "stroke_width", "background_stroke_width")

    def __init__(self, n):
        super().__init__(*[VMobject() for _ in range(n)])
        self.used = 0

    def reserve(self, n):
        """More empty shapes; only between animations (SpaceMixin.play calls it)."""
        self.add(*[VMobject() for _ in range(n - len(self.submobjects))])

    def draw(self, mobs):
        leaves = [m for mob in mobs for m in mob.family_members_with_points()]
        if len(leaves) > len(self.submobjects):
            logger.warning(f"Pool of {len(self.submobjects)} shapes is too small for {len(leaves)}: parts of this frame "
                           "may be drawn in the wrong order (raise pool= of the space)")
            self.reserve(len(leaves))
        for dst, src in zip(self.submobjects, leaves):
            dst.points = np.array(src.points)
            for name in self.STYLE:
                value = getattr(src, name)
                setattr(dst, name, np.array(value) if isinstance(value, np.ndarray) else value)
        for dst in self.submobjects[len(leaves):self.used]:
            dst.points = np.zeros((0, 3))
        self.used = len(leaves)


class Item:
    """One object of the space. `op` is its opacity and `grown` how much of it is drawn (lines), both trackers."""

    def __init__(self, space, build):
        self.space, self.build = space, build
        self.op, self.grown = ValueTracker(0.0), ValueTracker(1.0)

    def to(self, opacity, **kw):
        return self.op.animate(**kw).set_value(opacity)

    def show(self, **kw):
        return self.to(1.0, **kw)

    def hide(self, **kw):
        return self.to(0.0, **kw)

    def grow(self, **kw):
        """Draw a line or segment from its first end (use instead of show())."""
        self.op.set_value(1.0)
        self.grown.set_value(0.0)
        return self.grown.animate(**kw).set_value(1.0)

    def now(self, opacity=1.0):
        """Set the opacity at once, without an animation."""
        self.op.set_value(opacity)
        return self


class Space:
    def __init__(self, scene, origin=(0, 0, 0), unit=1.0, box=2.5, pool=400, **view):
        self.scene, self.unit = scene, float(unit)
        self.origin = np.asarray(origin, dtype=float)
        half = np.broadcast_to(np.asarray(box, dtype=float), (3,)) if np.ndim(box) < 2 else None
        self.lo, self.hi = ((self.origin - half, self.origin + half) if half is not None
                            else (np.asarray(box[0], float), np.asarray(box[1], float)))
        self.view = View(**view)
        self.items = []
        self.mob = Pool(pool)
        self.mob.add_updater(self._redraw)

    # ---- coordinates
    def w(self, p):
        """Book coordinates -> the camera's coordinates."""
        return (np.asarray(p, dtype=float) - self.origin) * self.unit

    def at(self, p):
        """Screen position of a point given in book coordinates."""
        return self.view.screen(self.w(p))[0]

    def cam(self, **to):
        """Animations of the camera: cam(phi=0, theta=-90, zoom=1.2, persp=0, sx=-3); pass them to one play()."""
        kw = to.pop("anim", {})
        return [self.view.t[k].animate(**kw).set_value(v) for k, v in to.items()]

    # ---- drawing
    def _add(self, build):
        item = Item(self, build)
        self.items.append(item)
        return item

    def _redraw(self, mob):
        polys, segs, sprites = [], [], []
        for item in self.items:
            a = item.op.get_value()
            if a > 0.003:
                for part in item.build(a, item.grown.get_value()):
                    (polys if isinstance(part, _Poly) else segs if isinstance(part, _Seg) else sprites).append(part)
        top = [s for s in segs if s.top] + [s for s in sprites if s.top]
        order = paint_order(polys, [s for s in segs if not s.top], [s for s in sprites if not s.top],
                            self.view.eye(), self.view.depth) + top
        out = []
        for part in order:
            out += self._paint(part)
        mob.draw(out)

    def _paint(self, part):
        if isinstance(part, _Sprite):
            return part.draw(self.view)
        if isinstance(part, _Seg):
            return self._stroke(part)
        shade = interpolate_color(ManimColor(part.color), WHITE, 0.22 * abs(part.n @ LIGHT))
        face = Polygon(*self.view.screen(part.pts), stroke_width=0).set_fill(shade, opacity=part.opacity)
        return [face] + [m for s in part.marks for m in self._stroke(s)]

    def _stroke(self, s):
        ends = self.view.screen(np.array([s.p, s.q]))
        if np.linalg.norm(ends[1] - ends[0]) < 1e-6:
            return []
        layers = [(s.width + s.halo, BG, s.opacity)] if s.halo > 0 else []
        if s.glow > 0:
            layers += [(s.width * k, s.color, s.opacity * s.glow * a) for k, a in ((5.5, 0.08), (3.4, 0.14), (2.0, 0.25))]
        layers.append((s.width, s.color, s.opacity))
        return [VMobject(stroke_color=c, stroke_width=w, stroke_opacity=o).set_points_as_corners(ends)
                for w, c, o in layers]

    # ---- objects (points, rows and numbers may be callables, read every frame)
    def plane(self, row, color, opacity=0.34, grid=0, edge=2.0):
        """The plane a x + b y + c z = d, row = (a, b, c, d), cut by the box. A row with a = b = c = 0 draws nothing.
        grid = n draws n lines each way on the plane (they make a turn easier to see)."""
        get = _call(row)

        def build(a, _):
            r = get()
            pts = clip_plane(r[:3], r[3], self.lo, self.hi)
            if pts is None:
                return []
            n = r[:3] / np.linalg.norm(r[:3])
            q = self.w(pts)
            marks = [_Seg(q[i], q[(i + 1) % len(q)], color, edge, a) for i in range(len(q))]
            if grid:
                marks += [_Seg(p1, p2, color, 1.0, 0.35 * a) for p1, p2 in _grid(q, n, grid)]
            return [_Poly(q, n, float(q[0] @ n), color, opacity * a, marks)]
        item = self._add(build)
        item.row, item.color = get, color
        return item

    def hinge(self, plane1, plane2, color=INK, width=5, glow=1.0, top=True):
        """The line where two planes meet, cut by the box (nothing while they are parallel)."""
        def ends():
            m = meet(plane1.row(), plane2.row())
            return None if m is None else clip_line(*m, self.lo, self.hi)
        return self._segment(ends, color, width, glow, 0.0, top)

    def line(self, p, d, color=INK, width=5, glow=0.0, halo=0.0, top=False):
        """The line p + t d, cut by the box."""
        gp, gd = _call(p), _call(d)
        return self._segment(lambda: clip_line(gp(), gd(), self.lo, self.hi), color, width, glow, halo, top)

    def seg(self, p, q, color=INK, width=4, glow=0.0, halo=0.0, dashes=0, top=False):
        """The segment from p to q (not cut by the box); dashes = n draws it as n dashes."""
        gp, gq = _call(p), _call(q)
        return self._segment(lambda: (gp(), gq()), color, width, glow, halo, top, dashes)

    def _segment(self, ends, color, width, glow, halo, top, dashes=0):
        def build(a, g):
            e = ends()
            if e is None or g < 1e-3:
                return []
            p, q = self.w(e[0]), self.w(e[1])
            q = p + g * (q - p)
            if np.linalg.norm(q - p) < 1e-9:
                return []
            h = halo() if callable(halo) else halo
            if not dashes:
                return [_Seg(p, q, color, width, a, glow, h, top)]
            step = 1 / (2 * dashes - 1)
            return [_Seg(p + 2 * i * step * (q - p), p + (2 * i + 1) * step * (q - p), color, width, a, glow, h, top)
                    for i in range(dashes)]
        return self._add(build)

    def dot(self, p, color=INK, radius=0.08, glow=0.0, top=False):
        gp = _call(p)

        def build(a, _):
            q = self.w(gp())

            def draw(view):
                c = view.screen(q)[0]
                rings = [Dot(c, radius=radius * k, color=color, fill_opacity=o * a * glow)
                         for k, o in ((2.6, 0.12), (1.8, 0.22))] if glow else []
                return [*rings, Dot(c, radius=radius, color=color, fill_opacity=a)]
            return [_Sprite(q, draw, top)]
        return self._add(build)

    def arrow(self, p, q, color=INK, width=4, tip=0.22, top=False):
        gp, gq = _call(p), _call(q)

        def build(a, g):
            u, v = self.w(gp()), self.w(gq())
            v = u + g * (v - u)
            if np.linalg.norm(v - u) < 1e-6:
                return []

            def draw(view):
                s, e = view.screen(np.array([u, v]))
                size = np.linalg.norm(e - s)
                if size < 1e-3:
                    return []
                t = (e - s) / size * min(tip, 0.6 * size)
                m = np.array([-t[1], t[0], 0]) * 0.42
                return [Polygon(e, e - t + m, e - t - m, stroke_width=0).set_fill(color, opacity=a)]
            size = np.linalg.norm(v - u)
            short = v - (v - u) / size * min(0.7 * tip, 0.5 * size)        # the shaft ends inside the tip
            return [_Seg(u, short, color, width, a, 0.0, 0.0, top), _Sprite(v, draw, top)]
        return self._add(build)

    def right_angle(self, corner, u, v, size=0.28, color=INK, width=2.5, top=True):
        """The square mark of a right angle at `corner` between the directions u and v (size in book units)."""
        gc, gu, gv = _call(corner), _call(u), _call(v)

        def build(a, _):
            c, x, y = gc(), gu(), gv()
            x, y = x / np.linalg.norm(x) * size, y / np.linalg.norm(y) * size
            pts = [self.w(c + x), self.w(c + x + y), self.w(c + y)]
            return [_Seg(pts[0], pts[1], color, width, a, top=top), _Seg(pts[1], pts[2], color, width, a, top=top)]
        return self._add(build)

    def frame(self, color=MUTED, width=1.2):
        """The twelve edges of the box."""
        lo, hi = self.lo, self.hi

        def build(a, _):
            c = [self.w([(lo, hi)[i & 1][0], (lo, hi)[i >> 1 & 1][1], (lo, hi)[i >> 2][2]]) for i in range(8)]
            return [_Seg(c[i], c[i | b], color, width, 0.55 * a) for i in range(8) for b in (1, 2, 4) if not i & b]
        return self._add(build)

    def axes(self, length=1.6, at=None, names=("x", "y", "z"), size=30, color=MUTED):
        """Three arrows of the given length (book units) from `at` (default: the lower corner of the box), with names.
        Returns (items, tags): play item.show() for the items and FadeIn / tag.show() for the tags."""
        o = self.lo if at is None else np.asarray(at, float)
        items, tags = [], []
        for i, name in enumerate(names):
            e = np.eye(3)[i] * length
            items.append(self.arrow(o, o + e, color, 2.5, tip=0.16))
            tags.append(self.tag(tex(name, size, color), o + 1.18 * e, direction=None))
        return items, tags

    def tag(self, mob, point, direction=UR, buff=0.12):
        """A flat label that follows a point of the space. Fade it with tag.show() / tag.hide() at any time, also while
        the camera moves. direction=None centres it on the point; it may be a callable."""
        get = _call(point)
        op = ValueTracker(0.0)
        base = [(m, m.get_fill_opacity(), m.get_stroke_opacity()) for m in mob.get_family() if len(m.points)]

        def follow(m):
            d = direction() if callable(direction) else direction
            q = self.at(get())
            m.move_to(q) if d is None else m.next_to(q, d, buff=buff)
            a = op.get_value()
            for part, f, s in base:
                part.set_fill(opacity=f * a)
                part.set_stroke(opacity=s * a)
        mob.add_updater(follow)
        mob.op = op
        mob.show = lambda **kw: op.animate(**kw).set_value(1.0)
        mob.hide = lambda **kw: op.animate(**kw).set_value(0.0)
        follow(mob)
        self.scene.add(mob)
        return mob


def _grid(q, n, k):
    """k lines each way across the convex polygon q (normal n), as pairs of end points."""
    c = q.mean(axis=0)
    u = np.cross(n, [0, 0, 1.0])
    u = np.array([1.0, 0, 0]) if np.linalg.norm(u) < 1e-6 else u / np.linalg.norm(u)
    v = np.cross(n, u)
    P = np.column_stack([(q - c) @ u, (q - c) @ v])
    out = []
    for axis in (0, 1):
        lo, hi = P[:, axis].min(), P[:, axis].max()
        for s in np.linspace(lo, hi, k + 2)[1:-1]:
            hits = []
            for i in range(len(P)):
                a, b = P[i], P[(i + 1) % len(P)]
                if (a[axis] - s) * (b[axis] - s) < 0:
                    hits.append(a + (b - a) * (s - a[axis]) / (b[axis] - a[axis]))
            if len(hits) == 2:
                out.append(tuple(c + h[0] * u + h[1] * v for h in hits))
    return out


# ---------------------------------------------------------------- live numbers and equations

class Glyphs:
    """Digits, signs and letters taken once from LaTeX and copied, so a number that changes every frame costs no LaTeX
    run and every digit has the same width (nothing trembles)."""
    CHARS = "0123456789,+-=xyzt"
    _cache = {}

    def __init__(self, size):
        self.size = size
        row = MathTex(*self.CHARS, font_size=size)
        base = row[0].get_bottom()[1]
        self.g = {c: row[i].shift(-base * UP) for i, c in enumerate(self.CHARS)}
        self.digit = max(self.g[c].width for c in "0123456789") * 1.12

    @classmethod
    def of(cls, size):
        if size not in cls._cache:
            cls._cache[size] = cls(size)
        return cls._cache[size]

    def put(self, c, x, y, color, opacity=1.0):
        """Copy of c with its left edge at x and the baseline at y."""
        m = self.g[c].copy()
        return m.shift(RIGHT * (x - m.get_left()[0]) + UP * y).set_fill(color, opacity=opacity)

    def width(self, s):
        return sum(self.g[c].width * 1.5 if c in ",+-=" else self.digit if c.isdigit() else self.g[c].width * 1.1
                   for c in s)

    def text(self, s, x, y, color, opacity=1.0):
        """s from x to the right; returns (mobjects, end x)."""
        out = []
        for c in s:
            w = self.width(c)
            out.append(self.put(c, x + (w - self.g[c].width) / 2, y, color, opacity))
            x += w
        return out, x


def number_text(v, digits=1):
    """|v| with a decimal comma; whole numbers without decimals."""
    v = abs(v)
    return str(int(round(v))) if abs(v - round(v)) < 1e-6 else f"{v:.{digits}f}".replace(".", ",")


def live_number(get, at, size=34, color=INK, digits=2):
    """A number that follows get() (a sign only when it is negative), its left edge at the point `at`."""
    g = Glyphs.of(size)
    where = _call(at)
    mob = Pool(12)

    def redo(m):
        v, p = float(get()), where()
        s = number_text(v, digits)
        s = ("-" if v < 0 and float(s.replace(",", ".")) != 0 else "") + s
        m.draw(g.text(s, p[0], p[1], color)[0])
    redo(mob)
    mob.add_updater(redo)
    return mob


class LiveRow(Pool):
    """The equation of a row (a, b, c, d) or (a, b, d), read from get_row() every frame. The letters stay in fixed
    columns; a coefficient that is exactly 0 takes its whole term away and leaves the place empty."""

    def __init__(self, get_row, at, size=36, color=INK, digits=1, step=1.42):
        super().__init__(40)
        self.get_row, self.at, self.g, self.col = _call(get_row), np.asarray(at, float), Glyphs.of(size), color
        self.digits, self.step = digits, step * size / 36
        self.op = ValueTracker(1.0)
        self.redo(self)
        self.add_updater(self.redo)

    def redo(self, _):
        r, g, a = self.get_row(), self.g, self.op.get_value()
        out, first, (x0, y0) = [], True, self.at[:2]
        for i, v in enumerate(r[:-1]):
            if abs(v) < 1e-6:
                continue
            var = "xyzt"[i]
            s = "" if abs(abs(v) - 1) < 1e-6 else number_text(v, self.digits)
            right = x0 + (i + 1) * self.step                       # right edge of the letter
            left = right - g.width(var) - g.width(s)
            out += g.text(s + var, left, y0, self.col, a)[0]
            if v < 0 or not first:
                out += g.text("-" if v < 0 else "+", left - g.width("+") * 1.12, y0, self.col, a)[0]
            first = False
        x = x0 + (len(r) - 1) * self.step
        if first:                                                  # 0 = d: the row has lost every letter
            out += g.text("0", x - g.width("0"), y0, self.col, a)[0]
        more, x = g.text("=", x + 0.12, y0, self.col, a)
        d = r[-1]
        more2, _ = g.text(("-" if d < -1e-6 else "") + number_text(d, self.digits), x + 0.12, y0, self.col, a)
        self.draw([*out, *more, *more2])

    def show(self, **kw):
        return self.op.animate(**kw).set_value(1.0)

    def hide(self, **kw):
        return self.op.animate(**kw).set_value(0.0)


# ---------------------------------------------------------------- scenes

class SpaceMixin:
    """Put before HouseScene or DiscreteNarrated in the bases."""

    def space(self, **kw):
        sp = Space(self, **kw)
        self.add(sp.mob)
        return sp

    def play(self, *args, **kwargs):
        # HouseScene's off-frame check reads a tracker's value as its position (an angle of 65 is "outside the
        # frame"); trackers are never drawn, so they are marked as already reported
        warned = self.__dict__.setdefault("_warned_off_frame", set())
        for a in args:
            m = getattr(a, "mobject", None)
            if isinstance(m, ValueTracker):
                warned.add(id(m))
        for m in self.mobjects:
            if isinstance(m, Pool) and len(m.submobjects) < 2 * m.used:
                m.reserve(2 * m.used + 50)
        super().play(*args, **kwargs)


class LA3DNarrated(SpaceMixin, DiscreteNarrated):
    """Base of the narrated linear algebra videos: narration sync, cards, layout checks and Space."""


class LA3DDemo(SpaceMixin, HouseScene):
    """About 20 s with every helper: a plane turning about its hinge with its live equation, then two skew lines."""

    def construct(self):
        P = np.array([3.0, -1, 2])
        c = ValueTracker(0.0)
        r1, r2 = np.array([1.0, -1, -1, 2]), np.array([2.0, -1, 1, 9])
        sp = self.space(origin=P, unit=1.0, box=2.0, phi=68, theta=-52, persp=0.04, sx=-2.6, sy=-0.2)
        box = sp.frame()
        p1 = sp.plane(r1, BLUE)
        p2 = sp.plane(lambda: r2 + c.get_value() * r1, ORANGE, grid=5)
        h = sp.hinge(p1, p2)
        dot = sp.dot(P, INK, 0.09, glow=1.0, top=True)
        axes, names = sp.axes(1.3)
        eq1 = LiveRow(r1, (1.6, 1.2, 0), color=BLUE)
        eq2 = LiveRow(lambda: r2 + c.get_value() * r1, (1.6, 0.4, 0), color=ORANGE)
        self.play(box.show(), *[a.show() for a in axes], *[n.show() for n in names], run_time=0.8)
        self.play(p1.show(), p2.show(), FadeIn(eq1), FadeIn(eq2), run_time=1.0)
        self.play(h.grow(), dot.show(), run_time=1.0)
        self.play(c.animate.set_value(-2.0), run_time=3.0)
        self.play(*sp.cam(theta=10, anim={"rate_func": linear}), run_time=3.0)
        self.wait(0.5)
        self.play(*[i.hide() for i in (box, p1, p2, h, dot, *axes)], *[n.hide() for n in names], eq1.hide(), eq2.hide(),
                  run_time=0.7)

        s2 = self.space(origin=(0.75, 1.25, 0.5), unit=0.62, box=((-3, -3, -4.6), (4.6, 5.6, 5.6)),
                        phi=90, theta=-90, persp=0)
        A, d1, C, d2 = np.array([1.0, 3, 1]), np.array([1.0, 1, 2]), np.array([0.0, -1, -4]), np.array([2.0, 2, 6])
        halo = ValueTracker(0.0)
        l1 = s2.line(A, d1, BLUE, 6, halo=halo.get_value)
        l2 = s2.line(C, d2, ORANGE, 6, halo=halo.get_value)
        M, N = np.array([-1.5, 0.5, -4]), C
        mn = s2.seg(M, N, INK, 5, glow=1.0)
        ang = s2.right_angle(M, d1, N - M, 0.45)
        self.play(l1.grow(), l2.grow(), run_time=1.0)
        self.play(halo.animate.set_value(10), run_time=0.3)
        self.play(*s2.cam(phi=60, theta=-30), run_time=2.5)
        self.play(mn.grow(), ang.show(), run_time=0.8)
        self.play(*s2.cam(phi=0, theta=-90), run_time=2.5)
        self.wait(1.0)


# ---------------------------------------------------------------- self-check (no render)

def _self_check():
    ok = 0
    lo, hi = np.full(3, -2.0), np.full(3, 2.0)
    rng = np.random.default_rng(509)
    # clipped planes: every vertex lies in the plane and on the box; the area does not depend on the vertex order
    for _ in range(300):
        n, d = rng.normal(size=3), rng.uniform(-2, 2)
        pts = clip_plane(n, d, lo, hi)
        if pts is None:
            corners = np.array(np.meshgrid(*[[-2, 2]] * 3)).reshape(3, -1).T @ n - d
            assert corners.min() > -1e-6 or corners.max() < 1e-6
            continue
        assert np.allclose(pts @ n, d) and np.allclose(np.abs(pts).max(axis=1), 2) and 3 <= len(pts) <= 6
        turns = [np.cross(pts[(i + 1) % len(pts)] - pts[i], pts[(i + 2) % len(pts)] - pts[(i + 1) % len(pts)]) @ n
                 for i in range(len(pts))]
        assert min(turns) > -1e-6 or max(turns) < 1e-6                       # convex, in order
        ok += 1
    # paint order: along random rays from the eye, the pieces hit must come far to near
    view = View(phi=62, theta=-37, persp=0.05)
    hits = 0
    for _ in range(40):
        polys = []
        for _ in range(3):
            n = rng.normal(size=3)
            n /= np.linalg.norm(n)
            d = rng.uniform(-0.8, 0.8)
            polys.append(_Poly(clip_plane(n, d, lo, hi), n, d, BLUE, 1.0))
        order = paint_order(polys, [], [], view.eye(), view.depth)
        for _ in range(60):
            ray = rng.uniform(-1.5, 1.5, 3) - view.eye()
            ts = []
            for p in order:
                t = (p.d - view.eye() @ p.n) / (ray @ p.n)
                x = view.eye() + t * ray
                m = len(p.pts)
                side = [np.cross(p.pts[(i + 1) % m] - p.pts[i], x - p.pts[i]) @ p.n for i in range(m)]
                if min(side) > 1e-6 or max(side) < -1e-6:
                    ts.append(t)
            assert all(a > b - 1e-6 for a, b in zip(ts, ts[1:])), ts
            hits += len(ts) > 1
    # the camera: from above and from the front
    v = View(phi=0, theta=-90, persp=0)
    assert np.allclose(v.screen([[1, 2, 3]])[0], [1, 2, 0])
    v = View(phi=90, theta=-90, persp=0)
    assert np.allclose(v.screen([[1, 2, 3]])[0], [1, 3, 0]) and v.depth([[0, -1, 0]])[0] > 0
    # the hinge of the first turn and the two shadows of the skew lines
    p, u = meet([1, -1, -1, 2], [2, -1, 1, 9])
    assert np.allclose(np.cross(u, [2, 3, -1]), 0) and np.allclose(np.cross(np.array([3, -1, 2]) - p, u), 0)
    assert meet([0, 3, -3, 0], [0, 3, -3, 1]) is None
    assert number_text(-0.25) == "0,2" and number_text(3.0) == "3"
    print(f"ok: {ok} clipped planes, {hits} rays through more than one plane in the right order, camera, hinge")


if __name__ == "__main__":
    _self_check()
