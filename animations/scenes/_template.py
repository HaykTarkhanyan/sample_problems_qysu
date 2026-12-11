"""Template: distribution function F(x) = P(xi < x) of a discrete random variable (left-continuous steps).

Copy this file to scenes/<topic>.py, rename the class, keep the palette and the helpers (AUTHORING.md).

Check while writing (from animations/, 14 s of video; 24 s render at -ql on this laptop, 2026-11-24):
    uv run python tools/render_check.py scenes/_template.py TemplateScene
Final render (720p30; about 6-7 s of render per second of video):
    uv run manim -qm --disable_caching scenes/_template.py TemplateScene
"""
import json
import os
from itertools import accumulate
from pathlib import Path

import numpy as np
from manim import (
    DOWN, LEFT, RIGHT, UP, Axes, Circle, Create, DashedLine, Dot, FadeIn, FadeOut, Indicate, LaggedStart, Line,
    MarkupText, MathTex, Rectangle, Scene, SingleStringMathTex, Text, VGroup, VMobject, Wait, config, logger,
)

# House palette (AUTHORING.md): the same values in every scene
BG = "#1b2430"
INK = "#e8ecf1"
MUTED = "#8d99a6"
BLUE = "#6f9bff"    # lighter versions of the site's blue / red / orange, readable on BG
RED = "#ff5c6a"
ORANGE = "#f2a800"
FONT = "Arial"      # has Armenian glyphs on Windows

config.background_color = BG
MAX_W = config.frame_width - 1.0  # widest row allowed: 0.5 units of margin on each side


def label(text, size=26, color=INK):
    """Armenian (or Latin) text. Always Text with Arial; Armenian never goes into MathTex."""
    return Text(text, font=FONT, font_size=size, color=color)


def fit(mob, max_width=MAX_W):
    """Shrink a mobject that is wider than max_width (long captions), never enlarge."""
    if mob.width > max_width:
        mob.scale_to_fit_width(max_width)
    return mob


def title(text):
    return fit(label(text, 34)).to_edge(UP, buff=0.35)


def caption(*parts):
    """One bottom caption row from Text and MathTex parts (Text 24 sits well next to MathTex 34)."""
    return fit(VGroup(*parts).arrange(RIGHT, buff=0.2)).to_edge(DOWN, buff=0.4)


def describe(mob):
    """Class name plus the first text or TeX string inside, for warnings."""
    for m in mob.get_family():
        s = getattr(m, "original_text", None) or getattr(m, "tex_string", None)
        if s:
            return f"{type(mob).__name__} {s[:30]!r}"
    return type(mob).__name__


# ---------------------------------------------------------------- layout check (tools/layout_check.py)
# Owner, 2026-12-12, after five drafts of the 100 prisoners video: "the overlap and overall visual check" is what
# matters most. Overlaps had been found only by eye on contact sheets, and some were missed (a formula box on a
# crossed ring, "= 31.5%" running into an axis title). With HOUSE_LAYOUT=1 every play() that moves something is
# followed by these checks, between different top-level mobjects of the scene (parts of one group, such as a box
# and its number, are meant to overlap):
#   text-text      two texts' boxes overlap;
#   line-in-text   a line or curve passes through a text's box (at least 2 points sampled along it);
#   line-in-frame  a line or curve enters an unfilled rectangle that frames a text (SurroundingRectangle etc.).
# Mobjects dimmed below VISIBLE (opacity) are background and not checked. Each pair is reported once.
LAYOUT_ENV = "HOUSE_LAYOUT"            # "1": run the overlap checks (they add about 0.05 s per play)
LAYOUT_OUT_ENV = "HOUSE_LAYOUT_OUT"    # a path: write every finding and the beat starts there as JSON at the end
VISIBLE = 0.3
SAMPLE_STEP = 0.04                     # spacing of the points sampled along curves, scene units
TEXT_TYPES = (Text, MarkupText, SingleStringMathTex)
_BERNSTEIN = {}


