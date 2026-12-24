"""How many cups of water fill the bowl: volume from sections (script: math_analysis/active_videos/volume/PLAN.md, version 2).
Narration: narration/ma_volume.hy.json (22 beats, seven stops); bodies, sections, water, layers: ma_volume_stage.py.

A bowl and a cone cup (stop 1), two cups fill it; the half ball and the cylinder without the cone have equal sections at height 0,6 (stop 2) and at
every height; inner and outer cylinders (stop 3), what is left over is pi/n, the volume is an integral; the cone is a third (stop 4), so two cups; "a
half stays a half" (stop 5); bodies of revolution; two crossed cylinders: the section (stop 6), the volume (stop 7); takeaway, an open question.

Steps (from animations/, Python of the main checkout):
    tools/non_essential/check_anchors.py scenes/ma_volume_narrated.py narration/ma_volume.hy.json
    tools/non_essential/draft_narration.py narration/ma_volume.hy.json
    NARRATION_DRAFT=1 tools/non_essential/layout_check.py scenes/ma_volume_narrated.py MaVolumeNarrated
    NARRATION_DRAFT=1 MA_FROM=rise MA_TO=rise tools/render_check.py scenes/ma_volume_narrated.py MaVolumeNarrated
The whole video (about 8:35 as a silent draft) is rendered in the cloud (cloud/README.md).
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import (  # noqa: E402
    DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Line, MathTex, RoundedRectangle, VGroup, VMobject, config, there_and_back,
)

from _discrete import pause_icon  # noqa: E402
from ma_volume_stage import (  # noqa: E402
    _BIG, BG, BLUE, BODY, BOWL, C0, CUP, INK, LINES, MUTED, ORANGE, RED, TOP, Area, Board, Cone, Crossed, Cylinder, Film, Flat, HalfBall, Layers, Place,
    Sheet, Stack, Sweep, Track, Vase, area, bowl_depth, cup_level, drilled, fit, glowing, hull, label, polygon, r_ball, smooth, stream, stroke, tex,
)

# ---------------------------------------------------------------- the words on the screen (PLAN.md, "Words on screen")
TITLE = "Քանի՞ բաժակ ջրով կլցվի թասը"
TITLE_2 = "Մարմնի ծավալը հատույթներով"
W = {
    "how_many": "Քանի՞ բաժակ", "compare_what": "Ի՞նչ եք համեմատում",
    "half": "ծավալի կեսը", "why2": "Ինչո՞ւ ճիշտ 2, և ոչ թե մի փոքր պակաս",
    "section": "հատույթ", "compare": "Համեմատեք մակերեսները",
    "equal_s": "հավասար հատույթներ", "equal_v": "հավասար ծավալնե՞ր",
    "inner": "ներսի գլանների գումարը", "outer": "դրսի գլանների գումարը",
    "bases": "հիմքերի մակերեսները", "out": "դրսի", "in": "ներսի", "both": ("Ո՞ր թվերը կան", "երկու սյունակում էլ"),
    "area_of": "հատույթի մակերեսը", "continuous": "անընդհատ է [a, b] հատվածում",
    "nested": ("Ցանկացած երկու հատույթից մեկի պրոյեկցիան", "մյուսի պրոյեկցիայի մեջ է"),
    "same": "նույն s-ը և նույն S-ը",
    "cone_v": "Որքա՞ն է կոնի ծավալը", "cups": "{} բաժակ",
    "slip": "Ո՞ր քայլն է սխալ, և ինչո՞ւ",
    "steps": (("Եռանկյունն ուղղանկյան", "կեսն է"), ("Պտտելիս ստացվում են", "գլանը և կոնը"), ("Կեսը մնում է կես, ուրեմն", "կոնը գլանի կեսն է")),
    "by_integral": "Ինտեգրալով՝", "near": "մոտ կեսը", "far": "հեռու կեսը", "areas": "մակերեսները՝", "volumes": "ծավալները՝",
    "f_ok": "f-ն անընդհատ է և բացասական չէ",
    "your_turn": "Ձեր հերթն է", "common": ("ընդհանուր մասը՝", "երկու գլանի էլ ներսում"), "figure": "Ի՞նչ պատկեր է հատույթը", "square": "քառակուսի",
    "body_v": "Որքա՞ն է մարմնի ծավալը", "hint": "Շրջանը քառակուսու ո՞ր մասն է",
    "home": "Մի հարց տանը մտածելու համար", "left": ("Որքա՞ն է մնացած ծավալը, և բավակա՞ն է", "արդյոք 6 սմ-ն այն գտնելու համար"), "cm": "6 սմ",
    "comments": "Պատասխանը գրեք մեկնաբանություններում", "source": "Ըստ Վ. Մուսոյանի «Մաթեմատիկական անալիզ» դասագրքի, մաս 1",
}
CUPS = ("մեկուկես", "երկու", "երեք")
LETTERS = ("ա)", "բ)", "գ)")
THINK, COMPUTE = "Դադար տվեք և մտածեք", "Դադար տվեք և հաշվեք"             # A98; the second one for the computing stops
CARD = ("Ծավալը հատույթի մակերեսի ինտեգրալն է", "Հատույթների մակերեսները հավասար են՝", "ծավալներն էլ են հավասար", "Պտտման մարմին",
        "Ընտրեք այնպիսի հարթություն, որ", "հատույթի մակերեսը հնարավոր լինի գտնել")
CARD_P, CARD_SAME, CARD_F = "P-ն անընդհատ է [a, b] հատվածում", "նույն պայմաններով", "f-ն անընդհատ է և բացասական չէ"
PAUSES = dict(guess_ask=6, compare_ask=8, gap_ask=7, cone_ask=7, slip_ask=7, task_ask=7, square_ask=8)      # seconds of the ring

# ---------------------------------------------------------------- places
X1, X2, Y0, U = -4.85, -0.75, -0.75, 1.7                                  # the two places on the table and their unit
AXIS = -2.72                                                              # the scale of heights between them
PX, PW = 1.45, 5.35                                                      # the right column: its left edge, its width
FX, FY1, FY2, FU = 2.55, 1.75, -0.45, 0.95                               # the two flat figures
NX = 3.85                                                                # what stands beside them
SMALL = 22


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


def pulse(*mobs, s=1.14):
    return [m.animate(rate_func=there_and_back).scale(s) for m in mobs]


def box(w, h, color=INK, fill=0.0):
    return RoundedRectangle(corner_radius=0.12, width=w, height=h, stroke_color=color, stroke_width=2.5).set_fill(BG, opacity=fill)


def framed(mob, pad=0.14, color=INK):
    return box(mob.width + 2 * pad, mob.height + 2 * pad, color).move_to(mob)


def shape(xy, color=INK, width=2.6, fill=0.0, fill_color=None, closed=True):
    m = VMobject(stroke_color=color, stroke_width=width)
    q = [[*p[:2], 0.0] for p in xy]
    m.set_points_as_corners(q + [q[0]] if closed else q)
    m.set_fill(fill_color or color, opacity=fill if closed else 0)
    return m


def ell(r, z=0.0, u=1.0, a0=0.0, a1=360.0, c=C0):
    t = np.radians(np.linspace(a0, a1, 49))
    return u * np.column_stack([r * np.cos(t), c * r * np.sin(t) + np.sqrt(1 - c * c) * z])


def icon(kind, u=0.42, blue=0.0, half=False):
    """A small still picture of a body, its middle at the origin."""
    if kind == "ball":
        t = np.radians(np.linspace(0, 180, 40))
        q = [shape(np.concatenate([u * np.column_stack([np.cos(t), np.sin(t)]), ell(1, 0, u, 180, 360)]), fill=0.14)]
    elif kind == "cylinder":
        q = [shape(np.concatenate([ell(1, 1, u, 0, 180), ell(1, 0, u, 180, 360)]), fill=0.14), shape(ell(1, 1, u), width=2.0)]
    elif kind == "cone":
        q = [shape(hull(np.concatenate([ell(1, 1, u), [[0, 0]]])), fill=0.14), shape(ell(1, 1, u), width=2.0)]
        if half:                                                         # cut along the axis: half of the volume
            e = ell(1, 1, u, 90, 270)
            q[0].set_fill(INK, opacity=0.0)
            q.append(shape(np.concatenate([e, [[0, 0]]]), width=0, fill=blue, fill_color=BLUE))
            return VGroup(*q).move_to([0, 0, 0])
    elif kind == "sphere":
        q = [shape(u * ell(1, 0, 1, c=1.0), fill=0.14), shape(ell(1, 0, u), width=1.4)]
    elif kind == "crossed":
        t = np.linspace(0, 2 * np.pi, 61)
        q = []
        for s in (1, -1):
            e = np.column_stack([np.cos(t), s * np.cos(t), np.sin(t)])
            a, b, f = np.radians(-62) + np.pi / 2, C0, np.sqrt(1 - C0**2)
            x, y = e[:, 0] * np.cos(a) + e[:, 1] * np.sin(a), -e[:, 0] * np.sin(a) + e[:, 1] * np.cos(a)
            q.append(np.column_stack([x, b * y + f * e[:, 2]]) * u)
        q = [shape(hull(np.concatenate(q)), fill=0.14), *[shape(e, width=1.8) for e in q]]
    elif kind == "half_disc":
        t = np.radians(np.linspace(180, 360, 40))
        q = [shape(u * np.column_stack([np.cos(t), np.sin(t)]), fill=0.2)]
    elif kind == "triangle":
        q = [shape(u * np.array([[-1, 1], [1, 1], [0, 0]]), fill=0.2)]
    g = VGroup(*q)
    if blue:
        g[0].set_fill(BLUE, opacity=blue)
    return g.move_to([0, 0, 0])


def row_of(*mobs, buff=0.16):
    return VGroup(*mobs).arrange(RIGHT, buff=buff)


class MaVolumeNarrated(Film):
    NARRATION_DIR = Path(__file__).resolve().parents[1] / "media" / "narration" / "ma_volume"
    BEATS = ("hook", "guess_ask", "guess_answer", "cut", "ring", "compare_ask", "compare_answer", "rise", "slices", "gap_ask", "shift", "integral",
             "cone_ask", "cone_answer", "slip_ask", "slip_answer", "revolve", "task_ask", "square_ask", "task_answer", "takeaway", "closing")

    def construct(self):
        self.b = Board(self)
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
        out += [i.hide() for i in self.items if i not in keep]
        self.gone, self.items = [m for m in self.gone if m in keep], [i for i in self.items if i in keep]
        return out

    def rows(self, *mobs):
        """Bring flat things in and remember them."""
        self.leave(*mobs)
        return [FadeIn(m, shift=UP * 0.08) for m in mobs]

    def stop(self, text):
        """The pause sign, at its fixed place."""
        s = VGroup(pause_icon(INK), label(text, 26)).arrange(RIGHT, buff=0.25)
        fit(s, 3.7)
        return s.move_to([self.STOP[0] + s.width / 2, self.STOP[1], 0])

    def pause(self, key, text):
        s = self.stop(text)
        self.play(FadeIn(s), run_time=0.5)
        self.finish_beat()
        self.think(s, PAUSES[key])
        self.play(FadeOut(s), run_time=0.3)

    def num(self, s, place, shift=(0, 0), size=34, color=INK):
        return self.b.tag(tex(s, size, color), place, shift)

    def asked(self, lead, answer, size, x, y, color=INK):
        """(lead, a question mark, the answer): the answer stands exactly where the formula has it."""
        full = MathTex(lead, answer, font_size=size, color=INK)
        put(full, x, y)
        full[1].set_color(color)
        q = tex("?", size)
        q.move_to([full[1].get_left()[0] + q.width / 2 + 0.04, full[0].get_y(), 0])
        return full[0], q, full[1]

    # ================================================================ how many cups

    def b_hook(self):
        self.beat("hook")
        b = self.b
        self.head = VGroup(label(TITLE, 36).move_to([0, 3.45, 0]), label(TITLE_2, 24, MUTED).move_to([0, 2.92, 0]))
        self.pb, self.pc = Place(b, -2.35, 0.1, 1.9), Place(b, 2.35, -1.8, 1.9)      # the middle of the rim of the bowl, the tip of the cup
        self.bowl, self.cup = HalfBall(b, self.pb), Cone(b, self.pc)
        self.wide = Track(self, 4.9)
        self.mid = Track(self, 0.0)
        level = lambda: self.pb.y() - self.pb.u()
        self.ground = b.seg(lambda: np.array([self.mid() - self.wide(), level()]), lambda: np.array([self.mid() + self.wide(), level()]), MUTED, 2.0, band=0, alpha=0.6)
        self.ground.now(), self.bowl.vessel.now()
        self.play(FadeIn(self.head), run_time=0.8)
        self.until_phrase("կոնաձև բաժակ")
        self.play(self.cup.vessel.show(), run_time=0.8)
        self.until_phrase("Դրանց բերանները")
        b.flash(lambda: self.pb.ell(1), INK, 5), b.flash(lambda: self.pc.ell(1, 1), INK, 5)
        up = 0.86
        rims = [b.measure(lambda p=p, z=z: p.at(-1, 0, z) + [0, up], lambda p=p, z=z: p.at(1, 0, z) + [0, up]) for p, z in ((self.pb, 0), (self.pc, 1))]
        self.play(*[r.grow() for r in rims], run_time=1.0)
        self.until_phrase("խորությունն")
        deep = [b.measure(lambda: self.pb.at(1.13, 0, 0), lambda: np.array([self.pb.at(1.13)[0], self.pb.y() - self.pb.u()])),
                b.measure(lambda: self.pc.at(1.13, 0, 1), lambda: self.pc.at(1.13))]
        self.play(*[d.grow() for d in deep], run_time=0.9)
        self.until_phrase("Բաժակը լցնում ենք")
        self.cup.v.go(CUP, 1.5)
        self.play(self.cup.water.show(), *[i.hide() for i in (*rims, *deep)], FadeOut(self.head), run_time=0.6)
        self.until_phrase("դատարկում թասի մեջ")
        self.pc.go(1.5, x=self.pb.x(), y=0.86)
        self.wait(1.3)
        self.until_phrase("Քանի՞ բաժակ")
        self.q = b.tag(tex("?", 80), lambda: self.pb.at(0, 0, -0.52))
        self.play(self.q.show(), run_time=0.7)
        self.finish_beat()

    def b_guess_ask(self):
        self.beat("guess_ask")
        self.pb.go(1.0, x=X1 + 0.15, y=-0.05, u=U)                       # aside, to make room for the card
        self.pc.go(1.0, x=X1 + 0.15, y=0.62, u=U)
        self.wide.go(3.9, 1.0), self.mid.go(-2.85, 1.0)
        x0, x1 = PX - 0.25, PX + PW + 0.1
        frame = box(x1 - x0, 4.45).move_to([(x0 + x1) / 2, 0.65, 0])      # the place of the pause sign stays free
        self.allow_overlap(frame)
        head = put(label(W["how_many"], 30), PX, 2.4)
        self.options = []
        for i, (name, n) in enumerate(zip(CUPS, (1.5, 2, 3))):
            y = 1.5 - 0.88 * i
            text = label(f"{LETTERS[i]}  {name}", 28)
            put(text, PX, y, 2.6)
            cups = VGroup(*[icon("cone", 0.3, 0.45) for _ in range(int(n))])
            if n != int(n):                                              # half a cup: cut along the axis, that is half of the volume
                cups.add(icon("cone", 0.3, 0.45, half=True))
            cups.arrange(RIGHT, buff=0.14).move_to([PX + 2.55 + cups.width / 2, y, 0])
            self.options.append(VGroup(text, cups))
        self.until_phrase("Առաջին տարբերակ")
        self.play(FadeIn(frame), FadeIn(head), FadeIn(self.options[0]), run_time=0.6)
        self.until_phrase("Երկրորդ՝ երկու")
        self.play(FadeIn(self.options[1], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("Երրորդ՝ երեք")
        self.play(FadeIn(self.options[2], shift=UP * 0.08), run_time=0.5)
        self.until_phrase("նկատեք, թե ինչ եք համեմատում")
        what = put(label(W["compare_what"], 27), PX, -1.08)
        self.b.flash(lambda: self.bowl.shape()[0], INK, 5, 1.6), self.b.flash(lambda: self.cup.outline(1.0)[0], INK, 5, 1.6)
        self.play(FadeIn(what), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.card = [frame, head, what, *self.options]
        self.pause("guess_ask", THINK)

    def pour(self, cup, start, end, seconds, k):
        """One cup runs out through its tip: v goes from 0 to CUP, both levels follow from it. start: volume below before it."""
        run = Track(self, 0.0)
        run.go(CUP, seconds)
        t0 = self.renderer.time
        cup.v, end.v = (lambda: CUP - run()), (lambda: start + run())
        return stream(self.b, cup.tip, k, lambda: min(1.0, 6 * (self.renderer.time - t0) / seconds, 6 * (t0 + seconds - self.renderer.time) / seconds)).now()

    def b_guess_answer(self):
        self.beat("guess_answer")
        b, bowl, cup = self.b, self.bowl, self.cup
        mark = check_mark().next_to(self.options[1], RIGHT, buff=0.3)
        self.play(FadeIn(mark, scale=1.4), self.q.hide(), run_time=0.5)
        self.until_phrase("Առաջին բաժակից")
        bowl.water.now()
        top = lambda: self.pb.at(0, 0, bowl_depth(bowl.v()) - 1)
        s1 = self.pour(cup, 0.0, bowl, 2.0, top)
        self.wait(2.05)
        half = b.tag(label(W["half"], 24), lambda: self.pb.at(1.0, 0, -0.62) + [0.95, 0.0])
        self.play(half.show(), s1.hide(), run_time=0.4)
        self.until_phrase("երկրորդից հետո")
        cup.v = Track(self, 0.0)
        cup.v.go(CUP, 0.4)
        self.play(half.hide(), run_time=0.4)
        s2 = self.pour(cup, CUP, bowl, 1.8, top)
        self.wait(1.85)
        cup.v, bowl.v = Track(self, 0.0), Track(self, BOWL)
        self.pc.go(1.4, x=X2, y=-1.75)
        self.play(s2.hide(), run_time=0.3)
        self.until_phrase("Ինչո՞ւ ճիշտ երկու")
        self.play(*self.subtitle(W["why2"]), run_time=0.7)
        self.until_phrase("տեսքը կողքից")
        b.c.go(0.0, 1.0)
        self.play(bowl.water.hide(), self.ground.to(0.35), run_time=1.0)
        self.until_phrase("կիսաշրջանի մակերեսը")
        fills = [b.add(lambda a, _: [polygon(bowl.shape()[0], INK, 0.20 * a)], BODY), b.add(lambda a, _: [polygon(cup.outline(1.0)[0], INK, 0.20 * a)], BODY)]
        a1, a2 = b.tag(tex(r"\frac{\pi}{2}", 48), lambda: self.pb.at(0, 0, -0.45)), b.tag(tex("1", 48), lambda: self.pc.at(0, 0, 0.66))
        ratio = tex(r"\frac{\pi}{2}:1\approx 1{,}57", 40).move_to([(X1 + X2) / 2 + 0.1, 1.2, 0])
        self.play(*[f.show() for f in fills], a1.show(), a2.show(), run_time=0.7)
        near = tex(r"\approx 1{,}57", 34).next_to(self.options[0], RIGHT, buff=0.17)
        self.play(FadeIn(ratio, shift=UP * 0.08), FadeIn(near), run_time=0.7)
        self.until_phrase("Դրան դեռ կվերադառնանք")
        q = tex("?", 40).next_to(near, RIGHT, buff=0.08)
        self.play(FadeIn(q, scale=1.4), run_time=0.5)
        self.finish_beat()
        self.wait(1.0)
        self.leave(*self.card, mark, near, q, ratio)
        self.leave_items(*fills, a1, a2, cup.vessel, cup.water, self.ground)

    # ================================================================ two bodies, one plane

    def table(self):
        """The two places on the table, the scale of heights and the plane."""
        b = self.b
        self.p1, self.p2 = Place(b, -2.6, -1.1, 2.2), Place(b, X2, Y0, U)
        self.z = Track(self, 0.45)
        self.plate = Sheet(b, self.p1, lambda: 0.0, -5.15, -0.15)        # the table itself
        self.sheet = Sheet(b, self.p1, lambda: self.z(), -5.15, -5.15)
        self.axx = Track(self, 0.08)
        ax = lambda z: np.array([self.axx(), self.p1.at(0, 0, z)[1]])
        self.scale = b.seg(lambda: ax(0), lambda: ax(1.16), MUTED, 2.4)
        self.ticks = b.add(lambda a, _: [stroke(np.array([ax(k / 10) - [w, 0], ax(k / 10) + [w, 0]]), MUTED, 2.0, 0.9 * a)
                                         for k in range(11) for w in ((0.09,) if k in (0, 10) else (0.05,))], LINES)
        self.one = self.num("1", lambda: ax(1), (-0.2, 0.06), 30, MUTED)
        self.zero = self.num("0", lambda: ax(0), (0.0, -0.24), 30, MUTED)
        self.up = b.measure(lambda: ax(0), lambda: ax(self.z()), INK, 3.4)
        self.x_name = self.num("x", lambda: ax(self.z() / 2), (-0.24, 0.0), 36)
        self.ax = ax

    def b_cut(self):
        self.beat("cut")
        b = self.b
        b.c.go(C0, 1.0)
        self.bowl.v = Track(self, BOWL)
        self.play(*self.clear(), *self.subtitle(None), self.bowl.water.show(), run_time=0.9)
        self.table()
        self.until_phrase("Թասի ներսը")
        self.play(self.bowl.solid.show(), self.bowl.water.hide(), self.bowl.vessel.hide(), run_time=0.8)
        self.until_phrase("Շրջենք այն")
        self.bowl.turn.go(1.0, 1.6)
        self.pb.go(1.6, x=-2.6, y=-1.1, u=2.2)
        self.play(self.plate.item.to(0.55), run_time=1.0)
        self.until_phrase("շառավիղը վերցնենք մեկ")
        rad = b.seg(lambda: self.p1.at(), lambda: self.p1.at(1), INK, 4.0)
        one = self.num("1", lambda: self.p1.at(0.5), (0.0, 0.24), 36)
        self.play(rad.grow(), one.show(), self.scale.grow(), self.ticks.show(), self.one.show(), self.zero.show(), run_time=0.9)
        self.until_phrase("Սեղանին զուգահեռ հարթությունն")
        self.sheet.item.now()
        self.sheet.right.go(-0.15, 1.2)
        self.play(rad.hide(), one.hide(), run_time=0.5)
        self.until_phrase("սեղանից իքս բարձրության վրա")
        self.play(self.up.grow(), self.x_name.show(), run_time=0.8)
        self.until_phrase("Հատույթը շրջան է")
        self.f1 = Flat(b, self.p1, lambda: self.z(), lambda: r_ball(self.z()), lambda: 0.0, (FX, FY1), FU)
        self.f1.copy.now()
        self.play(self.f1.inside.show(), run_time=0.4)
        self.f1.k.go(1.0, 1.2)
        word = self.section_word = label(W["section"], 26)
        put(word, NX, FY1)
        self.play(FadeIn(word), run_time=1.0)
        self.finish_beat()

    def b_ring(self):
        self.beat("ring")
        b = self.b
        for p in (self.p1, self.pb):                                     # room for a second body
            p.go(1.1, x=X1, y=Y0, u=U)
        self.axx.go(AXIS, 1.1)
        for s, right in ((self.plate, 1.12), (self.sheet, AXIS - 0.3)):
            s.left.go(-6.6, 1.1), s.right.go(right, 1.1)
        self.wait(0.9)
        self.until_phrase("նույն հիմքով և նույն բարձրությամբ գլան")
        self.cyl = Cylinder(b, self.p2)
        self.play(self.cyl.solid.show(), run_time=0.8)
        self.until_phrase("դրա միջից հանենք մեր կոնը")
        cone = Cone(b, self.p2)
        self.play(cone.solid.show(), run_time=0.45)
        cone.lift.go(1.35, 1.5)
        self.play(self.cyl.hollow.show(), run_time=0.7)
        self.wait(0.5)
        self.play(cone.solid.hide(), run_time=0.5)
        self.until_phrase("Կոնը կանգնած է")
        p, x = self.p2, lambda: self.z()
        big = b.line(lambda: np.array([p.at(), p.at(0, 0, 1), p.at(1, 0, 1)]), INK, 4.0, closed=True)
        ones = [self.num("1", lambda: p.at(0, 0, 0.78), (-0.16, 0.0), 34), self.num("1", lambda: p.at(0.55, 0, 1), (0.0, 0.22), 34)]
        self.play(big.show(), *[o.show() for o in ones], run_time=0.8)
        self.until_phrase("իքս բարձրության վրա")
        small = b.add(lambda a, _: [polygon(np.array([p.at(), p.at(0, 0, x()), p.at(x(), 0, x())]), INK, 0.30 * a),
                                    stroke(np.array([p.at(), p.at(0, 0, x()), p.at(x(), 0, x())]), INK, 4.0, a, closed=True)], LINES)
        names = [self.num("x", lambda: p.at(0, 0, x() / 2), (-0.2, 0.0), 36), self.num("r", lambda: p.at(x() / 2, 0, x()), (0.02, 0.18), 36)]
        rule = put(tex(r"\frac{r}{x}=\frac{1}{1}\ \Rightarrow\ r=x", 40), NX - 1.55, FY2)
        self.play(small.show(), *[n.show() for n in names], FadeIn(rule, shift=UP * 0.08), run_time=0.9)
        self.until_phrase("հատույթն օղակ է")
        self.sheet.right.go(1.12, 0.9)
        self.f2 = Flat(b, self.p2, lambda: self.z(), lambda: 1.0, lambda: self.z(), (FX, FY2), FU)
        self.play(big.hide(), small.hide(), *[n.hide() for n in (*ones, *names)], FadeOut(rule), run_time=0.6)
        self.f2.copy.now()
        self.f2.inside.now()
        self.f2.k.go(1.0, 1.2)
        self.wait(1.2)
        self.finish_beat()

    def b_compare_ask(self):
        self.beat("compare_ask")
        b, p = self.b, self.p1
        self.until_phrase("զրո ամբողջ վեց տասնորդական")
        self.z.go(0.6, 1.0)
        at06 = self.six = self.num(r"0{,}6", lambda: self.ax(self.z()), (-0.36, 0.0), 30)
        self.play(self.x_name.hide(), at06.show(), FadeOut(self.section_word), run_time=0.8)
        self.until_phrase("Շրջանի շառավիղն")
        t = lambda: np.array([p.at(), p.at(0, 0, self.z()), p.at(r_ball(self.z()), 0, self.z())])
        tri = b.line(t, INK, 4.2, closed=True)
        n1 = [self.num(r"0{,}6", lambda: p.at(0, 0, 0.3), (-0.34, 0.0), 34), self.num("1", lambda: p.at(0.42, 0, 0.27), (0.17, -0.06), 36),
              self.num("r", lambda: p.at(0.42, 0, 0.6), (0.0, 0.17), 36)]
        r1 = b.seg(lambda: self.f1.home, lambda: self.f1.point(r_ball(self.z()), 0), INK, 4.0, band=TOP)
        r1n = self.num("r", lambda: self.f1.point(0.4, 0), (0.0, 0.2), 36)
        self.play(tri.show(), *[n.show() for n in n1], r1.grow(), r1n.show(), run_time=0.9)
        self.until_phrase("Օղակի անցքի շառավիղը")
        r2 = b.seg(lambda: self.f2.home, lambda: self.f2.point(self.z(), 0), INK, 4.0, band=TOP)
        r3 = b.seg(lambda: self.f2.home, lambda: self.f2.point(1.0, 125), INK, 4.0, band=TOP)
        n2 = [self.num(r"0{,}6", lambda: self.f2.point(0.29, 0), (0.0, 0.17), 28), self.num("1", lambda: self.f2.point(0.45, 125), (-0.15, -0.1), 34)]
        self.play(r2.grow(), n2[0].show(), run_time=0.7)
        self.play(r3.grow(), n2[1].show(), run_time=0.7)
        self.until_phrase("Համեմատեք շրջանի և օղակի")
        ask = put(label(W["compare"], 28), PX, 3.2)
        self.play(FadeIn(ask, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.ask_ = ask
        self.radii = [tri, r1, r2, r3, *n1, r1n, *n2]
        self.pause("compare_ask", COMPUTE)

    def b_compare_answer(self):
        self.beat("compare_answer")
        self.until_phrase("Հավասար են")
        big = [put(tex(r"=0{,}64\,\pi", 46, BLUE), NX, y) for y in (FY1 - 0.62, FY2 - 0.62)]
        self.play(*self.rows(*big), FadeOut(self.ask_), run_time=0.6)
        self.until_phrase("Պյութագորասի թեորեմով")
        d1, d2 = put(tex(r"\pi r^2", 38), NX, FY1 + 0.62), put(tex(r"=\pi(1-0{,}6^2)", 38), NX, FY1 + 0.02)
        self.play(*self.rows(d1), run_time=0.5)
        self.play(*self.rows(d2), run_time=0.6)
        self.until_phrase("Օղակի դեպքում")
        e1, e2 = put(tex(r"\pi-\pi\cdot 0{,}6^2", 38), NX, FY2 + 0.62), put(tex(r"=\pi(1-0{,}6^2)", 38), NX, FY2 + 0.02)
        self.play(*self.rows(e1), run_time=0.5)
        self.play(*self.rows(e2), run_time=0.6)
        self.until_phrase("նույն հանումն է")
        frames = [framed(m, 0.09) for m in (d2, e2)]
        self.allow_overlap(*frames)
        self.play(*[Create(f) for f in frames], run_time=0.7)
        self.leave(*frames)
        self.until_phrase("նախ հանել եք շառավիղները")
        bad = put(tex(r"\pi(1-0{,}6)^2=0{,}16\,\pi", 38), PX + 0.35, -2.15)
        cross = cross_mark().next_to(bad, RIGHT, buff=0.25)
        self.play(*self.rows(bad), run_time=0.6)
        self.play(FadeIn(cross, scale=1.4), run_time=0.4)
        self.leave(cross)
        self.finish_beat()
        self.leave_items(*self.radii)

    def b_rise(self):
        self.beat("rise")
        moving = Track(self, 0.0)
        rest = lambda: abs(self.z(self.renderer.time + 0.03) - self.z()) < 1e-6 and abs(self.z(self.renderer.time - 0.03) - self.z()) < 1e-6
        live = [Area(lambda: area(self.z()), rest, [NX + 0.05, y, 0], 50) for y in (FY1, FY2)]
        height = Area(lambda: self.z(), rest, [NX + 0.05, 3.2, 0], 40, INK, pi=False, lead="x")
        self.add(*live, height)
        self.play(*self.clear(), self.six.hide(), self.x_name.show(), *[m.show() for m in (*live, height)], run_time=0.7)
        self.sheet.shine.go(1.0, 0.5)
        self.sheet.shine.go(0.0, 0.7, delay=0.6)
        self.until_phrase("Շարժենք հարթությունը")
        self.z.go(0.0, 2.6)
        self.play(self.x_name.hide(), run_time=0.8)
        self.until_phrase("Սեղանի մակարդակում")
        self.b.flash(lambda: self.f1.circle(1.0), BLUE, 5, 1.4), self.b.flash(lambda: self.f2.circle(1.0), BLUE, 5, 1.4)
        self.until_phrase("Բարձրանալիս")
        self.z.go(1.0, 6.5)
        self.until_phrase("մակերեսները մնում են հավասար")
        same = VGroup(*[Line([0, -0.2, 0], [0, 0.2, 0], color=INK, stroke_width=5).shift(RIGHT * 0.16 * i) for i in range(2)]).move_to([NX + 1.0, (FY1 + FY2) / 2, 0])
        self.play(FadeIn(same, scale=1.3), run_time=0.6)
        self.until_phrase("Ամենավերևում")
        self.b.flash(lambda: self.f2.circle(1.0), BLUE, 6, 1.3)
        self.wait(1.0)
        self.until_phrase("Իքս բարձրության վրա")
        self.z.go(0.5, 1.2)
        g1 = put(tex(r"\pi(1-x^2)", 46, BLUE), NX + 0.05, FY1)
        g2 = VGroup(tex(r"\pi-\pi x^2", 42, BLUE), tex(r"=\pi(1-x^2)", 42, BLUE)).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        put(g2, NX + 0.05, FY2)
        self.play(*[m.hide() for m in (*live, height)], self.x_name.show(), run_time=0.4)
        self.play(FadeIn(g1), FadeIn(g2), run_time=0.7)
        self.finish_beat()
        self.wait(1.5)
        self.leave(g1, g2, same)
        self.live = [*live, height]

    # ================================================================ layers

    def b_slices(self):
        self.beat("slices")
        b = self.b
        for m in self.live:
            self.remove(m)
        self.until_phrase("Հետևո՞ւմ է")
        self.play(*self.clear(), self.f1.copy.hide(), self.f2.copy.hide(), run_time=0.6)
        t1, t2 = label(W["equal_s"], 28), label(W["equal_v"], 28)
        put(t1, PX + 0.2, 1.75), put(t2, PX + 0.2, 0.45)
        arrow = tex(r"\Downarrow", 44, MUTED).move_to([t1.get_left()[0] + 0.9, 1.1, 0])
        self.play(*self.rows(t1), run_time=0.5)
        self.play(*self.rows(arrow, t2), run_time=0.6)
        self.until_phrase("հաստություն չունի")
        up, tilt = Track(self, 0.0), Track(self, 1.0)
        z0 = self.z()
        up.go(1.05, 1.3)
        tilt.go(0.0, 1.3, delay=0.7)

        def lifted(a, _):                                                # the section leaves the body and turns its edge to us
            t = np.linspace(0, 2 * np.pi, 61)
            c, r = self.p1.at(0, 0, z0 + up()), U * r_ball(z0)
            q = c + r * np.column_stack([np.cos(t), C0 * tilt() * np.sin(t)])
            return [polygon(q, BLUE, 0.62 * a), stroke(q, BLUE, 3.0, a)]
        thin = b.add(lifted, LINES).now()
        self.play(self.f1.inside.hide(), run_time=0.4)
        self.wait(1.6)
        self.until_phrase("հավասար հաստությամբ չորս շերտի")
        self.pb.go(1.2, x=-4.35, y=-0.95, u=2.25)
        self.p1.go(1.2, x=-4.35, y=-0.95, u=2.25)
        self.plate.right.go(-1.95, 1.2)
        away = (thin, self.f2.inside, self.cyl.solid, self.cyl.hollow, self.sheet.item, self.scale, self.ticks, self.up, self.one, self.zero, self.x_name)
        self.play(*[i.hide() for i in away], run_time=0.7)
        cuts = Layers(b, self.p1, 4)
        self.wait(0.4)
        self.play(cuts.item.show(), self.bowl.solid.hide(), run_time=0.4)
        cuts.open.go(0.07, 0.7)
        cuts.open.go(0.0, 0.7, delay=0.9)
        self.cuts = cuts
        self.until_phrase("ամենափոքր հատույթի վրա")
        st = self.st = Stack(b, self.p1, 4)
        st.lit.go(1.0, 0.5)
        st.lit.go(0.0, 0.6, delay=0.7)
        st.down.go(1.0, 2.4, delay=0.5)
        self.play(st.inner.show(), run_time=0.4)
        self.until_phrase("ամենամեծ հատույթի վրա")
        st.outer.now()
        st.up.go(1.0, 1.4)
        self.play(cuts.item.to(0.5), run_time=0.6)
        self.until_phrase("Ներսինների ծավալների")
        s1 = VGroup(tex("s", 40, BLUE), label(W["inner"], 24)).arrange(RIGHT, buff=0.25)
        s2 = VGroup(tex("S", 40, ORANGE), label(W["outer"], 24)).arrange(RIGHT, buff=0.25)
        put(s1, PX, 2.95), put(s2, PX, 2.4)
        self.ineq = VGroup(tex("s", 52, BLUE), tex("<", 52), tex("V", 52), tex("<", 52), tex("S", 52, ORANGE)).arrange(RIGHT, buff=0.22)
        self.ineq[0].align_to(self.ineq[2], DOWN)
        put(self.ineq, PX, 1.5)
        self.play(*self.clear(), FadeIn(s1), FadeIn(self.ineq[:3]), run_time=0.7)
        self.until_phrase("դրսիններինը")
        self.play(FadeIn(s2), FadeIn(self.ineq[3:]), run_time=0.7)
        self.add(self.ineq)
        self.legend = [s1, s2]
        self.finish_beat()

    def layer_y(self, i):
        return self.p1.at(0, 0, (i + 0.5) / 4)[1]

    def b_gap_ask(self):
        self.beat("gap_ask")
        b = self.b
        self.until_phrase("Գրված են")
        xo, xi = -1.27, 0.12
        top = self.layer_y(3)
        head = label(W["bases"], 23).move_to([(xo + xi) / 2 - 0.05, top + 1.08, 0])
        h1, h2 = label(W["out"], 23, ORANGE).move_to([xo, top + 0.66, 0]), label(W["in"], 23, BLUE).move_to([xi, top + 0.66, 0])
        outer, inner = (r"\pi", r"15\pi/16", r"12\pi/16", r"7\pi/16"), (r"15\pi/16", r"12\pi/16", r"7\pi/16", "0")
        self.co = [tex(s, 36, ORANGE).move_to([xo, self.layer_y(i), 0]) for i, s in enumerate(outer)]
        self.ci = [tex(s, 36, BLUE).move_to([xi, self.layer_y(i), 0]) for i, s in enumerate(inner)]
        rules = [b.seg([-1.85, self.p1.at(0, 0, k / 4)[1], 0], [0.7, self.p1.at(0, 0, k / 4)[1], 0], MUTED, 1.3, alpha=0.5) for k in range(5)]
        self.play(FadeIn(head), FadeIn(h1), FadeIn(h2), *[r.show() for r in rules], run_time=0.6)
        self.play(*[FadeIn(m) for m in self.co], run_time=0.6)
        self.play(*[FadeIn(m) for m in self.ci], run_time=0.6)
        self.until_phrase("յուրաքանչյուրի բարձրությունը")
        x = -6.4
        hi, lo = (lambda: np.array([x, self.p1.at(0, 0, 1)[1]])), (lambda: np.array([x, self.p1.at(0, 0, 0.75)[1]]))
        arrow = b.measure(hi, lo, INK, 3.0, 0.13)
        h = self.num("h=1/4", lambda: hi(), (0.0, 0.32), 34)
        self.play(arrow.show(), h.show(), run_time=0.7)
        self.until_phrase("Որքանո՞վ")
        self.diff = VGroup(tex("S-s=", 52), tex("?", 52)).arrange(RIGHT, buff=0.2)
        put(self.diff, PX, 0.35)
        self.play(FadeIn(self.diff, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Գտեք երկու սյունակում")
        hint = put(words(W["both"], 26), PX, -0.75)
        self.play(FadeIn(hint, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.columns, self.hint = [head, h1, h2], hint
        self.rules_ = rules
        self.h_ = [arrow, h]
        self.pause("gap_ask", THINK)

    def b_shift(self):
        self.beat("shift")
        b, st = self.b, self.st
        self.until_phrase("Պի բաժանած չորս")
        answer = tex(r"\frac{\pi}{4}", 52, RED).next_to(self.diff[0], RIGHT, buff=0.2)
        self.play(FadeOut(self.diff[1]), FadeIn(answer, scale=1.3), FadeOut(self.hint), run_time=0.6)
        self.until_phrase("Իջեցնենք դրսի գլանները")
        st.sink.go(1.0, 2.0)
        step = self.layer_y(1) - self.layer_y(0)
        self.play(*[m.animate.shift(DOWN * step) for m in self.co], run_time=2.0)
        self.until_phrase("Դրանք ճիշտ համընկնում են")
        cuts = []
        for i in range(3):
            o, n = self.co[i + 1], self.ci[i]
            y = self.layer_y(i)
            line = Line([o.get_left()[0] - 0.1, y, 0], [n.get_right()[0] + 0.1, y, 0], color=INK, stroke_width=3.5)
            self.allow_overlap(line)
            r, z = r_ball((i + 1) / 4), i / 4
            b.flash(lambda r=r, z=z: self.p1.slab(r, z, z + 0.25), INK, 4.5, 0.9)
            self.play(Create(line), o.animate.set_opacity(0.45), n.animate.set_opacity(0.45), run_time=0.65)
            cuts.append(line)
        self.until_phrase("շերտի ամենամեծ հատույթը")
        b.flash(lambda: self.p1.ell(r_ball(0.5), 0.5), INK, 6, 1.8)
        self.wait(1.2)
        self.until_phrase("Ավելորդ է միայն")
        st.red.go(1.0, 0.7)
        low = self.co[0]
        red = tex(r"\pi", 36, RED).move_to(low)
        part = tex(r"\pi\cdot 1/4", 38, RED)
        part.move_to([0.12, low.get_center()[1], 0])
        self.play(FadeOut(low), FadeIn(red), run_time=0.6)
        self.play(FadeIn(part, shift=LEFT * 0.1), run_time=0.6)
        self.until_phrase("Էն շերտի դեպքում")
        g1 = put(tex(r"S-s=h\,\bigl(P(0)-P(1)\bigr)", 40), PX, -0.75)
        g2 = put(tex(r"h=\frac1n:\quad S-s=\frac{\pi}{n}", 42), PX, -1.75)
        self.play(FadeIn(g1, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(g2, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.wait(1.0)
        self.leave(*self.columns, *self.co[1:], *self.ci, *cuts, red, part, g1, g2, answer, self.diff[0], self.ineq, *self.legend)
        self.leave_items(*self.rules_, *self.h_, self.cuts.item)

    def b_integral(self):
        self.beat("integral")
        b = self.b
        self.until_phrase("Շերտերը շատացնելիս")
        now, stacks = self.st, []
        text = None
        self.play(*self.clear(), run_time=0.5)
        for n in (10, 40):
            new = Stack(b, self.p1, n, done=True)
            new.sink, new.red = Track(self, 1.0), Track(self, 1.0)
            line = put(tex(rf"n={n}:\quad S-s=\frac{{\pi}}{{{n}}}", 44), PX, 2.4)
            self.play(now.inner.hide(), now.outer.hide(), new.inner.show(), new.outer.show(), FadeIn(line), *([FadeOut(text)] if text else []), run_time=0.7)
            self.wait(0.55)
            now, text = new, line
        self.fine = now
        self.until_phrase("Նույնը ճիշտ է")
        p1 = VGroup(tex("P(x)", 38), label(W["area_of"], 24)).arrange(RIGHT, buff=0.22)
        p2 = label(W["continuous"], 24)
        put(p1, PX, 3.35), put(p2, PX, 2.93)
        e = put(tex(r"S-s\le(b-a)\,\max_i\,(M_i-m_i)\to 0", 36), PX, 2.3)
        self.play(FadeOut(text), FadeIn(p1), FadeIn(p2), run_time=0.6)
        run = Track(self, 0.04)
        run.go(0.86, 3.0, 0.2), run.go(0.3, 2.6, 3.3)
        probe = b.add(lambda a, _: [polygon(self.p1.ell(r_ball(run()), run()), BLUE, 0.75 * a), *glowing(self.p1.ell(r_ball(run()), run()), INK, 3.0, a, 0.7)], LINES)
        name = self.num("P(x)", lambda: self.p1.at(r_ball(run()), 0, run()), (0.58, 0.05), 38)
        self.play(FadeIn(e, shift=UP * 0.08), probe.show(), name.show(), run_time=0.7)
        self.until_phrase("ստորին և վերին գումարներն են")
        f = VGroup(tex(r"s=\sum m_i\,\Delta x_i", 38, BLUE), tex(r"S=\sum M_i\,\Delta x_i", 38, ORANGE)).arrange(RIGHT, buff=0.45)
        put(f, PX, 1.55)
        self.play(FadeIn(f, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("ծավալը դրա ինտեգրալն է")
        c1 = put(tex(r"s\le V_*\le V^*\le S", 38), PX, 0.85)
        c2 = put(tex(r"s\le\int_a^b P(x)\,dx\le S", 38), PX, 0.08)
        self.play(FadeIn(c1), FadeIn(c2), probe.hide(), name.hide(), run_time=0.7)
        main = put(tex(r"V=\int_a^b P(x)\,dx", 46), PX + 0.2, -1.3)
        ring = framed(main, 0.16)
        self.allow_overlap(ring)
        nest = put(words(W["nested"], SMALL, MUTED, 0.08), PX, -2.6)
        self.play(FadeIn(main, scale=1.08), Create(ring), FadeIn(nest), run_time=0.9)
        self.until_phrase("մարմնի ձևը չի տեսնում")
        self.play(*[FadeOut(m) for m in (p1, p2, e, f, c1, c2, nest)], self.fine.outer.hide(), run_time=0.7)
        self.play(VGroup(main, ring).animate.shift(UP * 3.8), run_time=0.8)
        self.until_phrase("Մեր երկու մարմնի դեպքում")
        self.p1.go(1.1, x=X1, y=Y0, u=U)
        self.pb.go(1.1, x=X1, y=Y0, u=U)
        self.plate.right.go(1.12, 1.1)
        rs = self.rs = Stack(b, self.p2, 40, "ring", done=True)
        self.play(rs.inner.show(), self.bowl.solid.to(0.6), run_time=1.1)
        same = label(W["same"], 26).move_to([(X1 + X2) / 2, 1.75, 0])
        self.play(rs.outer.show(), self.fine.outer.hide(), FadeIn(same, shift=UP * 0.08), run_time=0.8)
        self.until_phrase("կիսագնդի ծավալը")
        v = [VGroup(tex("V", 50), icon("ball", 0.3)), tex("=", 50), VGroup(tex("V", 50), icon("cylinder", 0.27)), tex("-", 50), VGroup(tex("V", 50), icon("cone", 0.27))]
        for m in v[::2]:
            m[1].next_to(m[0], RIGHT, buff=0.06, aligned_edge=DOWN).shift(DOWN * 0.18)
        eq = self.three = VGroup(*v).arrange(RIGHT, buff=0.2)
        put(eq, PX, 0.75)
        self.play(FadeIn(eq, shift=UP * 0.08), run_time=0.8)
        self.finish_beat()
        self.leave(main, ring, same)
        self.leave_items(self.fine.inner, self.fine.outer, rs.inner, rs.outer, self.bowl.solid)

    # ================================================================ the cone is a third

    def b_cone_ask(self):
        self.beat("cone_ask")
        b = self.b
        self.until_phrase("Գլանի ծավալը")
        self.c1 = Cylinder(b, self.p1)
        v1 = VGroup(icon("cylinder", 0.3), tex(r"V=\pi\cdot 1^2\cdot 1=\pi", 42)).arrange(RIGHT, buff=0.3)
        put(v1, PX, 1.95)
        self.play(*self.clear(), self.c1.solid.show(), self.three.animate.move_to([PX + self.three.width / 2, 3.05, 0]), FadeIn(v1), run_time=0.8)
        self.until_phrase("Մնում է կոնը")
        self.k = Cone(b, self.p2)
        self.play(self.k.solid.show(), run_time=0.7)
        self.until_phrase("Իքս բարձրության վրա")
        self.z = Track(self, 0.62)
        self.sheet = Sheet(b, self.p2, lambda: self.z(), -2.9, -2.9)
        self.sheet.item.now()
        self.sheet.right.go(1.12, 0.9)
        self.scale.now(0), self.ticks.now(0)
        self.play(self.scale.show(), self.up.grow(), self.x_name.show(), self.zero.show(), self.one.show(), self.ticks.show(), run_time=0.8)
        self.until_phrase("իքս շառավղով շրջան")
        disc = Flat(b, self.p2, lambda: self.z(), lambda: self.z(), lambda: 0.0, (0, 0), 1.0)
        rad = b.seg(lambda: self.p2.at(0, 0, self.z()), lambda: self.p2.at(self.z(), 0, self.z()), INK, 4.2, band=TOP)
        name = self.num("x", lambda: self.p2.at(self.z() / 2, 0, self.z()), (0.0, 0.17), 36)
        self.play(disc.inside.show(), rad.grow(), name.show(), run_time=0.8)
        self.until_phrase("Գրեք այդ շրջանի մակերեսը")
        self.pq = self.asked("P(x)=", r"\pi x^2", 44, PX, 0.95, BLUE)
        self.play(FadeIn(self.pq[0], shift=UP * 0.08), FadeIn(self.pq[1], shift=UP * 0.08), run_time=0.6)
        self.until_phrase("գտեք կոնի ծավալը")
        self.vq = self.asked(r"V=\int_0^1 P(x)\,dx=", r"\frac{\pi}{3}", 44, PX, -0.05)
        self.ask = put(label(W["cone_v"], 27), PX, -1.15)
        self.play(FadeIn(self.vq[0], shift=UP * 0.08), FadeIn(self.vq[1], shift=UP * 0.08), FadeIn(self.ask), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.v1 = v1
        self.plane = [disc.inside, rad, name, self.sheet.item, self.up, self.x_name, self.scale, self.ticks, self.zero, self.one]
        self.pause("cone_ask", COMPUTE)

    def b_cone_answer(self):
        self.beat("cone_answer")
        b = self.b
        self.until_phrase("Պի բաժանած երեք")
        third = self.vq[2]
        self.play(FadeOut(self.vq[1]), FadeIn(third, scale=1.3), FadeOut(self.ask), run_time=0.6)
        self.until_phrase("Հատույթի մակերեսը")
        px = self.pq[2]
        self.z.go(0.92, 1.4), self.z.go(0.12, 2.6, 1.5), self.z.go(0.62, 1.6, 4.2)      # the area belongs to every height
        self.play(FadeOut(self.pq[1]), FadeIn(px, scale=1.2), run_time=0.6)
        self.until_phrase("իքս քառակուսու ինտեգրալը")
        calc = put(tex(r"\int_0^1\pi x^2\,dx=\Bigl[\frac{\pi x^3}{3}\Bigr]_0^1=\frac{\pi}{3}", 42), PX, -1.25)
        self.play(FadeIn(calc, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Եթե ստացաք կեսը")
        bad = put(tex(r"\int_0^1\pi x\,dx=\frac{\pi}{2}", 40), PX, -2.4)
        cross = cross_mark().next_to(bad, RIGHT, buff=0.3)
        self.play(FadeIn(bad), run_time=0.5)
        self.play(FadeIn(cross, scale=1.4), run_time=0.4)
        pk = self.pk = Place(b, X2, Y0, U)
        cup = self.cup = Cone(b, pk)
        self.play(*[i.hide() for i in self.plane], cup.vessel.show(), self.k.solid.hide(), run_time=0.5)
        # the cone becomes the cup, the empty bowl comes back, everything moves down to make room above the cylinder
        self.until_phrase("Ուրեմն երեք բաժակը")
        self.p1.go(0.9, y=-1.85)
        pk.go(0.9, x=X1, y=0.5)
        self.pb = Place(b, X2, -0.35, U)
        bowl = self.bowl = HalfBall(b, self.pb)
        self.play(*self.clear(), FadeOut(bad), FadeOut(cross), self.plate.item.hide(), bowl.vessel.show(), run_time=0.7)
        cup.water.now(), self.c1.water.now()
        self.wait(0.2)
        flows = []
        for i in range(3):
            cup.v = Track(self, 0.0)
            cup.v.go(CUP, 0.2)
            self.wait(0.2)
            flows.append(self.pour(cup, i * CUP, self.c1, 0.74, lambda: self.p1.at(0, 0, self.c1.v())))
            self.wait(0.75)
            flows[-1].now(0)
        cup.v, self.c1.v = Track(self, 0.0), Track(self, 1.0)
        three = label(W["cups"].format(3), 27).move_to([X1, -1.25, 0])
        self.play(FadeIn(three), run_time=0.3)
        self.until_phrase("Մեկը հանենք")
        self.c1.v.go(BOWL, 0.9)
        cup.v.go(CUP, 0.9)
        sub = put(tex(r"\pi-\frac{\pi}{3}=\frac{2\pi}{3}=2\cdot\frac{\pi}{3}", 44), PX, -2.4)
        self.play(FadeIn(sub, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("հենց դրանք են լցնում")
        run = Track(self, 0.0)
        run.go(BOWL, 1.8)
        bowl.water.now()
        self.c1.v, bowl.v = (lambda: BOWL - run()), (lambda: run())
        arc = b.line(lambda: np.array([[X1 + 1.15 + (X2 - X1 - 2.1) * s, 0.55 + 0.55 * np.sin(np.pi * s)] for s in np.linspace(0, 1, 30)]), INK, 4.0, 0.4)
        head = b.add(lambda a, _: [polygon(np.array([[X2 - 0.92, 0.46], [X2 - 1.2, 0.58], [X2 - 0.99, 0.77]]), INK, a)], LINES)
        two = label(W["cups"].format(2), 27).move_to([X2, -1.2, 0])
        self.play(arc.grow(), run_time=0.8)
        self.play(head.show(), FadeIn(two), run_time=0.5)
        self.until_phrase("Հիմա դա ապացուցված է")
        why = fit(label(W["why2"], 27), 6.6).move_to([(X1 + X2) / 2 - 0.2, -2.85, 0])
        self.play(FadeIn(why, shift=UP * 0.08), run_time=0.5)
        ok = check_mark(46).next_to(why, RIGHT, buff=0.2)
        self.leave(why)
        self.play(FadeIn(ok, scale=1.4), run_time=0.5)
        self.finish_beat()
        self.wait(1.0)
        self.leave(self.three, self.v1, self.pq[0], px, self.vq[0], third, calc, sub, three, two, ok)
        self.leave_items(self.c1.solid, self.c1.water, cup.vessel, cup.water, bowl.vessel, bowl.water, arc, head)

    # ================================================================ a half stays a half?

    def axes2(self):
        """Two dashed axes of rotation on the table."""
        b = self.b
        self.p1, self.p2 = Place(b, X1, Y0, U), Place(b, X2, Y0, U)
        return [b.seg(lambda p=p: p.at(0, 0, -0.12), lambda p=p: p.at(0, 0, 1.28), MUTED, 2.6, dashes=11, band=TOP) for p in (self.p1, self.p2)]

    def b_slip_ask(self):
        self.beat("slip_ask")
        b = self.b
        self.until_phrase("մի ուրիշ դատողություն")
        x0, x1 = PX - 0.25, PX + PW + 0.12
        paper = box(x1 - x0, 4.15).move_to([(x0 + x1) / 2, 1.42, 0])
        self.allow_overlap(paper)
        self.play(*self.clear(), *self.subtitle(None), FadeIn(paper), run_time=0.7)
        axes = self.turn_axes = self.axes2()
        lines = []
        ys = (2.95, 1.9, 0.85)
        for i, rows in enumerate(W["steps"]):
            n, t = tex(f"{i + 1}.", 36), words(rows, 25, buff=0.1)
            n.move_to([PX + 0.12, ys[i], 0])
            put(t, PX + 0.42, ys[i], PW - 1.0)
            n.set_y(t[0].get_y())
            lines.append(VGroup(n, t))
        rect, tri = Sweep(b, self.p1, [(0, 0), (1, 0), (1, 1), (0, 1)], fill=0.12), Sweep(b, self.p1, [(0, 0), (1, 1), (0, 1)], fill=0.36)
        self.play(axes[0].show(), rect.item.show(), run_time=0.6)
        self.until_phrase("Եռանկյունն ուղղանկյան կեսն է")
        self.play(tri.item.show(), FadeIn(lines[0], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Երկուսն էլ պտտենք")
        tri2 = Sweep(b, self.p2, [(0, 0), (1, 1), (0, 1)], fill=0.36)
        self.play(tri.item.hide(), tri2.item.show(), axes[1].show(), run_time=0.6)
        for s in (rect, tri2):
            s.trail.now()
            s.deg.go(360, 3.6)
        self.until_phrase("կստացվի գլան")
        self.play(FadeIn(lines[1], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("եռանկյունից՝ կոն")
        self.wait(max(0.05, self.cue("Կեսը մնում է կես") - 0.7))
        self.play(rect.full.show(), tri2.full.show(), run_time=0.6)
        self.until_phrase("Կեսը մնում է կես")
        claim = put(tex(r"V=\frac{\pi}{2}\ ?", 42), PX + 0.42, -0.1)
        self.play(FadeIn(lines[2], shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(claim), run_time=0.5)
        self.until_phrase("ինտեգրալը տվեց")
        real = put(VGroup(label(W["by_integral"], 26), tex(r"V=\frac{\pi}{3}", 42)).arrange(RIGHT, buff=0.25), PX, -1.25)
        self.play(FadeIn(real, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Ո՞ր քայլն է սխալ")
        self.play(*pulse(*[m[0] for m in lines], s=1.45), run_time=1.0)
        self.until_phrase("Դադար տվեք")
        self.paper = [paper, *lines, claim, real]
        self.turned = [rect.item, rect.trail, rect.full, tri2.item, tri2.trail, tri2.full]
        self.pause("slip_ask", THINK)

    def b_slip_answer(self):
        self.beat("slip_answer")
        b = self.b
        paper, l1, l2, l3, claim, real = self.paper
        self.until_phrase("Երրորդը")
        bad = cross_mark(0.17).move_to([PX + PW - 0.2, l3.get_y(), 0])
        good = [check_mark(40).move_to([PX + PW - 0.2, m.get_y(), 0]) for m in (l1, l2)]
        self.play(FadeIn(bad, scale=1.5), *[FadeIn(g) for g in good], run_time=0.6)
        self.until_phrase("Եռանկյունները հավասար են")
        near = Sweep(b, self.p1, [(0, 0), (1, 1), (0, 1)], cut=(0.0, 0.5, 0.5), fill=0.30)
        far = Sweep(b, self.p2, [(0, 0), (1, 0), (1, 1)], cut=(0.5, 1.0, 0.5), fill=0.30)
        names = [label(W[k], 25).move_to([x, 1.85, 0]) for k, x in (("near", X1), ("far", X2))]
        self.play(*[i.hide() for i in self.turned], near.item.show(), far.item.show(), *[FadeIn(n) for n in names], run_time=0.8)
        self.until_phrase("առանցքից հեռու կեսն")
        for s in (near, far):
            s.trail.now()
            s.deg.go(360, 3.4)
        self.wait(0.1)
        self.until_phrase("Կտրենք դրանք մեջտեղում")
        self.play(*[FadeOut(m) for m in (*self.paper, bad, *good)], near.trail.hide(), far.trail.hide(), run_time=0.6)
        for s in (near, far):
            s.deg = Track(self, 0.0)
            s.segment.now(0)
        cut = b.seg(lambda: self.p1.at(0, 0, 0.5) - [0.5, 0], lambda: self.p2.at(0, 0, 0.5) + [1.85, 0], MUTED, 2.2, dashes=26)
        self.play(near.segment.show(), far.segment.show(), cut.show(), run_time=0.6)
        halves = [self.num("1/2", lambda p=p, r=r: p.at(r, 0, 0.5), (0.0, up), 34) for p, r, up in ((self.p1, 0.27, 0.24), (self.p2, 0.75, -0.26))]
        self.play(*[h.show() for h in halves], run_time=0.5)
        self.until_phrase("Մոտիկը պտտվելիս")
        near.deg.go(360, 1.8)
        self.play(*[h.hide() for h in halves], run_time=0.4)
        f1 = Flat(b, self.p1, lambda: 0.5, lambda: 0.5, lambda: 0.0, (FX, FY1), FU)
        f2 = Flat(b, self.p2, lambda: 0.5, lambda: 1.0, lambda: 0.5, (FX, FY2), FU)
        self.until_phrase("պի բաժանած չորս մակերեսով")
        self.wait(max(0.05, near.deg.arrives - self.renderer.time))
        f1.copy.now()
        f1.k.go(1.0, 0.9)
        n1 = put(tex(r"\frac{\pi}{4}", 50, BLUE), NX + 0.15, FY1)
        self.play(FadeIn(n1), run_time=0.9)
        self.until_phrase("հեռուն՝ օղակ")
        far.deg.go(360, 1.8)
        self.wait(1.8)
        f2.copy.now()
        f2.k.go(1.0, 0.8)
        n2 = put(tex(r"\frac{3\pi}{4}", 50, BLUE), NX + 0.15, FY2)
        self.play(FadeIn(n2), run_time=0.7)
        self.until_phrase("երեք անգամ մեծ")
        times = tex(r"\times 3", 44).move_to([NX + 1.75, (FY1 + FY2) / 2, 0])
        way = b.line(lambda: np.array([[NX + 0.95 + 0.3 * np.sin(np.pi * s), FY1 - 0.1 + (FY2 - FY1 + 0.2) * s] for s in np.linspace(0, 1, 24)]), INK, 3.6)
        self.play(way.grow(), FadeIn(times), run_time=0.6)
        self.until_phrase("Կողքից երևացող պատկերն")
        k = 0.3
        r1 = VGroup(label(W["areas"], 24), icon("half_disc", k), tex(":", 40), icon("triangle", k), tex(r"\approx 1{,}57", 38)).arrange(RIGHT, buff=0.16)
        r2 = VGroup(label(W["volumes"], 24), icon("ball", k).rotate(np.pi), tex(":", 40), icon("cone", k), tex("=2", 38)).arrange(RIGHT, buff=0.16)
        put(r1, PX, -2.0), put(r2, PX, -2.75)
        self.play(FadeIn(r1, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(r2, shift=UP * 0.08), run_time=0.6)
        self.finish_beat()
        self.leave(*names, n1, n2, times, r1, r2)
        self.leave_items(near.item, far.item, near.segment, far.segment, cut, f1.copy, f2.copy, way, *self.turn_axes)

    # ================================================================ bodies of revolution

    def b_revolve(self):
        self.beat("revolve")
        b = self.b
        o, u = (-6.2, -0.1), 1.62
        f = lambda x: 0.78 + 0.3 * np.sin(2.3 * x - 0.4) + 0.05 * x
        v = Vase(b, o, u, f, 0.45, 3.55)
        ox = b.line(lambda: np.array([[o[0] - 0.4, o[1]], [o[0] + 4.15 * u, o[1]]]), MUTED, 2.4)
        oy = b.line(lambda: np.array([[o[0], o[1] - 0.4], [o[0], o[1] + 1.75 * u]]), MUTED, 2.4)
        tips = b.add(lambda a, _: [polygon(np.array([[o[0] + 4.15 * u + 0.16, o[1]], [o[0] + 4.15 * u - 0.05, o[1] + 0.08], [o[0] + 4.15 * u - 0.05, o[1] - 0.08]]), MUTED, a),
                                   polygon(np.array([[o[0], o[1] + 1.75 * u + 0.16], [o[0] + 0.08, o[1] + 1.75 * u - 0.05], [o[0] - 0.08, o[1] + 1.75 * u - 0.05]]), MUTED, a)], LINES)
        names = [self.num(s, np.array(p), (0, 0), 32, MUTED) for s, p in (("x", (o[0] + 4.15 * u + 0.1, o[1] - 0.3)), ("y", (o[0] - 0.26, o[1] + 1.75 * u)))]
        ab = [self.num(s, v.at(x, 0) + [dx, -0.28], (0, 0), 34) for s, x, dx in (("a", 0.45, -0.16), ("b", 3.55, 0.16))]
        self.play(*self.clear(), *[i.show() for i in (ox, oy, tips, *names)], v.figure.show(), v.graph.show(), *[m.show() for m in ab], run_time=0.8)
        c1 = put(tex(r"a\le x\le b,\quad 0\le y\le f(x)", 40), PX, 2.6)
        self.play(FadeIn(c1, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("ոչ բացասական ֆունկցիայի")
        c2 = put(label(W["f_ok"], 25), PX, 1.95)
        self.play(FadeIn(c2, shift=UP * 0.08), run_time=0.5)
        self.until_phrase("գրաֆիկի տակ ընկած պատկերը")
        v.body.now()
        v.deg.go(360, 2.0)
        self.play(*[m.hide() for m in ab], run_time=0.5)
        ab = [self.num(s, v.at(x, -v.f(x)), (0, -0.3), 34) for s, x in (("a", 0.45), ("b", 3.55))]      # the same names under the body
        self.until_phrase("Հատույթը շրջան է")
        v.x = Track(self, 0.8)
        v.x.go(3.1, 3.4, delay=0.4)
        rad = b.seg(lambda: v.at(v.x(), 0), lambda: v.at(v.x(), v.f(v.x())), INK, 4.2, band=TOP)
        r_name = self.num("f(x)", lambda: v.at(v.x(), v.f(v.x()) / 2), (0.78, 0.0), 34)
        self.play(v.section.show(), v.figure.hide(), *[m.show() for m in ab], run_time=0.5)
        self.play(rad.show(), r_name.show(), run_time=0.5)
        self.until_phrase("ուստի ինտեգրում ենք")
        g1 = put(tex(r"P(x)=\pi f(x)^2", 44, BLUE), PX, 0.85)
        g2 = put(tex(r"V=\pi\int_a^b f(x)^2\,dx", 48), PX + 0.2, -0.5)
        ring = framed(g2, 0.18)
        self.allow_overlap(ring)
        self.play(FadeIn(g1, shift=UP * 0.08), run_time=0.6)
        self.play(FadeIn(g2, scale=1.06), Create(ring), run_time=0.8)
        self.finish_beat()
        self.leave(c1, c2, g1, g2, ring)
        self.leave_items(ox, oy, tips, *names, *ab, v.graph, v.body, v.section, rad, r_name)

    # ================================================================ two crossed cylinders

    def b_task_ask(self):
        self.beat("task_ask")
        b = self.b
        self.head = put(label(W["your_turn"], 34), PX, 3.2)
        flat = [m for m in self.gone]
        self.gone = []
        self.play(*[FadeOut(m) for m in flat], FadeIn(self.head), run_time=0.7)
        c = self.x = Crossed(b, -2.7, -0.1, 1.36)
        self.until_phrase("պտտելով չի ստացվում")                         # the turned body goes with these words
        self.play(*self.clear(), run_time=0.8)
        self.until_phrase("Երկու գլանի առանցքները")
        L = c.LONG
        a1 = b.seg(lambda: c.at(-L - 0.35, 0, 0), lambda: c.at(L + 0.35, 0, 0), MUTED, 2.6, dashes=15, band=TOP)
        a2 = b.seg(lambda: c.at(0, -L - 0.35, 0), lambda: c.at(0, L + 0.35, 0), MUTED, 2.6, dashes=15, band=TOP)
        self.play(a1.show(), a2.show(), run_time=0.6)
        c.one.now()
        c.long1.go(L, 1.3)
        self.wait(1.0)
        c.two.now()
        c.long2.go(L, 1.3)
        self.until_phrase("երկուսի շառավիղն")
        r = b.seg(lambda: c.at(L, 0, 0), lambda: c.at(L, 0, 1), INK, 4.4, band=TOP)
        rn = self.num("1", lambda: c.at(L, 0, 0.45), (-0.17, 0.0), 36)
        rt = put(tex("r=1", 42), PX, 2.45)
        self.play(r.grow(), rn.show(), FadeIn(rt), run_time=0.7)
        self.until_phrase("Դրանց ընդհանուր մասը")
        com = put(words(W["common"], 25), PX, 1.6)
        self.play(FadeIn(com, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("երկու առանցքին էլ զուգահեռ")
        K = c.REACH * L
        corner = lambda z: c.at(-K, -K, z)                               # the corner of the sheet at the far left
        rail = b.seg(lambda: corner(-1), lambda: corner(1.02), MUTED, 2.6)
        tick = b.add(lambda a, _: [stroke(np.array([corner(z) - [0.08, 0], corner(z) + [0.08, 0]]), MUTED, 2.4, a) for z in (-1, 0, 1)], LINES)
        nums = [self.num(s, lambda z=z: corner(z), (-0.27, 0.0), 30, MUTED) for s, z in (("-1", -1), ("0", 0), ("1", 1))]
        c.x = Track(self, 1.25)
        c.x.go(0.6, 1.5)
        self.play(c.sheet.show(), run_time=0.7)
        self.until_phrase("առանցքներից իքս բարձրության")
        up = b.measure(lambda: corner(0) + [0.16, 0], lambda: corner(c.x()) + [0.16, 0], INK, 3.4)
        x_name = self.num("x", lambda: corner(c.x() / 2), (0.4, 0.0), 38)
        rng = put(tex(r"-1\le x\le 1", 40), PX, 0.75)
        self.play(rail.show(), tick.show(), *[n.show() for n in nums], up.grow(), x_name.show(), FadeIn(rng), r.hide(), rn.hide(), run_time=0.8)
        self.until_phrase("Ի՞նչ պատկեր")
        ask = put(label(W["figure"], 29), PX, -0.55)
        self.play(FadeIn(ask, shift=UP * 0.08), run_time=0.6)
        self.until_phrase("Դադար տվեք")
        self.leave(rt, com, rng)
        self.leave_items(a1, a2)
        self.figure = ask
        self.scale2 = [rail, tick, *nums, up, x_name]
        self.pause("task_ask", THINK)

    def b_square_ask(self):
        self.beat("square_ask")
        b, c = self.b, self.x
        self.until_phrase("Քառակուսի։")
        word = put(label(W["square"], 34), PX, -1.3)
        self.play(FadeIn(word, scale=1.1), run_time=0.5)
        self.until_phrase("ամեն գլանից կտրում է")
        self.play(c.strip1.show(), c.two.to(0.35), run_time=0.7)
        self.wait(0.5)
        self.play(c.strip2.show(), c.one.to(0.35), c.two.to(0.35), run_time=0.7)
        self.until_phrase("դրանք խաչվում են")
        home, size = np.array([2.6, 1.2]), 1.13
        self.fly = Track(self, 0.0)

        def flat(a, _):
            """The square on its way to the right column: it turns to us; its size follows the height of the plane."""
            k, w = float(smooth(self.fly())), c.half()
            q = np.array([(-w, -w), (w, -w), (w, w), (-w, w)])
            start = c.on(np.column_stack([q, np.full(4, c.x())]))
            pts = (1 - k) * start + k * (home + size * q)
            return [polygon(pts, BLUE, 0.60 * a), stroke(pts, BLUE, 3.2, a, closed=True)]
        self.flat = b.add(flat, TOP)
        self.play(c.square.show(), run_time=0.5)
        self.flat.now()
        self.fly.go(1.0, 1.2)
        self.play(*self.clear(self.figure, word), run_time=0.7)
        self.until_phrase("Մարմնի մեջ տեղավորվում է")
        self.play(c.common.show(), c.one.to(0.0), c.two.to(0.0), c.strip1.hide(), c.strip2.hide(), run_time=0.7)
        self.until_phrase("մեկ շառավղով գունդ")
        self.play(c.ball.show(), run_time=0.7)
        c.x.go(0.15, 1.4), c.x.go(0.6, 1.3, 1.45)                        # "at every height"
        self.until_phrase("ներգծված շրջանն է")
        circ = self.circ = b.add(lambda a, _: [stroke(home + size * c.half() * np.column_stack([np.cos(t), np.sin(t)]), INK, 3.6, a)
                                               for t in (np.linspace(0, 2 * np.pi, 73),)], TOP)
        rad = b.seg(lambda: home, lambda: home + size * c.half() * np.array([np.cos(0.6), np.sin(0.6)]), INK, 4.0, band=TOP)
        rho = self.num(r"\rho", lambda: home + 0.5 * size * c.half() * np.array([np.cos(0.6), np.sin(0.6)]), (-0.1, 0.2), 38)
        side = self.num(r"2\rho", lambda: home + size * np.array([0, -c.half()]), (0.0, -0.3), 38)
        self.play(circ.show(), c.disc.show(), rad.grow(), rho.show(), side.show(), run_time=0.8)
        self.until_phrase("երկու թաս է")
        vb = VGroup(icon("sphere", 0.24), tex(r"=2\cdot\frac{2\pi}{3}=\frac{4\pi}{3}", 38)).arrange(RIGHT, buff=0.14)
        vb.add_to_back(tex("V", 42).next_to(vb[0], LEFT, buff=0.05))
        put(vb, 3.95, 1.75, 2.95)
        self.play(FadeIn(vb, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Որքա՞ն է ամբողջ")
        self.vq = VGroup(tex("V", 48), icon("crossed", 0.26), tex("=", 48), tex("?", 48)).arrange(RIGHT, buff=0.16)
        self.vq[1].next_to(self.vq[0], RIGHT, buff=0.06)
        put(self.vq, 3.95, 0.55, 2.8)
        self.hint = put(label(W["hint"], 27), PX, -1.0)
        self.play(FadeIn(self.vq, shift=UP * 0.08), run_time=0.5)
        self.play(FadeIn(self.hint), run_time=0.5)
        self.until_phrase("Դադար տվեք")
        self.vb = vb
        self.marks = [rad, rho, side]
        self.pause("square_ask", COMPUTE)

    def b_task_answer(self):
        self.beat("task_answer")
        c = self.x
        self.until_phrase("Տասնվեց երրորդ")
        ans = tex(r"\frac{16}{3}", 50).next_to(self.vq[2], RIGHT, buff=0.16)
        self.play(FadeOut(self.vq[3]), FadeIn(ans, scale=1.3), FadeOut(self.hint), run_time=0.6)
        self.until_phrase("Ամեն բարձրության վրա")
        c.x.go(0.93, 1.3)
        c.x.go(-0.5, 2.4, delay=1.35)
        rel = put(tex(r"\pi\rho^2=\frac{\pi}{4}\,(2\rho)^2", 42), PX, -0.85)
        self.play(FadeIn(rel, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("բազմապատկած նույն թվով")
        px = VGroup(tex("P", 42), icon("sphere", 0.17), tex(r"(x)=\frac{\pi}{4}\,P", 42), icon("crossed", 0.17), tex("(x)", 42)).arrange(RIGHT, buff=0.05)
        rng = tex(r"-1\le x\le 1", 30, MUTED)
        line2 = put(VGroup(px, rng).arrange(RIGHT, buff=0.35), PX, -1.8)
        self.play(FadeIn(line2, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("ծավալներն էլ նույն կապն")
        line3 = VGroup(tex(r"\frac{4\pi}{3}=\frac{\pi}{4}\,V", 44), icon("crossed", 0.2)).arrange(RIGHT, buff=0.06)
        put(line3, PX, -2.75)
        self.play(FadeIn(line3, shift=UP * 0.08), run_time=0.7)
        self.until_phrase("բաժանում ենք")
        div = self.division()
        put(div, PX + 2.95, -2.75, 2.45)
        self.play(FadeIn(div, shift=LEFT * 0.1), run_time=0.7)
        slashes = [Line(m.get_corner(DOWN + LEFT) + 0.05 * (DOWN + LEFT), m.get_corner(UP + RIGHT) + 0.05 * (UP + RIGHT), color=INK, stroke_width=3.5) for m in self.pis]
        self.allow_overlap(*slashes)
        self.until_phrase("պին կրճատվում է")
        self.play(*[Create(s) for s in slashes], run_time=0.6)
        self.until_phrase("մարմնի ծավալում պի չկա")
        ring = framed(VGroup(self.vq[:3], ans), 0.16)
        self.allow_overlap(ring)
        self.play(Create(ring), run_time=0.7)
        self.finish_beat()
        self.wait(1.5)
        self.leave(self.head, self.vb, self.vq[0], self.vq[1], self.vq[2], ans, rel, line2, line3, div, *slashes, ring)
        self.leave_items(c.common, c.ball, c.sheet, c.square, c.disc, self.flat, self.circ, *self.marks, *self.scale2)

    def division(self, size=44):
        """V = 4 pi/3 · 4/pi = 16/3 with the two letters pi as pieces of their own (self.pis)."""
        def frac(top, low):
            n, d = row_of(*[tex(s, size) for s in top], buff=0.05), row_of(*[tex(s, size) for s in low], buff=0.05)
            bar = Line([0, 0, 0], [max(n.width, d.width) + 0.12, 0, 0], color=INK, stroke_width=2.4)
            n.next_to(bar, UP, buff=0.1), d.next_to(bar, DOWN, buff=0.1)
            return VGroup(n, bar, d)
        a, c, e = frac(("4", r"\pi"), ("3",)), frac(("4",), (r"\pi",)), frac(("16",), ("3",))
        g = VGroup(a, tex(r"\cdot", size), c, tex("=", size), e).arrange(RIGHT, buff=0.14)
        first = tex(r"V=", size).next_to(a[1], LEFT, buff=0.14)
        for m in (a, c, e):
            m.shift(UP * (first.get_y() - m[1].get_y()))
        self.pis = [a[0][1], c[2][0]]
        return VGroup(first, g)

    # ================================================================ takeaway, the open question

    def card_rows(self, big=True):
        """The rows of the takeaway card: (small picture, words and formulas). big: the full card, else the small one of the last frame."""
        s, m, u = (27, 37, 0.42) if big else (SMALL, 32, 0.3)
        gray = 23 if big else 20.5
        cut = VGroup(icon("ball", u), shape(ell(0.8, 0.6, u), BLUE, 2.6, 0.6).shift(DOWN * 0.0))
        cut[1].move_to(cut[0].get_center() + np.array([0, 0.08 * u / 0.42 * 1.2, 0]))
        t = np.linspace(0, 2 * np.pi, 49)
        circle = lambda r: r * np.column_stack([np.cos(t), np.sin(t)])
        disc = shape(0.8 * u * circle(0.8), BLUE, 2.4, 0.6)
        ring = VGroup(shape(0.8 * u * circle(1.0), BLUE, 2.4, 0.6), shape(0.8 * u * circle(0.6), BLUE, 2.4, 1.0, BG))
        pair = VGroup(disc, ring).arrange(RIGHT, buff=0.12)
        x = np.linspace(-1, 1, 24)
        y = 0.55 + 0.18 * np.sin(2.6 * x + 0.5)
        vase = VGroup(shape(u * np.concatenate([np.column_stack([x, y]), np.column_stack([x, -y])[::-1]]), fill=0.14),
                      shape(u * np.array([[-1.25, 0], [1.25, 0]]), MUTED, 2.2, closed=False))
        cross = icon("crossed", u)
        eq = lambda q: tex(q, m)
        if big:
            r1 = VGroup(row_of(label(CARD[0], s), eq(r"V=\int_a^b P(x)\,dx"), buff=0.35), label(CARD_P, gray, MUTED), label(" ".join(W["nested"]), SMALL - 1, MUTED))
            r2 = VGroup(row_of(label(CARD[1] + " " + CARD[2], s)), row_of(eq(r"P_1(x)=P_2(x)\ \Rightarrow\ V_1=V_2"), label(CARD_SAME, gray, MUTED), buff=0.35))
            r3 = VGroup(row_of(label(CARD[3], s), eq(r"V=\pi\int_a^b f(x)^2\,dx"), label(CARD_F, gray, MUTED), buff=0.35))
            r4 = VGroup(label(CARD[4] + " " + CARD[5], s))
        else:
            r1 = VGroup(label(CARD[0], s), eq(r"V=\int_a^b P(x)\,dx"), label(CARD_P, gray, MUTED))
            r2 = VGroup(label(CARD[1], s), label(CARD[2], s), label(CARD_SAME, gray, MUTED))
            r3 = VGroup(row_of(label(CARD[3], s), eq(r"V=\pi\int_a^b f(x)^2\,dx"), buff=0.25), label(CARD_F, gray, MUTED))
            r4 = VGroup(label(CARD[4], s), label(CARD[5], s))
        for r in (r1, r2, r3, r4):
            r.arrange(DOWN, buff=0.09, aligned_edge=LEFT)
        return [(cut, r1), (pair, r2), (vase, r3), (cross, r4)]

    def b_takeaway(self):
        self.beat("takeaway")
        frame = box(13.0, 6.3, MUTED).move_to([0, 0.3, 0])
        self.allow_overlap(frame)
        rows = self.card_rows()
        for (pic, text), y in zip(rows, (2.35, 0.65, -0.8, -2.1)):
            pic.move_to([-5.55, y, 0])
            put(text, -4.6, y, 10.7)
        self.play(*self.clear(), FadeIn(frame), run_time=0.55)
        self.until_phrase("Ծավալը հատույթի մակերեսի")
        first = framed(rows[0][1], 0.11)
        self.allow_overlap(first)
        self.play(FadeIn(rows[0][0]), FadeIn(rows[0][1], shift=UP * 0.08), run_time=0.7)
        self.play(Create(first), run_time=0.7)
        self.until_phrase("Եթե բոլոր բարձրությունների")
        self.play(FadeIn(rows[1][0]), FadeIn(rows[1][1], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Պտտելիս կարևոր է")
        self.play(FadeIn(rows[2][0]), FadeIn(rows[2][1], shift=UP * 0.08), run_time=0.7)
        self.until_phrase("Հարթությունն ընտրեք")
        self.play(FadeIn(rows[3][0]), FadeIn(rows[3][1], shift=UP * 0.08), run_time=0.7)
        self.finish_beat()
        self.big = [frame, first, *[m for r in rows for m in r]]

    def b_closing(self):
        self.beat("closing")
        self.until_phrase("Մի հարց տանը")
        x0, x1 = -6.85, -0.45
        frame = box(x1 - x0, 5.75, MUTED).move_to([(x0 + x1) / 2, 0.35, 0])
        self.allow_overlap(frame)
        rows = self.card_rows(False)
        for (pic, text), y in zip(rows, (2.35, 0.85, -0.6, -1.95)):
            pic.move_to([x0 + 0.62, y, 0])
            put(text, x0 + 1.22, y, x1 - x0 - 1.45)
        x = 0.05
        home = put(label(W["home"], 29), x, 3.05, 6.8)
        self.play(*[FadeOut(m) for m in self.big], run_time=0.5)
        self.play(FadeIn(frame), *[FadeIn(m) for r in rows for m in r], FadeIn(home), run_time=0.7)
        self.until_phrase("պատասխանը գրեք մեկնաբանություններում")
        say = put(label(W["comments"], SMALL + 1, MUTED), x, -2.42, 6.8)
        self.play(FadeIn(say), run_time=0.6)
        self.until_phrase("Գնդի կենտրոնով")
        ball, p, h = drilled(self.b, 3.1, 0.72, 1.7)
        full = self.b.add(lambda a, _: [polygon(p.at() + 1.7 * _BIG, INK, 0.13 * a), stroke(p.at() + 1.7 * _BIG, INK, 3.2, a)])
        axis = self.b.seg(lambda: p.at(0, 0, -1.2), lambda: p.at(0, 0, 1.2), MUTED, 2.6, dashes=17, band=TOP)
        self.play(full.show(), run_time=0.8)
        self.until_phrase("գլանաձև անցք")
        self.play(ball.show(), full.hide(), run_time=0.7)
        self.play(axis.show(), run_time=0.5)
        self.until_phrase("վեց սանտիմետր")
        r = 0.5
        arrow = self.b.measure(lambda: p.at(r, 0, h) + [0.0, 0.0], lambda: p.at(r, 0, -h), INK, 3.8, 0.17)
        cm = self.b.tag(label(W["cm"], 25), lambda: p.at(r, 0, 0), (0.44, 0.0))
        self.play(arrow.grow(), cm.show(), run_time=0.8)
        self.until_phrase("Որքա՞ն է մնացած")
        ask = put(words(W["left"], 27), x, -1.72, 6.8)
        self.play(FadeIn(ask, shift=UP * 0.08), run_time=0.7)
        self.wait(0.6)
        src = put(label(W["source"], 18, MUTED), x, -2.84, 6.8)
        self.play(FadeIn(src), run_time=0.6)
        self.finish_beat()
        self.wait(2.0)
