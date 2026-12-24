"""A surface under the microscope: differentiable in two variables, tangent plane (script: math_analysis/active_videos/plane/PLAN.md, version 2).
Narration: narration/ma_plane.hy.json (21 beats, five stops); the lens, surfaces, plane, error and camera: ma_plane_stage.py.

Three surfaces in one lens: x² + y² at (1; 1) becomes flat (the plane of its two slopes, stop 1, the error against the distance); x²y/(x² + y²) at the
origin behind a mask (stop 2), on the line y = x (stop 3), under the microscope: nothing changes; what differentiable means, candidate and tangent plane; a
friend's claim, the derivative that is not continuous (stop 4), the theorem; three steps; x²y²/(x² + y²) for the student (stop 5); takeaway, open question.

Steps (from animations/, Python of the main checkout; everything that takes longer runs on the bench of cloud/bench):
    tools/non_essential/check_anchors.py scenes/ma_plane_narrated.py narration/ma_plane.hy.json
    tools/non_essential/draft_narration.py narration/ma_plane.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_plane_narrated.py MaPlaneNarrated
    NARRATION_DRAFT=1 MA_FROM=microscope MA_TO=microscope tools/render_check.py scenes/ma_plane_narrated.py MaPlaneNarrated
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Arrow, Create, FadeIn, FadeOut, Line, RoundedRectangle, Transform, VGroup, config, there_and_back,
    there_and_back_with_pause,
)

from _discrete import pause_icon, tex_parts  # noqa: E402
from ma_plane_stage import (  # noqa: E402
    BG, BLUE, BUTT, FAR, HOME, INK, MUTED, NEAR, ORANGE, RED, UNIT, VIEWS, Film, Lens, LiveText, Track, bowl, fit, label, second, tex, third,
    two_digits, words,
)

# ---------------------------------------------------------------- the words on the screen; formulas stand between $ signs
TITLE = ("Մակերևույթը", "մանրադիտակի տակ")
TITLE_2 = ("Դիֆերենցելիություն", "և շոշափող հարթություն")
W = {
    "step": "քայլ", "half": ("բարձրությունները՝", "1 : 2"),
    "finite": "եթե ածանցյալը վերջավոր է", "which": "Ո՞ր հարթությունն է սա",
    "surface": "մակերևույթի բարձրությունը", "plane": "հարթության բարձրությունը",
    "distance": "հեռավորություն", "error": "սխալանք", "height": "բարձրություն",
    "conclude": "Ի՞նչ կարելի է եզրակացնել միայն սրանից",
    "only": "միակ թեկնածուն", "tangent": "շոշափող հարթություն",
    "diff": ("$f$-ը որոշված է $P_0$ կետի շրջակայքում։", "Այն դիֆերենցելի է $P_0$ կետում, եթե", "գոյություն ունեն $A$ և $B$ թվեր, որ"),
    "when": "երբ $\\rho\\to 0$",
    "claim": ("«$f$-ը $P_0$ կետում անընդհատ է,", "մասնակի ածանցյալները գոյություն ունեն,", "ուրեմն $f$-ը դիֆերենցելի է»"),
    "gap": "և ...", "missing": "և $P_0$ կետում անընդհատ են,",
    "problem": "Ի՞նչ խնդիր ունի $f'_x$-ը սկզբնակետում", "broken": "$f'_x$-ը սկզբնակետում անընդհատ չէ",
    "theorem": "Թեորեմ 1.3",
    "th": (("Մասնակի ածանցյալները վերջավոր են", "$P_0$ կետի շրջակայքում"), ("և անընդհատ են $P_0$ կետում",), ("$f$-ը դիֆերենցելի է $P_0$ կետում",)),
    "back": "Եթե պայմանը խախտվում է՝ սահմանումով.",
    "check": "Ստուգում երեք քայլով",
    "s1": "մասնակի ածանցյալները կետում", "s1b": "եթե գոնե մեկը չկա կամ անվերջ է, դիֆերենցելի չէ",
    "s2": "միակ թեկնածուն", "s3": "սխալանքը հեռավորության համեմատ",
    "no": "ոչ՝ մեկ ճանապարհ, որով չի ձգտում զրոյի", "yes": "այո՝ գնահատական բոլոր մոտ կետերի համար",
    "your_turn": "Ձեր հերթն է",
    "t1": "Թեկնածուն՝", "t2": "Բոլոր կետերում՝", "t3": "Սկզբնակետում կա՞ շոշափող հարթություն",
    "c0": "$f$-ը որոշված է $P_0$ կետի շրջակայքում, այդ կետում ունի վերջավոր մասնակի ածանցյալներ",
    "c1": "Միակ թեկնածուն՝", "c2": "Շոշափող հարթություն է, եթե", "c3": ("Բավական է՝ մասնակի ածանցյալները գոյություն ունեն", "$P_0$ կետի շրջակայքում և անընդհատ են $P_0$ կետում"),
    "c4": "Միայն դրանց գոյությունը բավական չէ՝",
    "home": "Մի հարց տանը մտածելու համար", "lines": "Սկզբնակետով անցնող ցանկացած ուղղի վրա", "slope0": "թեքությունը սկզբնակետում 0 է",
    "ask": ("Արդյո՞ք $Z=0$ հարթությունը սկզբնակետում", "շոշափող հարթություն է"), "justify": "Հիմնավորեք պատասխանը",
    "comments": "Պատասխանը գրեք մեկնաբանություններում",
}
CHOOSE, COMPUTE, SOLVE = "Դադար տվեք և ընտրեք", "Դադար տվեք և հաշվեք", "Դադար տվեք և լուծեք"
PREDICT = ("կստացվի հորիզոնական հարթություն", "կարող է ստացվել նաև թեք հարթություն", "եթե հարթություն ստացվի, այն հորիզոնական է")
LETTERS = ("ա)", "բ)", "գ)")
PAUSES = dict(estimate_ask=8, predict_ask=6, diagonal_ask=8, partial_ask=8, task_ask=8)      # seconds of the ring

# ---------------------------------------------------------------- places
PX, PW = -1.15, 7.95                                                     # the right column: its left edge, its width
FN_Y = 3.05                                                              # the function
TOP_Y = 3.24                                                             # the scale above the lens
SMALL = 22
NEIGHBOUR = (1.0, 2.0)                                                   # the point of the estimate, in steps (zoom 10: (1,1; 1,2))
ANY = (1.25, 1.4)                                                        # the point of the definition, in steps
MARK = 2.0                                                               # the marked point (h; h) of the second surface, in steps
RATIO = r"\frac{1}{2\sqrt2}"


# ---------------------------------------------------------------- small flat things (as in ma_two_vars_narrated.py)

def put(mob, x, y, width=PW):
    """Left end at x, middle at y, never wider than `width`."""
    fit(mob, width)
    return mob.move_to([x + mob.width / 2, y, 0])


def rows_of(rows, size=26, color=INK, buff=0.14):
    return VGroup(*[words(r, size, color) for r in rows]).arrange(DOWN, buff=buff, aligned_edge=LEFT)


def line(*parts, buff=0.2):
    """Words and formulas in one row."""
    return VGroup(*parts).arrange(RIGHT, buff=buff)


def coloured(parts, size=42):
    """A formula from (LaTeX, colour) pairs."""
    m = tex_parts([p for p, _ in parts], size)
    for piece, (_, c) in zip(m, parts):
        piece.set_color(c)
    return m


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


class Card:
    """A question with three lettered options in the right column."""

    def __init__(self, question, options, top, size=27, low=-1.62):
        x0, x1 = PX - 0.18, PX + PW + 0.05
        self.frame = box(x1 - x0, top - low).move_to([(x0 + x1) / 2, (top + low) / 2, 0])
        self.question = put(question, PX + 0.05, 0, PW - 0.2)
        self.rows = VGroup(*[label(f"{a}  {o}", size) for a, o in zip(LETTERS, options)])
        self.rows.scale(min(1.0, (PW - 0.9) / max(r.width for r in self.rows)))
        room = top - 0.22 - (low + 0.25)
        heights = [self.question.height, *[r.height for r in self.rows]]
        gap = (room - sum(heights)) / len(heights)
        y = top - 0.22
        for m, h in zip((self.question, *self.rows), heights):
            put(m, PX + (0.05 if m is self.question else 0.2), y - h / 2, PW - 0.9)
            y -= h + gap * len(heights) / (len(heights) - 1)
        self.marks = []

    def mark(self, i, good):
        m = check_mark() if good else cross_mark()
        m.next_to(self.rows[i], RIGHT, buff=0.25)
        self.marks.append(m)
        return FadeIn(m, scale=1.4)

    def mobs(self):
        return [self.frame, self.question, self.rows, *self.marks]


class MaPlaneNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_plane"
    BEATS = ("hook", "candidate", "estimate_ask", "estimate_answer", "ratio", "predict_ask", "predict_answer", "diagonal_ask", "diagonal_answer", "microscope",
             "definition", "tangent", "claim", "partial_ask", "partial_answer", "theorem", "steps", "task_ask", "task_answer", "takeaway", "closing")

    def construct(self):
        lens = self.l = Lens(self)
        self.gone, self.items = [], []                                   # flat things and parts of the picture to clear later
        self.light = None                                                # the light behind what the voice names (lamp)
        zoom = LiveText(lambda: two_digits(10 ** lens.z()), -6.62, TOP_Y, lead=r"\times", size=40)
        step = LiveText(lambda: two_digits(lens.s()), -2.62, TOP_Y, size=36)
        x0, x1 = -2.8 - UNIT, -2.8
        bar = VGroup(Line([x0, TOP_Y, 0], [x1, TOP_Y, 0]), *[Line([x, TOP_Y - 0.1, 0], [x, TOP_Y + 0.1, 0]) for x in (x0, x1)]).set_stroke(INK, 4.5)
        name = label(W["step"], SMALL, MUTED)
        name.move_to([x0 - 0.14 - name.width / 2, TOP_Y - 0.02, 0])
        self.scale_ = [zoom, step, bar, name]
        self.big_zoom = LiveText(lambda: two_digits(10 ** lens.z()), PX + 0.4, 1.15, lead=r"\times", size=96)
        self.run_beats()

    # ---------- helpers

    def play(self, *args, **kw):
        """FadeOut of a group that was taken apart before leaves its parts in the scene: remove them as well."""
        super().play(*args, **kw)
        for a in args:
            if isinstance(a, FadeOut):
                self.remove(*a.mobject.get_family())

    def whole(self, old, new):
        """`new` takes the place of `old` as one object, after parts of both were faded."""
        self.remove(*old.get_family(), *new.get_family())
        self.add(new)

    def leave(self, *mobs):
        self.gone += mobs

    def leave_items(self, *items):
        self.items += items

    def clear(self, *more, keep=()):
        """Animations that take away what the last beats left."""
        out = [FadeOut(m) for m in (*self.gone, *more) if m not in keep] + [i.hide() for i in self.items if i not in keep]
        self.gone, self.items = [m for m in self.gone if m in keep], [i for i in self.items if i in keep]
        return out

    def rows(self, *mobs):
        """Bring flat things in and remember them."""
        self.leave(*mobs)
        return [FadeIn(m, shift=UP * 0.08) for m in mobs]

    def lamp(self, *mobs, pad=0.12):
        """A quiet light behind what the voice names just now: it comes on, or it moves over from the last place; a long way it does not travel
        (an empty box would fly over the screen): it goes out there and comes on here."""
        g = VGroup(*mobs)
        p = RoundedRectangle(corner_radius=0.1, width=g.width + 2 * pad, height=g.height + 1.6 * pad, stroke_width=0)
        p.set_fill(INK, opacity=0.14).move_to(g).set_z_index(-1)
        if self.light is not None and np.linalg.norm(p.get_center() - self.light.get_center()) < 3.2:
            return [Transform(self.light, p)]
        out = self.lamp_off()
        self.light = p
        self.allow_overlap(p)
        return [*out, FadeIn(p)]

    def lamp_off(self):
        p, self.light = self.light, None
        return [] if p is None else [FadeOut(p)]

    def two_axes(self, width=6.0, glow=1.1):
        """The surface over the two axes (its height is 0 there): two bright lines, still hidden."""
        return [self.l.seg((-FAR * a, -FAR * b, 0), (FAR * a, FAR * b, 0), INK, width, glow=glow) for a, b in ((1, 0), (0, 1))]

    def stop(self, text):
        """The pause sign, at its fixed place."""
        s = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        fit(s, 3.7)
        return s.move_to([self.STOP[0] + s.width / 2, self.STOP[1], 0])

    def pause(self, text):
        """The end of a stop: the sign with its words, then the ring for the whole pause."""
        s = self.stop(text)
        self.play(FadeIn(s), *self.lamp_off(), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES[self._key])
        self.play(FadeOut(s), run_time=0.3)

    def legs(self, track, *places):
        """One smooth move of a track through (value, seconds from now)."""
        stops = [(0.0, track()), *[(t, v) for v, t in places]]
        speeds = [(b - a) / (t - s) for (s, a), (t, b) in zip(stops, stops[1:])]
        for i, ((s, _), (t, v)) in enumerate(zip(stops, stops[1:])):
            track.go(v, t - s, delay=s, speed=0.0 if i == len(speeds) - 1 else (speeds[i] + speeds[i + 1]) / 2)

    def dark(self, *more, seconds=0.4):
        """Take the picture out of the lens for a moment to change what it shows; the lens itself stays."""
        self.play(self.l.master.animate.set_value(0.0), *self.clear(), *more, run_time=seconds)

    def back(self, *more, seconds=0.5):
        self.play(self.l.master.animate.set_value(1.0), *more, run_time=seconds)

    def show_surface(self, fn, zoom=1.0):
        """Set the lens (while it is dark) to one of the three surfaces in M, all of it hidden."""
        lens = self.l
        lens.set_surface(fn, NEAR if fn is bowl else FAR, 0.5 if fn is bowl else 1.0, cut=fn is second)
        lens.z, lens.unfold = Track(self, np.log10(zoom)), Track(self, 1.0)
        lens.a, lens.b = (Track(self, 2.0 if fn is bowl else 0.0) for _ in range(2))
        lens.view.jump(**VIEWS["B" if fn is bowl else "M"])
        for i in (lens.net, lens.sheet, lens.fence, lens.level, lens.axes):
            i.op.set_value(0.0)
            i.grown.set_value(1.0)

    def note_half(self):
        m = VGroup(*[label(s, SMALL, MUTED) for s in W["half"]]).arrange(DOWN, buff=0.08, aligned_edge=RIGHT)
        return m.move_to([-1.9 - m.width / 2, -2.3, 0])

    def second_function(self, y=2.8, size=40):
        """x²y/(x² + y²) with its value at the origin."""
        return put(tex_parts([r"f(x;\,y)=", r"\frac{x^2y}{x^2+y^2},", r"\quad f(0;\,0)=0"], size), PX, y)

    def way_ratio(self, size=36, about=False, color=RED):
        """The ratio of the second surface, never without its way."""
        m = tex_parts([r"x=y=h>0:\quad", r"\frac{E}{\rho}" + (r"\approx 0{,}354" if about else "=" + RATIO)], size)
        m[1].set_color(color)
        return m

    # ================================================================ a surface under the microscope

    def b_hook(self):
        self.beat("hook")
        lens = self.l
        lens.glass.now()
        self.show_surface(bowl)
        zoom, step, bar, name = self.scale_
        zoom.op.set_value(1.0), step.op.set_value(1.0)
        self.add(zoom, step, bar, name)
        head = VGroup(rows_of(TITLE, 46, buff=0.2), rows_of(TITLE_2, 27, MUTED)).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        put(head, 0.3, 0.5)

        def graph():
            t, s = np.linspace(-4.6, 4.6, 321), lens.s()
            return np.column_stack([HOME["x"] + UNIT * t, HOME["y"] + UNIT * 3.4 * (np.sin(0.52 * s * t + 0.95) - np.sin(0.95)) / s])
        curve, self.p0 = lens.curve(graph), lens.dot((0, 0, 0), INK, 0.085)
        curve.now(), self.p0.now()                                       # the first frame is complete: title, curve, point
        self.add(head)
        for m in (zoom, step, lens.mob):
            m.update(0)
        note = label(W["finite"], SMALL, MUTED)
        note.move_to([-6.5 + note.width / 2, 2.52, 0])
        self.until_phrase("Մեկ փոփոխականի")
        lens.flash((0, 0, 0), size=0.6)
        self.until_phrase("մանրադիտակի տակ")
        lens.z.go(2.0, max(2.6, self.cue("Իսկ ի՞նչ") - 0.4))
        self.play(FadeIn(note), run_time=0.6)
        self.until_phrase("ի՞նչ կլինի մակերևույթի")
        self.play(curve.hide(), FadeOut(note), FadeOut(head), run_time=0.4)
        lens.z = Track(self, 0.0)
        lens.net.op.set_value(1.0)
        self.play(lens.net.grow(), run_time=1.0)
        # a line of the surface and a straight ruler along it: without them the eye has nothing to compare the bend with
        k = 1.06 * NEAR / np.sqrt(2)
        line_, ruler = lens.section(45), lens.seg((-k, -k, -4 * k), (k, k, 4 * k), INK, 2.6, dashes=22, alpha=0.9)
        self.play(line_.show(), ruler.show(), run_time=0.4)
        self.until_phrase("Խոշորացնենք")
        self.add(self.big_zoom)
        lens.z.go(1.0, 2.3)
        self.play(self.big_zoom.show(), run_time=0.5)
        self.until_phrase("Հարյուր անգամ")
        lens.z.go(2.0, 2.4)
        self.until_phrase("Ո՞ր հարթությունն")
        ask = put(label(W["which"], 34), PX + 0.45, -0.3)
        self.play(*self.rows(ask), run_time=0.7)
        self.finish_beat()
        self.leave_items(line_, ruler)

    def b_candidate(self):
        self.beat("candidate")
        lens = self.l
        fn = self.fn = put(line(tex("z=x^2+y^2", 46), label(W["surface"], 24, MUTED), buff=0.45), PX, FN_Y)
        self.until_phrase("Այս մակերևույթի բարձրությունը")
        self.dark(self.big_zoom.hide(), seconds=0.3)
        self.show_surface(bowl)
        lens.net.now()
        self.half = self.note_half()
        self.back(FadeIn(self.half), FadeIn(fn, shift=UP * 0.08), seconds=0.5)
        self.until_phrase("Մեր կետում")
        self.p0_name = lens.tag(tex("P_0", 34), (0, 0, 0), (0.12, -0.32))
        at = put(tex(r"P_0=(1;\,1),\qquad z_0=1+1=2", 40), PX, 2.25)
        lens.flash((0, 0, 0), size=0.6)
        self.play(self.p0_name.show(), *self.rows(at), run_time=0.7)
        self.until_phrase("Մասնակի ածանցյալները")
        der = put(tex("z'_x=2x,\\qquad z'_y=2y", 40), PX, 1.45)
        self.play(*self.rows(der), run_time=0.7)
        self.until_phrase("այստեղ երկուսն էլ")
        val = put(tex("z'_x(P_0)=2,\\qquad z'_y(P_0)=2", 40, ORANGE), PX, 0.7)
        slopes = [lens.seg((-2.1 * u, -2.1 * v, -4.2), (2.1 * u, 2.1 * v, 4.2), ORANGE, 6.0, glow=0.7) for u, v in ((1, 0), (0, 1))]
        runs = [lens.seg((1.1 * u, 1.1 * v, 2.2), (2.1 * u, 2.1 * v, 2.2), INK, 3.2) for u, v in ((1, 0), (0, 1))]
        rises = [lens.seg((2.1 * u, 2.1 * v, 2.2), (2.1 * u, 2.1 * v, 4.2), INK, 3.2) for u, v in ((1, 0), (0, 1))]
        tags = [lens.tag(tex(s, 32), p, sh) for s, p, sh in (("1", (1.65, 0, 2.2), (0.0, -0.22)), ("2", (2.1, 0, 3.2), (0.18, 0.0)),
                                                             ("1", (0, 1.65, 2.2), (0.16, -0.12)), ("2", (0, 2.1, 3.2), (0.18, 0.0)))]
        self.play(lens.net.to(0.45), *[s.grow() for s in slopes], *self.rows(val), run_time=1.0)
        self.play(*[m.show() for m in (*runs, *rises, *tags)], run_time=0.6)
        self.until_phrase("միայն մեկ հարթություն")
        self.play(lens.sheet.grow(), lens.net.to(0.75), run_time=1.6)
        self.until_phrase("Դրա բարձրությունը երկու է")
        zf = self.zf = put(line(tex(r"Z=2+2\Delta x+2\Delta y", 48, ORANGE), label(W["plane"], 24, MUTED), buff=0.45), PX, -0.35)
        inc = self.inc = put(tex(r"\Delta x=x-1,\qquad \Delta y=y-1", 38), PX, -1.15)
        self.play(FadeIn(zf, shift=UP * 0.08), run_time=0.7)
        self.play(FadeIn(inc, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.leave_items(*slopes, *runs, *rises, *tags)

    def b_estimate_ask(self):
        self.beat("estimate_ask")
        lens = self.l
        self.until_phrase("Հարթությամբ")
        self.play(*self.clear(), lens.net.show(), self.zf.animate.shift(UP * 2.55), self.inc.animate.shift(UP * 2.6), run_time=0.9)
        self.until_phrase("մոտակա մի կետ")
        u, v = NEIGHBOUR
        lens.z.go(1.0, 1.9)
        guide = self.guide = lens.seg(lambda: lens.Z(u, v) - [0, 0, 2.0], lambda: lens.S(u, v) + [0, 0, 2.2], MUTED, 3.0, dashes=9)
        name = self.p_name = lens.tag(tex("P", 34), lambda: lens.S(u, v) + np.array([0, 0, 2.2]), (0.0, 0.2))
        pt = self.pt = put(tex(r"P=(1{,}1;\ 1{,}2)", 40), PX, 0.6)
        self.play(FadeIn(pt, shift=UP * 0.08), run_time=0.8)
        self.wait(0.8)
        self.play(guide.show(), name.show(), run_time=0.6)
        self.until_phrase("Ճշգրիտ բարձրությունն")
        zl = self.zl = put(tex(r"z=1{,}21+1{,}44=2{,}65", 42), PX, -0.1)
        lens.flash(lambda: lens.S(u, v), size=0.5)
        self.play(FadeIn(zl, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("երկու ամբողջ վաթսունհինգ")
        self.play(*self.lamp(zl), run_time=0.6)
        self.until_phrase("Ի՞նչ է տալիս")
        a1 = self.a1 = put(tex_parts(["Z=", r"\ ?"], 46, ORANGE), PX, -0.85)
        lens.flash(lambda: lens.Z(u, v), ORANGE, size=0.5)
        self.play(FadeIn(a1, shift=UP * 0.08), *self.lamp(a1), run_time=0.6)
        self.until_phrase("որքա՞ն է սխալանքը")
        a2 = self.a2 = put(tex_parts(["z-Z=", r"\ ?"], 46, RED), PX, -1.6)
        self.play(FadeIn(a2, shift=UP * 0.08), *self.lamp(a2), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)

    def b_estimate_answer(self):
        self.beat("estimate_answer")
        lens, (u, v) = self.l, NEIGHBOUR
        self.until_phrase("Երկու ամբողջ վեց")
        c1 = put(tex_parts(["Z=", r"2+0{,}2+0{,}4=2{,}6"], 46, ORANGE), PX, -0.85)
        spot = lens.dot(lambda: lens.Z(u, v), ORANGE, 0.06, glow=0.35)
        self.play(FadeOut(self.a1[1]), FadeIn(c1[1]), spot.show(), run_time=0.6)
        self.whole(self.a1, c1)
        self.until_phrase("ոչ թե կոորդինատները")
        i2 = put(tex(r"\Delta x=1{,}1-1=0{,}1,\qquad \Delta y=1{,}2-1=0{,}2", 38), PX, self.inc.get_y())
        wrong = put(tex(r"2+2\cdot 1{,}1+2\cdot 1{,}2=6{,}6", 40, MUTED), PX, -2.4)
        strike = Line(wrong.get_left() + LEFT * 0.08, wrong.get_right() + RIGHT * 0.08, color=INK, stroke_width=3)
        self.allow_overlap(strike)
        self.play(FadeIn(wrong), run_time=0.5)
        self.play(Create(strike), FadeOut(self.inc), FadeIn(i2), run_time=0.7)
        self.until_phrase("Սխալանքը հինգ")
        c2 = put(tex_parts(["z-Z=", r"2{,}65-2{,}6=0{,}05"], 46, RED), PX, -1.6)
        self.red, self.spot = lens.post(u, v), spot
        # the two heights at P as a flat picture: 0,05 is only a few pixels in the lens
        y0, y1 = -1.25, 0.1
        low, high = (Line([4.75, y, 0], [5.95, y, 0], color=c, stroke_width=6) for y, c in ((y0, ORANGE), (y1, BLUE)))
        gap = Line([5.35, y0, 0], [5.35, y1, 0], color=RED, stroke_width=8)
        nums = VGroup(tex(r"2{,}6", 34, ORANGE).next_to(low, RIGHT, buff=0.14), tex(r"2{,}65", 34, BLUE).next_to(high, RIGHT, buff=0.14),
                      tex(r"0{,}05", 34, RED).next_to(gap, RIGHT, buff=0.12))
        flat2 = VGroup(low, high, nums[:2])
        self.play(self.red.grow(), FadeOut(self.a2[1]), FadeIn(c2[1]), FadeIn(flat2), run_time=0.7)
        self.whole(self.a2, c2)
        self.play(Create(gap), FadeIn(nums[2]), run_time=0.6)
        self.until_phrase("աճերի քառակուսիների")
        gen = put(tex_parts(["z-Z=", r"\Delta x^2+\Delta y^2", r"=\rho^2"], 46), PX, -2.4)
        gen[0].set_color(RED)
        num = put(tex(r"0{,}01+0{,}04=0{,}05", 32, MUTED), 4.35, -2.42, 2.5)
        self.play(FadeOut(wrong), FadeOut(strike), FadeIn(gen[:2], shift=UP * 0.08), FadeIn(num), run_time=0.7)
        self.until_phrase("հեռավորության քառակուսին")
        o = np.array([5.1, -1.5, 0])
        a, b = o + RIGHT * 0.85, o + RIGHT * 0.85 + UP * 1.7
        legs = VGroup(Line(o, a), Line(a, b)).set_stroke(MUTED, 4)
        hyp = Line(o, b, color=INK, stroke_width=6)
        flat = VGroup(tex("P_0", 32).next_to(o, LEFT, buff=0.12), tex("P", 32).next_to(b, UP, buff=0.1), tex(r"\Delta x", 32).next_to(legs[0], DOWN, buff=0.1),
                      tex(r"\Delta y", 32).next_to(legs[1], RIGHT, buff=0.1), tex(r"\rho", 38).move_to((o + b) / 2 + LEFT * 0.28 + UP * 0.08))
        self.play(*[FadeOut(m) for m in (flat2, gap, nums[2])], run_time=0.3)
        self.play(Create(legs), FadeIn(flat), run_time=0.5)
        self.play(Create(hyp), FadeIn(gen[2]), run_time=0.7)
        self.add(gen)
        self.finish_beat()
        self.leave(i2, self.pt, self.zl, c1, c2, gen, num, legs, hyp, flat)

    def b_ratio(self):
        self.beat("ratio")
        lens = self.l
        self.play(*self.clear(), run_time=0.3)
        xs, ys = (PX, 1.6, 3.6, 5.4), (0.75, 0.05, -0.6)
        e = VGroup(line(label(W["error"], 24, MUTED), tex("E=z-Z", 44, RED), buff=0.25), line(label(W["distance"], 24, MUTED), tex(r"\rho", 44), buff=0.25)).arrange(RIGHT, buff=0.9)
        put(e, PX, 1.5)
        heads = [put(tex(s, 38, MUTED), x + 0.35, ys[0]) for s, x in zip((r"\rho", "E", r"E/\rho"), xs[1:])]
        rule = Line([PX, ys[0] - 0.32, 0], [6.8, ys[0] - 0.32, 0], color=MUTED, stroke_width=1.8)
        cell = lambda s, i, j, c=INK: put(tex(s, 38, c), xs[j], ys[i])
        r1 = [cell(r"(1{,}1;\ 1{,}2)", 1, 0), cell(r"\approx 0{,}22", 1, 1), cell(r"0{,}05", 1, 2, RED), cell(r"\approx 0{,}22", 1, 3, RED)]
        r2 = [cell(r"(1{,}01;\ 1{,}02)", 2, 0), cell(r"\approx 0{,}022", 2, 1), cell(r"0{,}0005", 2, 2, RED), cell(r"\approx 0{,}022", 2, 3, RED)]
        self.until_phrase("հեռավորությունը փոքրանում է")
        self.play(FadeIn(e), *[FadeIn(m) for m in (*heads[:2], rule, *r1[:3])], run_time=0.7)
        self.play(*[FadeIn(m, shift=UP * 0.08) for m in r2[:2]], run_time=0.6)
        self.until_phrase("հարյուր անգամ")
        self.play(FadeIn(r2[2], shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Մանրադիտակն ամեն ինչ")
        lens.z.go(2.0, 3.0, delay=1.0)
        self.play(lens.fence.show(), run_time=0.8)
        self.until_phrase("միաձուլվում է հարթությանը")
        self.play(FadeIn(heads[2]), FadeIn(r1[3], shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(r2[3], shift=UP * 0.08), run_time=0.6)
        self.until_phrase("սխալանքի և հեռավորության")
        g = put(tex(r"\frac{E}{\rho}=\frac{\rho^2}{\rho}=\rho\ \to\ 0", 46), PX + 0.15, -1.75)
        self.play(FadeIn(g, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("ձգտում է զրոյի")
        around = framed(g, 0.16)
        self.allow_overlap(around)
        self.play(Create(around), run_time=0.7)
        self.finish_beat()
        self.leave(self.fn, self.zf, e, *heads, rule, *r1, *r2, g, around, self.half)
        self.leave_items(self.guide, self.p_name, self.red, self.spot, self.p0_name)

    # ================================================================ a surface behind a mask

    def b_predict_ask(self):
        self.beat("predict_ask")
        lens = self.l
        self.until_phrase("ուրիշ մակերևույթ")
        self.dark(seconds=0.5)
        self.show_surface(second)
        lens.mask.grown.set_value(1.0)
        spots = ((1.62, 0.62), (-0.85, 1.6), (-1.62, -0.55), (0.85, -1.6))      # between the two axes as they lie in the lens
        self.asks = [tex("?", 60, MUTED).move_to([HOME["x"] + a, HOME["y"] + b, 0]) for a, b in spots]
        self.play(lens.mask.show(), lens.master.animate.set_value(1.0), *[FadeIn(m) for m in self.asks], run_time=0.6)
        self.until_phrase("Երևում են միայն")
        for deg in (0, 90):
            lens.slit(deg, 1.0)
        self.axis = [lens.seg((0, 0, 0), (FAR * a, FAR * b, 0), INK, 4.6, glow=0.5) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
        self.play(*[m.grow() for m in self.axis], run_time=1.1)
        self.until_phrase("բարձրությունը զրո է")
        z = put(tex(r"f(x;\,0)=0,\qquad f(0;\,y)=0", 40), PX, FN_Y)
        self.axis_names = [lens.tag(tex(s, 32), p, sh) for s, p, sh in (("x", (3.75, 0, 0), (0.12, -0.24)), ("y", (0, 3.75, 0), (0.26, 0.04)))]
        self.play(*self.rows(z), *[m.show() for m in self.axis_names], run_time=0.7)
        self.until_phrase("երկու մասնակի ածանցյալն էլ")
        d = put(tex(r"f'_x(0;\,0)=0,\qquad f'_y(0;\,0)=0", 40), PX, 2.4)
        self.play(*self.rows(d), run_time=0.7)
        self.until_phrase("Ի՞նչ կարելի է եզրակացնել")
        c = self.card = Card(label(W["conclude"], 28), PREDICT, 1.85)
        self.allow_overlap(c.frame)
        self.play(FadeIn(c.frame), FadeIn(c.question), run_time=0.7)
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(c.rows[0], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երկրորդ՝")
        self.play(FadeIn(c.rows[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երրորդ՝")
        self.play(FadeIn(c.rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.pause(CHOOSE)

    def b_predict_answer(self):
        self.beat("predict_answer")
        lens, c = self.l, self.card
        self.until_phrase("Ճիշտ է երրորդը")
        self.play(c.mark(2, True), run_time=0.6)
        self.until_phrase("Թեք հարթությունը")
        lens.a, lens.b = Track(self, 0.12), Track(self, 0.5)
        lens.b.go(0.42, 1.2, delay=0.8)
        lens.a.go(0.34, 1.2, delay=0.8)
        self.play(lens.sheet.grow(), run_time=1.0)
        self.wait(0.8)
        self.play(c.mark(1, False), run_time=0.6)
        self.until_phrase("միակ թեկնածուն")
        lens.a.go(0.0, 1.5)
        lens.b.go(0.0, 1.5)
        zero = put(tex(r"A=0,\ B=0:\qquad Z=0", 40, ORANGE), PX + 0.2, -2.1)
        self.name = lens.tag(label(W["only"], 26, ORANGE), (0, 0, 0), (0.0, 2.75))
        general = put(tex(r"Z=0+A\Delta x+B\Delta y", 40, ORANGE), PX + 0.2, -2.1)
        self.play(FadeIn(general), run_time=0.6)
        self.wait(0.9)
        self.play(FadeOut(general), FadeIn(zero), self.name.show(), run_time=0.7)
        self.until_phrase("մյուս ուղղություններով")
        # a line through the origin turns through all the other directions; the question marks answer when it passes them
        turn = Track(self, 0.0)
        seconds = max(2.4, self._beat_end - self.renderer.time - 0.5)
        turn.go(180.0, seconds)
        way = lambda k: k * FAR * np.array([np.cos(np.radians(turn())), np.sin(np.radians(turn())), 0.0])
        ray_ = lens.seg(lambda: way(-1), lambda: way(1), INK, 4.6, glow=0.9)
        ray_.now()                                                       # it starts on the x-axis, which is bright already
        self.play(*pulse(self.asks[0], self.asks[2], s=1.6), c.mark(0, False), run_time=0.5 * seconds)
        self.play(*pulse(self.asks[1], self.asks[3], s=1.6), run_time=0.5 * seconds)
        self.play(ray_.hide(), run_time=0.3)
        self.finish_beat()
        self.leave(*c.mobs(), zero)

    def b_diagonal_ask(self):
        self.beat("diagonal_ask")
        lens = self.l
        self.until_phrase("Ահա բանաձևը")
        self.fn = self.second_function()
        num, den, bar = self.fraction_pieces(self.fn[1])
        self.play(*self.clear(), FadeIn(self.fn[0]), FadeIn(bar), run_time=0.5)
        self.until_phrase("համարիչը")
        self.play(FadeIn(num), run_time=0.5)
        self.until_phrase("հայտարարը")
        self.play(FadeIn(den), FadeIn(self.fn[2]), run_time=0.6)
        self.remove(num, den, bar, *self.fn)
        self.add(self.fn)
        self.until_phrase("կետ, որի երկու")
        lens.slit(45, 0.9)
        m = MARK
        self.h = Track(self, m)
        P = lambda: np.array([self.h(), self.h(), 0.0])
        self.diag = lens.seg((-FAR / np.sqrt(2), -FAR / np.sqrt(2), 0), (FAR / np.sqrt(2), FAR / np.sqrt(2), 0), INK, 3.2, glow=0.2, alpha=0.8)
        self.legs_ = [lens.seg((0, 0, 0), lambda: P() * [1, 0, 0], INK, 5.0, glow=0.6), lens.seg(lambda: P() * [1, 0, 0], P, INK, 5.0, glow=0.6)]
        self.foot = lens.dot(P, INK, 0.075)
        self.leg_tags = [lens.tag(tex("h", 34), lambda: P() * [0.55, 0, 0], (0.0, -0.24)), lens.tag(tex("h", 34), lambda: P() * [1, 0.5, 0], (0.24, -0.06))]
        way = put(tex(r"x=y=h>0", 42), PX, 1.7)
        self.play(FadeOut(self.asks[0]), FadeOut(self.asks[2]), self.diag.show(), run_time=0.6)
        self.play(*[i.grow() for i in self.legs_], self.foot.show(), *[t.show() for t in self.leg_tags], FadeIn(way, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("Դրա հեռավորությունը")
        self.hyp = lens.seg((0, 0, 0), P, INK, 6.5, glow=0.9)
        rho = put(tex(r"\rho=\sqrt{h^2+h^2}=h\sqrt2", 42), 2.0, 1.7)
        self.play(self.hyp.grow(), FadeIn(rho, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("Որքա՞ն է այնտեղ")
        self.q1 = put(tex_parts([r"f(h;\,h)=", r"\frac{h^2\cdot h}{h^2+h^2}=\ ?"], 42), PX, 0.5)
        self.over = lens.tag(tex("?", 44), P, (0.0, 0.42))
        self.play(FadeIn(self.q1, shift=UP * 0.08), self.over.show(), run_time=0.7)
        self.until_phrase("բարձրության ու հեռավորության")
        self.q2 = put(line(tex_parts([r"\frac{f(h;\,h)}{\rho}", r"\ \to\ 0\ ?"], 42), tex(r"h\to 0^+", 34, MUTED), buff=0.6), PX, -0.85)
        self.play(FadeIn(self.q2, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)
        self.way = VGroup(way, rho)

    @staticmethod
    def fraction_pieces(m):
        """(numerator, denominator, bar) of a one-piece fraction: what stands above and below its bar."""
        parts = list(m)
        bar = max(parts, key=lambda k: k.width / max(k.height, 0.004))
        num = VGroup(*[k for k in parts if k is not bar and k.get_y() > bar.get_y() + 0.05])
        den = VGroup(*[k for k in parts if k is not bar and k not in num])
        return num, den, bar

    def b_diagonal_answer(self):
        self.beat("diagonal_answer")
        lens = self.l
        P = lambda: (self.h(), self.h())
        self.until_phrase("Չի ձգտում")
        no = cross_mark(0.17).next_to(self.q2[0][1], RIGHT, buff=0.18)
        self.play(FadeIn(no, scale=1.4), FadeOut(self.q2[1]), run_time=0.6)
        self.until_phrase("հաշի կեսն է")
        a1 = put(tex_parts([r"f(h;\,h)=", r"\frac{h^3}{2h^2}=\frac h2"], 42), PX, 0.5)
        self.red = lens.post(P)
        self.lift = lens.seg((0, 0, 0), lambda: lens.S(*P()), INK, 3.0, glow=0.3)
        self.play(FadeOut(self.q1), FadeIn(a1), self.over.hide(), self.red.grow(), run_time=0.8)
        self.play(self.lift.grow(), run_time=0.5)
        self.until_phrase("մոտ երեսունհինգ")
        a2 = put(tex_parts([r"\frac{f(h;\,h)}{\rho}", r"=\frac{h/2}{h\sqrt2}=", RATIO, r"\approx 0{,}354"], 42), PX, -0.75)
        self.play(FadeOut(self.q2[0]), FadeOut(no), FadeIn(a2), run_time=0.7)
        self.until_phrase("որքան էլ փոքր")
        rows = []
        for i, (a, b) in enumerate((("2", "1"), ("0{,}2", "0{,}1"), ("0{,}02", "0{,}01"))):
            r = VGroup(put(tex(f"h={a}", 36), PX, 0), put(tex(rf"f(h;\,h)={b}", 36), 0.9, 0), put(tex(r"f(h;\,h)/\rho\approx 0{,}354", 36), 3.9, 0)).shift(DOWN * (1.62 + 0.48 * i))
            r[2].set_color(RED)
            rows.append(r)
        self.ghosts = [lens.post(k, k, RED, 4.5, glow=0.2) for k in (2.0, 1.5, 1.05, 0.65, 0.35)]
        self.full = lens.seg((0, 0, 0), lambda: lens.S(MARK, MARK), INK, 3.0, glow=0.3)
        self.ghosts[0].op.set_value(0.6)
        self.full.op.set_value(1.0)
        self.h.go(MARK / 10, 2.6)
        self.play(FadeIn(rows[0], shift=UP * 0.08), *[t.hide() for t in self.leg_tags], run_time=0.5)
        for g in self.ghosts[1:]:
            self.play(g.to(0.6), run_time=0.4)
        self.play(FadeIn(rows[1], shift=UP * 0.08), run_time=0.5)
        self.h.go(MARK / 100, 1.0)
        self.play(FadeIn(rows[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("սխալանքը հենց այս")
        e = put(tex(r"E=f(h;\,h)-0=f(h;\,h)", 40, RED), 2.9, 0.5, 3.9)
        self.h.go(MARK, 1.6)
        self.play(FadeIn(e, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("նույն արագությամբ")
        self.play(*pulse(*[r[2] for r in rows], s=1.1), run_time=1.0)
        self.finish_beat()
        self.leave(self.way, a1, a2, e, *rows)

    def b_microscope(self):
        self.beat("microscope")
        lens = self.l
        self.until_phrase("Բացենք մակերևույթը")
        lens.unfold = Track(self, 0.0)
        lens.net.op.set_value(1.0)
        lens.unfold.go(1.0, 1.9, delay=0.2)
        self.play(*self.clear(), *[FadeOut(self.asks[i]) for i in (1, 3)], lens.mask.hide(), *[i.hide() for i in (*self.legs_, self.lift, self.full, *self.ghosts)], run_time=0.8)
        for i in (0, 2):
            self.remove(self.asks[i])
        self.slits_done()
        big = self.big_zoom
        here = LiveText(lambda: two_digits(MARK * lens.s()), PX, -0.1, lead="h=", size=42)
        self.add(big, here)
        share = put(self.way_ratio(46, about=True), PX, -0.95)
        self.play(big.show(), here.show(), FadeIn(share), run_time=0.7)
        self.until_phrase("նույն մանրադիտակի")
        # 10 and 100 at their words; the last factor of ten runs on under "the numbers change" and rests at "but the picture does not"
        self.legs(lens.z, (1, self.cue("Տասն անգամ", lead=-0.5)), (2, self.cue("Հարյուր անգամ", lead=-0.7)), (3, self.cue("իսկ պատկերը՝ ոչ", lead=0.1)))
        self.play(lens.fence.show(), run_time=0.8)
        self.until_phrase("բարձրությունը փոքրանում է")
        why = put(tex(r"f(tx;\,ty)=t\cdot f(x;\,y),\quad t>0", 42), PX, -1.95)
        self.play(FadeIn(why, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Հարթություն չի ստացվում")
        lens.view.fly(2.3, **VIEWS["S"])
        self.play(self.name.hide(), *[m.hide() for m in self.axis_names], run_time=0.5)
        self.until_phrase("խոսում էին միայն երկու")
        bright = [lens.seg((-FAR * a, -FAR * b, 0), (FAR * a, FAR * b, 0), INK, 7.0, glow=1.5) for a, b in ((1, 0), (0, 1))]
        self.play(lens.fence.to(0.45), lens.net.to(0.7), *[b.show() for b in bright], run_time=0.8)
        self.finish_beat()
        self.wait(1.0)
        self.leave(share, why, self.fn)
        self.live = [big, here]
        self.leave_items(*bright, *self.axis, self.diag, self.foot, self.hyp, self.red)

    def slits_done(self):
        self.l.slits = []

    # ================================================================ what differentiable means

    def b_definition(self):
        self.beat("definition")
        lens = self.l
        self.dark(*[m.hide() for m in self.live], seconds=0.4)
        self.show_surface(bowl)
        self.pu, self.pv = Track(self, ANY[0]), Track(self, ANY[1])
        at = lambda: (self.pu(), self.pv())
        foot = lambda: np.array([*at(), 0.0])
        lens.net.now(0.8), lens.sheet.now(0.8), lens.level.now(), lens.axes.now(0.7)
        self.rho = lens.seg((0, 0, 0), foot, INK, 6.0, glow=0.7).now()
        self.base = lens.dot(foot, INK, 0.06).now()
        self.tip = lens.dot(lambda: lens.S(*at()), INK, 0.075).now()
        rho_tag = self.rho_tag = lens.tag(tex(r"\rho", 38), lambda: foot() * 0.55, (0.1, -0.26))
        p_tag = lens.tag(tex("P", 34), lambda: lens.S(*at()), (0.05, 0.3))
        self.p0_name = lens.tag(tex("P_0", 34), (0, 0, 0), (-0.32, -0.2))
        half = self.half = self.note_half()
        for m in (rho_tag, p_tag, self.p0_name):
            m.op.set_value(1.0)
        rows = [put(words(r, 26), PX, y) for r, y in zip(W["diff"], (3.2, 2.7, 2.2))]
        self.back(FadeIn(half), *[FadeIn(r) for r in rows], seconds=0.6)
        self.leave(*rows)
        f = self.inc_f = put(coloured([(r"\Delta z", INK), ("=", INK), (r"A\cdot\Delta x", ORANGE), ("+", INK), (r"B\cdot\Delta y", ORANGE), ("+", INK), ("E", RED)], 60), PX + 0.1, 1.4)
        self.until_phrase("աճը կազմված է")
        full = put(tex(r"\Delta z=f(x_0+\Delta x;\ y_0+\Delta y)-f(x_0;\ y_0)", 34, MUTED), PX + 0.1, 0.68)
        side = lens.bracket(foot, lambda: lens.S(*at()), side=-0.24)
        dz = lens.tag(tex(r"\Delta z", 34), lambda: (foot() + lens.S(*at())) / 2, (-0.6, 0.0))
        self.play(FadeIn(f[:2]), *self.rows(full), side.grow(), dz.show(), run_time=0.8)
        self.until_phrase("ինչ-որ թիվ անգամ իքսի")
        mid = lambda: np.array([*at(), lens.a() * self.pu()])
        self.part_a = lens.seg(foot, mid, ORANGE, 8.0, glow=0.5, cap=BUTT)
        self.part_b = lens.seg(mid, lambda: lens.Z(*at()), ORANGE, 8.0, glow=0.5, cap=BUTT)
        joint = lens.dot(mid, ORANGE, 0.07, glow=0.3)
        ta = lens.tag(tex(r"A\cdot\Delta x", 32, ORANGE), lambda: (foot() + mid()) / 2, (0.62, 0.0))
        self.tb = lens.tag(tex(r"B\cdot\Delta y", 32, ORANGE), lambda: (mid() + lens.Z(*at())) / 2, (0.62, 0.0))
        self.play(FadeIn(f[2]), self.part_a.grow(), ta.show(), run_time=0.8)
        self.until_phrase("ինչ-որ թիվ անգամ իգրեկի")
        self.play(FadeIn(f[3]), FadeIn(f[4]), joint.show(), self.part_b.grow(), self.tb.show(), run_time=0.8)
        self.until_phrase("սխալանք, որը")
        self.red = lens.post(at)
        te = lens.tag(tex("E", 34, RED), lambda: (lens.Z(*at()) + lens.S(*at())) / 2, (0.3, 0.0))
        self.play(FadeIn(f[5]), FadeIn(f[6]), self.red.grow(), te.show(), p_tag.hide(), run_time=0.8)
        self.add(f)
        self.until_phrase("նույնիսկ հեռավորության")
        lim = self.lim = put(line(tex(r"\frac{E}{\rho}\ \to\ 0", 50), words(W["when"], 28), buff=0.35), PX + 0.25, -0.38)
        around = self.around = framed(lim, 0.16)
        self.allow_overlap(around)
        dist = put(tex(r"\rho=\sqrt{\Delta x^2+\Delta y^2}", 36, MUTED), 3.7, -0.38)
        size = float(np.hypot(*ANY))
        live = LiveText(lambda: two_digits(size * lens.s()), 0.12, -1.95, size=46, color=RED)
        lead = put(tex(r"\frac{E}{\rho}\approx", 46, RED), PX + 0.1, -1.95)
        self.add(live)
        lens.z.go(1.0, max(3.0, self._beat_end - self.renderer.time - 1.2), delay=0.5)
        self.play(FadeIn(lim), Create(around), FadeIn(dist), run_time=0.7)
        self.play(FadeIn(lead), live.show(), te.hide(), run_time=0.5)
        self.until_phrase("ինչպես էլ մոտենանք")
        bound = put(tex(r"E=\rho^2:\quad \frac{E}{\rho}=\rho\ \to\ 0", 42), 2.6, -1.95, 4.2)
        self.play(lens.fence.show(), FadeIn(bound, shift=UP * 0.08), run_time=0.8)
        self.finish_beat()
        self.leave(dist, lead, bound)
        self.live = [live]
        self.leave_items(side, dz, joint, ta, self.tb, te)

    def b_tangent(self):
        self.beat("tangent")
        lens, f = self.l, self.inc_f
        self.until_phrase("Առանցքի ուղղությամբ")
        self.pv.go(0.0, 1.6, delay=0.3)
        self.pu.go(1.9, 1.6, delay=0.3)
        self.play(*self.clear(), *[m.hide() for m in self.live], FadeOut(self.around), FadeOut(self.lim), lens.fence.hide(), f.animate.scale(0.8).move_to([PX + 0.4 * f.width, 3.05, 0]), run_time=0.8)
        y = (2.2, 1.35, 0.45, -0.4, -1.4, -2.42)
        self.until_phrase("աճերից մեկը զրո է")
        r1 = put(tex(r"\Delta y=0,\ \Delta x\neq 0:\quad \rho=|\Delta x|", 38), PX, y[0])
        self.play(*self.rows(r1), run_time=0.6)
        r2 = put(line(coloured([(r"\frac{\Delta z}{\Delta x}=", INK), ("A", ORANGE), ("+", INK), (r"\frac{E}{\Delta x}", RED)], 38), tex(r"\left|\frac{E}{\Delta x}\right|=\frac{|E|}{\rho}\to 0", 38), buff=0.7), PX, y[1])
        self.play(*self.rows(r2), run_time=0.7)
        self.until_phrase("հենց մասնակի ածանցյալներն")
        r3 = put(tex(r"A=f'_x(P_0),\qquad B=f'_y(P_0)", 42, ORANGE), PX, y[2])
        self.play(*self.rows(r3), run_time=0.7)
        self.until_phrase("Թեկնածուն կոչվում է")
        r4 = put(line(tex(r"Z=z_0+A\,\Delta x+B\,\Delta y", 42, ORANGE), label(W["only"], 26, ORANGE), buff=0.45), PX, y[3])
        self.play(*self.rows(r4), *[i.hide() for i in (self.part_a, self.part_b, self.red, self.rho, self.base, self.tip)], self.rho_tag.hide(), lens.level.hide(), lens.axes.hide(), lens.sheet.show(), run_time=0.8)
        self.until_phrase("միայն եթե անցնում է")
        test = tex(r"\frac{|z-Z|}{\rho}\to 0", 42)
        ring = framed(test, 0.13)
        self.allow_overlap(ring)
        r5 = put(line(VGroup(ring, test), tex(r"\Longleftrightarrow", 42), label(W["tangent"], 28, ORANGE), buff=0.35), PX, y[4])
        self.play(*self.rows(r5), run_time=0.8)
        self.until_phrase("Երկրորդ մակերևույթի")
        r6 = put(line(tex(r"x^2y/(x^2+y^2)", 36), self.way_ratio(34), cross_mark(0.15), buff=0.4), PX, y[5])
        self.play(*self.rows(r6), run_time=0.7)
        self.finish_beat()
        self.leave(f, self.half)

    # ================================================================ the friend's claim

    def b_claim(self):
        self.beat("claim")
        lens = self.l
        self.until_phrase("Ընկերս պնդում է")
        self.dark(seconds=0.5)
        self.p0_name.op.set_value(0.0)
        self.show_surface(second)
        for i in (lens.net, lens.axes):
            i.now()
        ys = (3.0, 2.4, 1.2)
        rows = self.claim_rows = [put(words(r, 26), PX + 0.1, y, 7.0) for r, y in zip(W["claim"], ys)]
        self.back(seconds=0.4)
        self.until_phrase("եթե ֆունկցիան կետում")
        lens.flash((0, 0, 0), size=0.6)
        self.play(FadeIn(rows[0]), run_time=0.6)
        self.until_phrase("մասնակի ածանցյալները գոյություն")
        axes = self.two_axes()
        self.play(FadeIn(rows[1]), *[m.show() for m in axes], run_time=0.6)
        self.until_phrase("ապա այն դիֆերենցելի")
        self.play(FadeIn(rows[2]), *[m.hide() for m in axes], lens.sheet.grow(), run_time=1.0)
        self.until_phrase("Բայց երկրորդ ֆունկցիան")
        fn = self.fn = self.second_function(-0.15, 38)
        self.play(FadeIn(fn, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("սկզբնակետում անընդհատ է")
        lens.flash((0, 0, 0), size=0.6)
        mark = lambda m, i: m.move_to([6.5, ys[i], 0])
        c1, c2, c3 = mark(check_mark(44), 0), mark(check_mark(44), 1), mark(cross_mark(0.17), 2)
        bound = put(tex(r"|f(x;\,y)|=|y|\cdot\frac{x^2}{x^2+y^2}\le|y|\to 0=f(0;\,0)", 38), PX, -1.25)
        self.play(FadeIn(c1, scale=1.4), *self.rows(bound), run_time=0.7)
        self.until_phrase("մասնակի ածանցյալներ ունի")
        der = put(tex(r"f'_x(0;\,0)=0,\qquad f'_y(0;\,0)=0", 38), PX, -2.2)
        self.play(FadeIn(c2, scale=1.4), *self.rows(der), *[m.to(1.0, rate_func=there_and_back) for m in axes], run_time=1.0)
        self.until_phrase("դիֆերենցելի չէ")
        self.red = lens.post(MARK, MARK)
        self.play(FadeIn(c3, scale=1.4), lens.fence.to(0.8), run_time=0.7)
        self.until_phrase("Ի՞նչն է պակասում")
        self.hole = put(words(W["gap"], 28), PX + 0.25, 1.8)
        slot = self.slot = box(6.9, 0.54, MUTED).move_to([PX + 3.45, 1.8, 0])
        self.allow_overlap(slot)
        self.play(FadeIn(self.hole), Create(slot), run_time=0.7)
        self.finish_beat()
        self.leave(c1, c2, c3, fn)

    def b_partial_ask(self):
        self.beat("partial_ask")
        lens = self.l
        self.until_phrase("ըստ իքսի ածանցյալին")
        card = [*self.claim_rows, self.hole, self.slot]
        self.play(*self.clear(), *[FadeOut(m) for m in card], lens.fence.hide(), run_time=0.6)
        fn = self.fn = self.second_function(2.95, 36)
        self.play(*self.rows(fn), run_time=0.6)
        self.until_phrase("Սկզբնակետում այն զրո է")
        a = self.at0 = put(tex(r"f'_x(0;\,0)=0", 44), PX, 1.95)
        self.play(FadeIn(a, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("այս կոտորակը")
        b = self.frac = put(line(tex(r"f'_x=\frac{2xy^3}{(x^2+y^2)^2}", 46), tex(r"(x;\,y)\neq(0;\,0)", 36, MUTED), buff=0.6), PX, 0.95)
        self.play(FadeIn(b, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("նույն ուղղի վրա")
        k = FAR / np.sqrt(2)
        self.diag = lens.seg((-k, -k, 0), (k, k, 0), INK, 5.0, glow=0.8)
        self.diag_tag = lens.tag(tex("y=x", 34), (-k, -k, 0), (0.42, 0.34))
        c = self.q1 = put(line(tex_parts([r"f'_x(h;\,h)=", r"\ ?"], 46), tex(r"h\neq 0", 36, MUTED), buff=0.6), PX, -0.2)
        self.play(self.diag.grow(), self.diag_tag.show(), lens.net.to(0.5), FadeIn(c, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("Ի՞նչ խնդիր ունի")
        d = self.q2 = put(words(W["problem"], 30), PX, -1.15)
        self.play(FadeIn(d, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.pause(COMPUTE)

    def b_partial_answer(self):
        self.beat("partial_answer")
        lens = self.l
        self.until_phrase("այն մեկ երկրորդ է")
        c = put(tex_parts([r"f'_x(h;\,h)=", r"\frac{2h^4}{4h^4}=\frac12"], 46), PX, -0.2)
        self.play(FadeOut(self.q1), FadeIn(c), run_time=0.6)
        spots, tags = [], []
        for h in (2.0, 1.25, 0.6):
            spots.append(lens.dot((h, h, 0), INK, 0.07))
            tags.append(lens.tag(tex(r"\tfrac12", 38), (h, h, 0), (0.06, -0.36)))
        for s, t in zip(spots, tags):
            self.play(s.show(), t.show(), run_time=0.45)
        self.until_phrase("հենց սկզբնակետում")
        lens.flash((0, 0, 0), size=0.6)
        zero = lens.tag(tex("0", 40), (0, 0, 0), (-0.22, 0.26))
        self.play(zero.show(), *pulse(self.at0, s=1.1), run_time=0.9)
        self.until_phrase("անընդհատ չէ")
        ne = put(tex(r"\frac12\ \neq\ 0=f'_x(0;\,0)", 44), PX, -1.25)
        no = put(words(W["broken"], 28), PX, -2.15)
        self.play(FadeOut(self.q2), FadeIn(ne), run_time=0.6)
        self.play(FadeIn(no, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Հենց այս պայմանն")
        card = [*self.claim_rows, self.slot]
        fill = put(words(W["missing"], 26), PX + 0.25, 1.8, 6.6)
        self.play(*self.clear(self.at0, self.frac, c), *[FadeIn(m) for m in card], run_time=0.6)
        self.play(FadeIn(fill, shift=LEFT * 0.2), run_time=0.7)
        self.finish_beat()
        self.leave(ne, no, *card, fill)
        self.leave_items(*spots, *tags, zero, self.diag, self.diag_tag)

    def b_theorem(self):
        self.beat("theorem")
        lens = self.l
        self.until_phrase("Ահա թեորեմը")
        frame = box(PW + 0.2, 4.15).move_to([PX + PW / 2, 1.35, 0])
        self.allow_overlap(frame)
        head = put(label(W["theorem"], 30), PX + 0.2, 3.0)
        self.play(*self.clear(), lens.net.show(), run_time=0.4)
        self.play(FadeIn(frame), FadeIn(head), run_time=0.5)
        rows = [put(rows_of(r, 28), PX + 0.2, y, PW - 0.4) for r, y in zip(W["th"], (2.17, 1.42, -0.3))]
        self.until_phrase("գոյություն ունեն կետի շրջակայքում")
        near = lens.patch(1.7)
        self.play(FadeIn(rows[0], shift=UP * 0.08), near.grow(), run_time=0.9)
        self.until_phrase("կետում անընդհատ են")
        lens.flash((0, 0, 0), size=0.6)
        self.play(FadeIn(rows[1], shift=UP * 0.08), near.hide(), run_time=0.7)
        self.until_phrase("ֆունկցիան այնտեղ")
        down = Arrow([1.6, 1.05, 0], [1.6, 0.02, 0], color=INK, stroke_width=7, buff=0, max_tip_length_to_length_ratio=0.28)
        self.play(FadeIn(down, shift=DOWN * 0.1), FadeIn(rows[2], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Պայմանը բավարար է")
        self.play(*self.lamp(rows[0], rows[1]), run_time=0.4)
        self.play(*pulse(down, s=1.25), *self.lamp(rows[2]), run_time=0.8)
        self.until_phrase("բայց ոչ անհրաժեշտ")
        up = Arrow([3.4, 0.02, 0], [3.4, 1.05, 0], color=MUTED, stroke_width=7, buff=0, max_tip_length_to_length_ratio=0.28)
        x = cross_mark(0.2).move_to([3.4, 0.5, 0])
        self.allow_overlap(x)
        self.play(FadeIn(up, shift=UP * 0.1), *self.lamp_off(), run_time=0.5)
        self.play(FadeIn(x, scale=1.4), run_time=0.5)
        self.until_phrase("եթե այն խախտվում")                           # the condition goes out for a moment, and with it its arrow
        self.play(*[m.animate(rate_func=there_and_back_with_pause).fade(0.75) for m in (rows[0], rows[1], down)], run_time=max(1.2, self.cue("վերադառնում ենք") + 0.3))
        back = put(line(label(W["back"], 27), tex(r"\frac{E}{\rho}\to 0\ ?", 42), buff=0.35), PX + 0.2, -1.5, PW - 0.5)
        self.play(FadeIn(back, shift=UP * 0.08), *self.lamp(back), run_time=0.7)
        self.finish_beat()
        self.leave(frame, head, *rows, down, up, x, back)

    def b_steps(self):
        self.beat("steps")
        lens = self.l
        self.until_phrase("ստուգումը երեք քայլ")
        self.play(*self.clear(), *self.lamp_off(), run_time=0.4)
        head = self.head = put(label(W["check"], 30), PX, 3.22)
        ys = (2.55, 1.35, 0.5)
        nums = [put(tex(f"{i}.", 40), PX, y) for i, y in zip((1, 2, 3), ys)]
        self.play(FadeIn(head), *[FadeIn(m) for m in nums], run_time=0.6)
        x = PX + 0.5
        self.until_phrase("Առաջին՝")
        a = put(line(tex(r"f'_x(P_0),\ f'_y(P_0)", 40), label(W["s1"], 24, MUTED), buff=0.35), x, ys[0], PW - 0.5)
        a2 = put(label(W["s1b"], 23, MUTED), x, ys[0] - 0.5, PW - 0.5)
        self.play(FadeIn(a, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(a2), run_time=0.5)
        self.until_phrase("Երկրորդ՝")
        b = put(tex(r"Z=z_0+f'_x(P_0)\,\Delta x+f'_y(P_0)\,\Delta y", 40, ORANGE), x, ys[1], PW - 0.5)
        self.play(FadeIn(b, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Երրորդ՝")
        c = put(line(tex(r"\frac{E}{\rho}\to 0\ ?", 42), label(W["s3"], 24, MUTED), buff=0.4), x, ys[2], PW - 0.5)
        self.play(FadeIn(c, shift=UP * 0.08), run_time=0.7)
        h = Track(self, MARK)
        self.diag = lens.seg((0, 0, 0), lambda: (h(), h(), 0.0), INK, 6.0, glow=0.8)
        self.red = lens.post(lambda: (h(), h()))
        self.until_phrase("սխալանքը բաժանում")
        self.play(self.red.grow(), run_time=0.7)
        self.until_phrase("հեռավորության վրա")
        self.play(self.diag.grow(), run_time=0.7)
        self.until_phrase("«Ոչ» ասելու համար")
        n = put(label(W["no"], 26), x, -0.32, PW - 0.5)
        n2 = put(self.way_ratio(34), x + 0.55, -0.98)
        self.play(FadeIn(n, shift=UP * 0.08), FadeIn(n2), run_time=0.7)
        self.until_phrase("մեկ ճանապարհ")                                # the point walks in on its one way; error and distance keep their ratio
        way = lens.seg((0, 0, 0), (MARK, MARK, 0), MUTED, 3.0, dashes=12)
        way.now()
        h.go(0.5, max(1.8, self.cue("զրոյի չի ձգտում")))
        self.until_phrase("զրոյի չի ձգտում")
        self.play(*self.lamp(n2), run_time=0.5)
        self.until_phrase("«Այո» ասելու համար")
        q = put(label(W["yes"], 26), x, -1.68, PW - 0.5)
        q2 = put(tex(r"\frac{E}{\rho}=\rho\to 0", 34, RED), x + 0.55, -2.32)
        self.play(FadeIn(q, shift=UP * 0.08), FadeIn(q2), *self.lamp_off(), run_time=0.8)
        self.until_phrase("միանգամից բոլոր")                             # not one way: all the near points
        h.go(MARK, 1.3)
        near = lens.patch(MARK * np.sqrt(2))
        self.play(near.grow(), way.hide(), run_time=1.3)
        self.finish_beat()
        self.leave(head, *nums, a, a2, b, c, n, n2, q, q2)
        self.leave_items(self.diag, self.red, near)

    # ================================================================ the student's turn

    def b_task_ask(self):
        self.beat("task_ask")
        lens = self.l
        self.until_phrase("ձեր հերթն է")
        self.dark(seconds=0.4)
        self.show_surface(third)
        lens.axes.now()
        head = self.head = put(label(W["your_turn"], 32), PX, 3.15)
        self.back(FadeIn(head), seconds=0.5)
        self.until_phrase("գրեթե նույնն է")
        f = self.pf = put(tex_parts([r"p(x;\,y)=", r"\frac{x^2y^2}{x^2+y^2}", r"=y^2\cdot", r"\frac{x^2}{x^2+y^2}", r"\qquad p(0;\,0)=0"], 42), PX, 2.1)
        num, den, bar = self.fraction_pieces(f[1])
        self.play(FadeIn(f[0]), FadeIn(bar), FadeIn(den), run_time=0.6)
        self.until_phrase("համարիչը իքս քառակուսի")
        self.play(FadeIn(num, shift=UP * 0.08), run_time=0.5)
        self.play(FadeIn(f[2]), FadeIn(f[3]), run_time=0.6)
        self.until_phrase("Սկզբնակետում արժեքը")
        self.play(FadeIn(f[4]), run_time=0.5)
        self.remove(num, den, bar, *f)
        self.add(f)
        ys = self.ty = (0.85, 0.1, -0.7)
        n = [put(tex(f"{i}.", 40), PX, y) for i, y in zip((1, 2, 3), ys)]
        t1 = VGroup(label(W["t1"], 27), tex_parts(["Z=", r"\ ?"], 44, ORANGE)).arrange(RIGHT, buff=0.3)
        t2 = VGroup(label(W["t2"], 27), tex_parts([r"0\le p\le", r"\ ?"], 44)).arrange(RIGHT, buff=0.3)
        t3 = fit(label(W["t3"], 27), 6.6)
        self.tn, self.ts = n, [put(m, PX + 0.5, y, PW - 0.5) for m, y in zip((t1, t2, t3), ys)]
        self.until_phrase("Գտեք թեկնածուն")
        self.play(FadeIn(n[0]), FadeIn(t1, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("գնահատեք բարձրությունը")
        self.play(FadeIn(n[1]), FadeIn(t2, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("ունի՞ այս մակերևույթը")
        self.small = put(tex(r"\rho=\sqrt{x^2+y^2},\qquad E/\rho\to 0\ ?", 36, MUTED), PX + 0.5, -1.38)
        self.play(FadeIn(n[2]), FadeIn(t3, shift=UP * 0.08), FadeIn(self.small), run_time=0.7)
        self.until_phrase("Դադար տվեք")
        self.pause(SOLVE)

    def b_task_answer(self):
        self.beat("task_answer")
        lens, (t1, t2, t3) = self.l, self.ts
        self.until_phrase("Այո՝ հորիզոնական")
        ok = check_mark(46).next_to(t3, RIGHT, buff=0.3)
        self.play(FadeIn(ok, scale=1.4), lens.net.show(), lens.sheet.show(), run_time=0.8)
        self.until_phrase("Առանցքների վրա")
        z = tex_parts(["Z=", "0"], 44, ORANGE).move_to(t1[1], aligned_edge=LEFT)
        ax = put(tex(r"p(x;\,0)=p(0;\,y)=0", 36, MUTED), t1.get_right()[0] + 0.7, self.ty[0], 3.0)
        axes = self.two_axes()
        self.play(FadeIn(ax), *[m.grow() for m in axes], run_time=0.9)
        self.until_phrase("թեկնածուն նույնն է")
        q1, q2 = t1[1][1], t2[1][1]
        self.play(FadeOut(q1), FadeIn(z[1], scale=1.3), *self.lamp(t1[0], t1[1][0], z[1]), run_time=0.7)
        t1[1].remove(q1)
        self.until_phrase("Կոտորակը մեկից մեծ չէ")
        fr = self.pf[3]
        ring = framed(fr, 0.09)
        self.allow_overlap(ring)
        le = tex(r"\le 1", 34).next_to(ring, UP, buff=0.08)
        self.play(Create(ring), FadeIn(le), *self.lamp_off(), *[m.hide() for m in axes], run_time=0.7)
        k = 1.7                                                          # one place: its height, then its distance
        self.until_phrase("ուստի բարձրությունը")
        height, far = lens.post(k, k), lens.seg((0, 0, 0), (k, k, 0), INK, 6.0, glow=0.8)
        self.play(height.grow(), run_time=0.7)
        self.until_phrase("մեծ չէ իգրեկի քառակուսուց")
        c = tex_parts([r"0\le p\le", "y^2", r"\le\rho^2"], 44).move_to(t2[1], aligned_edge=LEFT)
        self.play(FadeOut(q2), FadeIn(c[1], scale=1.3), *pulse(self.pf[2], s=1.3), run_time=0.8)
        t2[1].remove(q2)
        self.until_phrase("հեռավորության քառակուսուց")
        self.play(FadeIn(c[2], shift=LEFT * 0.1), far.grow(), run_time=0.7)
        self.until_phrase("Բաժանենք հեռավորության")
        r = put(tex_parts([r"0\le\frac{E}{\rho}\le\frac{\rho^2}{\rho}=\rho", r"\ \to\ 0"], 46), PX + 0.5, -1.75)
        self.play(FadeOut(self.small), FadeIn(r[0], shift=UP * 0.08), lens.fence.show(), run_time=0.8)
        lens.z.go(2.0, 4.6, delay=0.4)
        self.until_phrase("ձգտում է զրոյի")
        name = lens.tag(label(W["tangent"], 26, ORANGE), (0, 0, 0), (0.0, 2.75))
        self.play(FadeIn(r[1]), name.show(), run_time=0.7)
        self.finish_beat()
        self.wait(1.0)
        self.leave(self.head, self.pf, *self.tn, *self.ts, z[1], ok, ax, ring, le, c[1], c[2], r)
        self.leave_items(name, height, far)

    # ================================================================ takeaway, the open question

    def card_rows(self, x, ys, size, math, width):
        """The four lines of the takeaway card."""
        a = line(label(W["c1"], size), tex(r"Z=z_0+f'_x(P_0)\,\Delta x+f'_y(P_0)\,\Delta y", math, ORANGE), buff=0.25)
        b = line(label(W["c2"], size), tex(r"\frac{E}{\rho}\xrightarrow[\rho\to 0]{}0", math, RED), tex(r"(E=z-Z)", 0.85 * math, MUTED), buff=0.25)
        c = rows_of(W["c3"], size, buff=0.12)
        d = line(label(W["c4"], size), tex(r"\frac{x^2y}{x^2+y^2}", math), buff=0.3)
        return [put(m, x, y, width) for m, y in zip((a, b, c, d), ys)]

    def b_takeaway(self):
        self.beat("takeaway")
        lens = self.l
        frame = box(13.0, 6.2, MUTED).move_to([0, 0.35, 0])
        self.allow_overlap(frame)
        top = put(words(W["c0"], 25, MUTED), -6.2, 3.0, 12.4)
        rows = self.card_rows(-6.2, (2.05, 0.95, -0.35, -1.85), 29, 42, 12.3)
        self.play(*self.clear(), *[FadeOut(m) for m in self.scale_], lens.master.animate.set_value(0.0), lens.glass.hide(), FadeIn(frame), FadeIn(top), run_time=0.6)
        self.until_phrase("Մասնակի ածանցյալներից ստանում")
        self.play(FadeIn(rows[0], shift=UP * 0.08), *self.lamp(rows[0]), run_time=0.7)
        self.until_phrase("Այն շոշափող հարթություն է")
        self.play(FadeIn(rows[1], shift=UP * 0.08), *self.lamp(rows[1][0]), run_time=0.7)
        self.until_phrase("ձգտում է զրոյի")
        ring = framed(rows[1][1], 0.12, RED)
        self.allow_overlap(ring)
        self.play(Create(ring), *self.lamp(rows[1][1], pad=0.06), run_time=0.7)
        self.until_phrase("Բավական է, որ")
        self.play(FadeIn(rows[2], shift=UP * 0.08), *self.lamp(rows[2][0]), run_time=0.7)
        self.until_phrase("կետի շրջակայքում")
        self.play(*self.lamp(rows[2][1]), run_time=0.6)
        self.until_phrase("կետում անընդհատ լինեն")
        self.play(FadeIn(rows[3], shift=UP * 0.08), run_time=0.7)
        self.finish_beat()
        self.play(*self.lamp_off(), run_time=0.4)
        self.wait(0.6)
        self.big = [frame, top, *rows, ring]

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        # the takeaway stays, small, at the left: words of size 22
        x0, x1 = -6.9, -0.1
        frame = box(x1 - x0, 6.2, MUTED).move_to([(x0 + x1) / 2, 0.35, 0])
        self.allow_overlap(frame)
        x, w = x0 + 0.2, x1 - x0 - 0.4
        s = SMALL
        rows = [VGroup(label(W["c1"], s), tex(r"Z=z_0+f'_x(P_0)\,\Delta x+f'_y(P_0)\,\Delta y", 33, ORANGE)).arrange(DOWN, buff=0.16, aligned_edge=LEFT),
                VGroup(label(W["c2"], s), line(tex(r"\frac{E}{\rho}\xrightarrow[\rho\to 0]{}0", 34, RED), tex(r"(E=z-Z)", 31, MUTED), buff=0.35)).arrange(DOWN, buff=0.12, aligned_edge=LEFT),
                rows_of(("Բավական է՝ մասնակի ածանցյալները", "գոյություն ունեն $P_0$ կետի շրջակայքում", "և անընդհատ են $P_0$ կետում"), s, buff=0.1),
                VGroup(label(W["c4"], s), tex(r"x^2y/(x^2+y^2)", 33)).arrange(DOWN, buff=0.14, aligned_edge=LEFT)]
        gap, y = (5.8 - sum(m.height for m in rows)) / 3, 3.25                # equal room between the four lines
        for m in rows:
            assert m.width <= w, "the small card would shrink its words"
            put(m, x, y - m.height / 2, w)
            y -= m.height + gap
        small = [frame, *rows]
        x = 0.3
        home = put(label(W["home"], 29), x, 3.05, 6.5)
        self.play(*[FadeOut(m) for m in self.big], run_time=0.5)
        self.play(*[FadeIn(m) for m in small], FadeIn(home), run_time=0.7)
        self.until_phrase("պատասխանը գրեք")
        say = put(label(W["comments"], SMALL, MUTED), x, -2.3, 6.5)
        self.play(FadeIn(say), *self.lamp(say), run_time=0.6)
        q = put(tex_parts([r"q(x;\,y)=", r"\frac{x^3y}{x^4+y^2}", r",\quad q(0;\,0)=0"], 42), x, 1.95, 6.5)
        num, den, bar = self.fraction_pieces(q[1])
        self.until_phrase("Համարիչը")
        self.play(FadeIn(q[0]), FadeIn(bar), FadeIn(num), *self.lamp(num, pad=0.09), run_time=0.7)
        self.until_phrase("հայտարարը")
        self.play(FadeIn(den), *self.lamp(den, pad=0.09), run_time=0.6)
        self.until_phrase("սկզբնակետում արժեքը")
        self.play(FadeIn(q[2]), *self.lamp(q[2][1:]), run_time=0.6)
        self.remove(num, den, bar, *q)
        self.add(q)
        self.until_phrase("Սկզբնակետով անցնող ցանկացած")
        sl = put(rows_of((W["lines"], W["slope0"]), 26), x, 0.75, 6.5)
        self.play(FadeIn(sl[0], shift=UP * 0.08), *self.lamp(sl[0]), run_time=0.7)
        self.until_phrase("թեքությունն այդ կետում")
        self.play(FadeIn(sl[1], shift=UP * 0.08), *self.lamp(sl[1]), run_time=0.7)
        self.until_phrase("Արդյո՞ք հորիզոնական")
        ask = put(rows_of(W["ask"], 28), x + 0.18, -0.6, 6.2)
        around = framed(ask, 0.18)
        self.allow_overlap(around)
        why = put(label(W["justify"], 26), x, -1.7, 6.5)
        self.play(FadeIn(ask), Create(around), *self.lamp_off(), run_time=0.7)
        self.play(FadeIn(why), run_time=0.6)
        self.until_phrase("այնտեղ շոշափող հարթություն")                  # the line of the card that says when a plane is a tangent plane
        self.play(*self.lamp(rows[1]), run_time=0.7)
        self.finish_beat()
        self.wait(0.4)
        self.play(*self.lamp_off(), run_time=0.6)
        self.wait(1.0)