def _bernstein(k):
    """k evenly spaced t values of the cubic Bernstein basis, shape (k, 4)."""
    if k not in _BERNSTEIN:
        t = np.linspace(0, 1, k)[:, None]
        _BERNSTEIN[k] = np.hstack([(1 - t) ** 3, 3 * (1 - t) ** 2 * t, 3 * (1 - t) * t ** 2, t ** 3])
    return _BERNSTEIN[k]


def _samples(m):
    """Points along a VMobject's cubic curves, about SAMPLE_STEP apart, shape (n, 2)."""
    n = len(m.points) // 4 * 4
    P = m.points[:n, :2].reshape(-1, 4, 2)
    poly = np.linalg.norm(np.diff(P, axis=1), axis=2).sum(axis=1)
    k = int(np.clip(np.ceil(poly.max() / SAMPLE_STEP) + 1, 2, 400))
    return np.einsum("tj,cjd->ctd", _bernstein(k), P).reshape(-1, 2)


def _box(m):
    pts = m.get_all_points()
    return np.array([pts[:, 0].min(), pts[:, 0].max(), pts[:, 1].min(), pts[:, 1].max()])


def _layout_parts(top):
    """The outermost visible texts of one top-level mobject, and its other visible curves."""
    texts, shapes = [], []
    stack = [top]
    while stack:
        m = stack.pop()
        if getattr(m, "layout_ok", False):            # a helper class whose overlaps are always intended (a slip on
            continue                                   # its box): set `layout_ok = True` on the class
        if isinstance(m, TEXT_TYPES):
            glyphs = m.family_members_with_points()
            if glyphs and max(g.get_fill_opacity() for g in glyphs) > VISIBLE:
                texts.append(m)
            continue
        if isinstance(m, VMobject) and len(m.points) >= 4 and (
                m.get_fill_opacity() > VISIBLE or (m.get_stroke_width() > 0 and m.get_stroke_opacity() > VISIBLE)):
            shapes.append(m)
        stack.extend(m.submobjects)
    return texts, shapes


def _name(m):
    s = getattr(m, "original_text", None) or getattr(m, "tex_string", None)
    return f"{type(m).__name__} {s[:40]!r}" if s else type(m).__name__


class HouseScene(Scene):
    """Logs a manim WARNING (render_check reports it) when a mobject ends an animation outside the frame, once
    per mobject. The pixel check in render_check cannot see content that is entirely off-screen; this can.
    With HOUSE_LAYOUT=1 it also reports overlaps (see the comment above; tools/layout_check.py runs it)."""

    def allow_overlap(self, *mobs, beat=False):
        """Mark mobjects whose overlaps are intended (a label placed on a line on purpose): not reported. With
        beat=True only until the current narration beat ends (boxes crowded on a ring in one beat only)."""
        if beat:
            ok = self.__dict__.setdefault("_overlap_ok_beat", {}).setdefault(getattr(self, "_key", None), set())
        else:
            ok = self.__dict__.setdefault("_overlap_ok", set())
        for mob in mobs:
            ok.update(id(m) for m in mob.get_family())

    def _finding(self, kind, text, **extra):
        findings = self.__dict__.setdefault("_layout_findings", [])
        findings.append({"kind": kind, "play": self.renderer.num_plays, "t": round(self.renderer.time, 3),
                         "beat": getattr(self, "_key", None), **extra})
        logger.warning(f"{kind} after play {self.renderer.num_plays} at {self.renderer.time:.1f} s: {text}")

    def play(self, *args, **kwargs):  # wait() goes through play() too
        super().play(*args, **kwargs)
        w, h = config.frame_width / 2 + 1e-3, config.frame_height / 2 + 1e-3
        warned = self.__dict__.setdefault("_warned_off_frame", set())
        for mob in self.mobjects:
            x0, x1, y0, y1 = mob.get_left()[0], mob.get_right()[0], mob.get_bottom()[1], mob.get_top()[1]
            if (x0 < -w or x1 > w or y0 < -h or y1 > h) and id(mob) not in warned:
                warned.add(id(mob))
                self._finding("outside the frame",
                              f"{describe(mob)} spans x {x0:.2f}..{x1:.2f}, y {y0:.2f}..{y1:.2f} (frame is x, y "
                              f"within +-{w:.2f}, +-{h:.2f})", a=describe(mob), box_a=[x0, x1, y0, y1])
        if os.environ.get(LAYOUT_ENV) == "1":
            key = getattr(self, "_key", None)
            beats = self.__dict__.setdefault("_layout_beats", [])
            if key is not None and (not beats or beats[-1]["key"] != key):
                beats.append({"key": key, "t": round(getattr(self, "_t0", self.renderer.time), 3)})
            if not all(isinstance(a, Wait) for a in args):
                self._check_overlaps()

    def _check_overlaps(self):
        seen = self.__dict__.setdefault("_overlaps_seen", set())
        ok = self.__dict__.get("_overlap_ok", set()) | self.__dict__.get("_overlap_ok_beat", {}).get(
            getattr(self, "_key", None), set())
        texts, shapes = [], []            # (top-level index, mobject, box or samples)
        for i, top in enumerate(self.mobjects):
            ts, ss = _layout_parts(top)
            texts += [(i, t, _box(t)) for t in ts if id(t) not in ok]
            shapes += [(i, s, _samples(s)) for s in ss if id(s) not in ok]
        tops_by_index = self.mobjects
        if not texts:
            return

        def report(rule, a, b, j, box_a, box_b):
            top = tops_by_index[j]                                      # one finding per object, not per stroke
            pair = (rule, id(a), id(top))
            if pair not in seen:
                seen.add(pair)
                name_b = _name(b) if b is top else f"{_name(b)} of {describe(top)}"
                self._finding("overlap", f"{rule}: {_name(a)} and {name_b}", rule=rule, a=_name(a), b=name_b,
                              box_a=[float(v) for v in box_a], box_b=[float(v) for v in box_b])

        boxes = np.array([b for _, _, b in texts])
        tops = np.array([i for i, _, _ in texts])
        inner = boxes + np.array([0.02, -0.02, 0.02, -0.02])          # touching edges are fine
        for k, (i, t, b) in enumerate(texts):                          # text-text
            hit = ((inner[:, 0] < inner[k, 1]) & (inner[:, 1] > inner[k, 0]) & (inner[:, 2] < inner[k, 3])
                   & (inner[:, 3] > inner[k, 2]) & (tops != i))
            for j in np.nonzero(hit)[0]:
                if j > k:
                    report("text-text", t, texts[j][1], texts[j][0], b, boxes[j])
        # boxes a line must not cross: each text shrunk a little (an arrow may end at its label), and each unfilled
        # rectangle that frames a text of the scene, shrunk a little (its own stroke is on the edge)
        regions = []
        for i, t, b in texts:
            s = min(0.05, 0.15 * (b[3] - b[2]))
            regions.append(("line-in-text", i, t, b + np.array([s, -s, s, -s])))
        for i, s_mob, smp in shapes:
            if isinstance(s_mob, Rectangle) and s_mob.get_fill_opacity() < 0.1:
                fb = _box(s_mob)
                if np.any((boxes[:, 0] >= fb[0]) & (boxes[:, 1] <= fb[1]) & (boxes[:, 2] >= fb[2])
                          & (boxes[:, 3] <= fb[3])):
                    regions.append(("line-in-frame", i, s_mob, fb + np.array([0.04, -0.04, 0.04, -0.04])))
        for rule, i, owner, r in regions:
            for j, s_mob, smp in shapes:
                if j == i or s_mob is owner:
                    continue
                inside = ((smp[:, 0] > r[0]) & (smp[:, 0] < r[1]) & (smp[:, 1] > r[2]) & (smp[:, 1] < r[3]))
                if inside.sum() >= 2:
                    report(rule, owner, s_mob, j, r, _box(s_mob))

    def tear_down(self):
        super().tear_down()
        out = os.environ.get(LAYOUT_OUT_ENV)
        if out:
            Path(out).write_text(json.dumps({"findings": self.__dict__.get("_layout_findings", []),
                                             "beats": self.__dict__.get("_layout_beats", []),
                                             "end": round(self.renderer.time, 3)}, ensure_ascii=False, indent=1),
                                 encoding="utf-8")


XS = [1, 2, 3]                # values of xi
PS = [0.2, 0.5, 0.3]          # their probabilities
CUM = [0.0, *accumulate(PS)]  # F on (-inf, 1], (1, 2], (2, 3], (3, +inf): 0; 0,2; 0,7; 1


class TemplateScene(HouseScene):
    def construct(self):
        head = title("Բաշխման ֆունկցիա")
        axes = Axes(x_range=[-0.5, 4.2, 1], y_range=[0, 1.15, 0.5], x_length=9, y_length=4,
                    tips=False, axis_config={"color": MUTED, "include_ticks": False})
        axes.next_to(head, DOWN, buff=0.5)
        x_name = MathTex("x", color=MUTED).next_to(axes.x_axis.get_end(), RIGHT, buff=0.15)
        f_name = MathTex("F(x)", color=BLUE).next_to(axes.y_axis.get_end(), RIGHT, buff=0.15)
        x_nums = VGroup(*[MathTex(str(x), font_size=30, color=MUTED).next_to(axes.c2p(x, 0), DOWN, buff=0.15)
                          for x in XS])
        y_nums = VGroup(*[MathTex(t, font_size=30, color=MUTED).next_to(axes.c2p(0, y), LEFT, buff=0.15)
                          for t, y in [("0{,}2", 0.2), ("0{,}7", 0.7), ("1", 1.0)]])

        self.play(FadeIn(head), Create(axes), FadeIn(x_name), FadeIn(f_name), FadeIn(x_nums), FadeIn(y_nums),
                  run_time=1.2)

        # 1) the random variable
        cap = caption(label("Պատահական մեծություն՝", 24),
                      MathTex(r"P(\xi=1)=0{,}2;\ P(\xi=2)=0{,}5;\ P(\xi=3)=0{,}3", font_size=34, color=INK))
        self.play(FadeIn(cap), run_time=0.8)
        self.wait(2.0)

        # 2) F(x) = P(xi < x): constant between the values, jumps by P(xi = x_k) at x_k
        edges = [-0.5, *XS, 4.2]
        steps = VGroup(*[Line(axes.c2p(a, c), axes.c2p(b, c), color=BLUE, stroke_width=5)
                         for a, b, c in zip(edges[:-1], edges[1:], CUM)])
        filled = VGroup(*[Dot(axes.c2p(x, c), radius=0.07, color=BLUE) for x, c in zip(XS, CUM[:-1])])
        hollow = VGroup(*[Circle(radius=0.07, color=BLUE, stroke_width=3).set_fill(BG, opacity=1)
                          .move_to(axes.c2p(x, c)) for x, c in zip(XS, CUM[1:])])
        jumps = VGroup(*[DashedLine(axes.c2p(x, lo), axes.c2p(x, hi), color=MUTED, stroke_width=2,
                                    dash_length=0.08) for x, lo, hi in zip(XS, CUM[:-1], CUM[1:])])
        cap2 = caption(label("Բաշխման ֆունկցիա՝", 24), MathTex(r"F(x)=P(\xi<x)", font_size=34, color=INK))
        self.play(FadeOut(cap), FadeIn(cap2), run_time=0.8)  # cross-fade captions; Transform garbles glyphs
        self.play(LaggedStart(*[Create(s) for s in steps], lag_ratio=0.4), run_time=2.0)
        self.play(FadeIn(jumps), FadeIn(filled, scale=0.5), FadeIn(hollow, scale=0.5), run_time=0.8)
        self.wait(2.0)

        # 3) left-continuous: at x = 2 the value is the lower one
        cap3 = caption(label("Ձախից անընդհատ է՝", 24), MathTex(r"F(2)=P(\xi<2)=0{,}2", font_size=34, color=INK))
        self.play(FadeOut(cap2), FadeIn(cap3), run_time=0.8)
        self.play(Indicate(filled[1], color=ORANGE, scale_factor=2.0), run_time=1.2)
        self.wait(2.5)
