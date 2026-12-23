"""Test shot of the video "can evidence make a judge less certain?" (information_theory/evidence/BRIEF.md): 29.6 s, silent.

The entropy curve with the old point at 1/6. A clue splits it: one new point climbs, one falls, and the average lies on
the segment between them, straight under the old point; the RED gap is what the clue gives. The ends slide to the clue
that tells everything and back to the clue that tells nothing. Then the camera turns, and the curve is the front edge of a
dome: three suspects, a new start point, the same split.

One camera path. Every picture is a function of one clock, so a frame does not depend on the frames before it and
split_render may cut the shot anywhere.

Stills of chosen moments (from animations/, about 6 s plus 0.2 s each; writes media/evi/<name>.png):
    python tools/non_essential/with_lock.py <venv python> scenes/evidence_hero.py --name look 1 5.5 12 18 26
Draft (480p15, about 2 min on the laptop):
    python tools/non_essential/with_lock.py <venv python> tools/render_check.py scenes/evidence_hero.py EvidenceHero
Final: 1080p60 on Google Cloud, quality=h (cloud/README.md): 2 min of rendering on c2d-highcpu-4 with split=3.
"""
import argparse
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import DOWN, LEFT, RIGHT, MathTex, ValueTracker, VGroup, config, linear  # noqa: E402

from _la3d import Glyphs, HouseScene, Pool, SpaceMixin, View, label, number_text  # noqa: E402
from evidence_stage import (  # noqa: E402
    BIT, BLUE, INK, MUTED, ORANGE, RED, ROUND, SIDE, Dome, InkPool, circle, disc, entropy, glowing, ground, lift, normals, polygon,
    ramp, section, smooth, spark, stroke, track,
)

# soft glows on a dark ground show blocks with manim's default (x264, crf 23), and every play starts with a key frame: with
# crf 13 still words change there by up to 38 of 255 levels, with the same quality for all frame types by 4 (measured)
config.video_encoder_options = {**config.video_encoder_options, "crf": "10", "aq-mode": "3",
                                "x264-params": "ipratio=1.0:pbratio=1.0"}

# ---------------------------------------------------------------- the data
P0 = 1 / 6                                                           # the old probability of guilt
START, UP_, CORNER = np.array([4, 1, 1]) / 6, np.ones(3) / 3, np.array([1.0, 0, 0])      # the case with three suspects
assert np.allclose(START, (UP_ + CORNER) / 2)

angle = lambda p: 2 * np.arcsin(np.sqrt(p))                          # p = sin^2(a / 2): even steps along the curve
share = lambda a: np.sin(np.asarray(a) / 2) ** 2
edge = lambda p: np.stack([p, 1 - np.asarray(p), 0 * np.asarray(p)], axis=-1)     # a point of the side p3 = 0


class EvidenceHero(SpaceMixin, HouseScene):
    DRAW = (-1.3, 2.0)                                               # the curve is drawn
    SPLIT, SPLIT_END = 2.9, 5.0
    MEAN = 6.3                                                       # the average appears, then the gap opens
    SWEEP, ALL, BACK, NOTHING = 8.3, 11.6, 12.0, 15.0                # the clue that tells everything, and nothing
    TURN, TURNED = 15.6, 21.6
    GLIDE, GLIDED = 18.4, 22.0                                       # the start point moves into the triangle
    AGAIN, AGAIN_END = 22.7, 25.2
    END = 29.6
    REST = dict(phi=53, theta=-107, zoom=0.725, x=-1.5, y=-1.37)     # the view of the dome at the end

    def construct(self):
        self.build()
        for t in (*np.arange(1.0, self.END - 0.5, 1.0), self.END):   # many short plays: places where split_render can cut
            now = self.clock.get_value()
            self.play(self.clock.animate(rate_func=linear).set_value(round(float(t), 6)), run_time=round(float(t) - now, 6))

    # ------------------------------------------------------------ everything as functions of the clock
    def build(self):
        self.clock = ValueTracker(0.0)
        t = self.clock.get_value
        a0 = angle(P0)
        go, there, rest = self.TURN, self.TURNED, self.REST

        # the two new points on the curve
        up = track((self.SPLIT, a0), (self.SPLIT_END, angle(1 / 3)), (self.SWEEP, angle(1 / 3)), (self.ALL, np.pi),
                   (self.BACK, np.pi), (self.NOTHING, a0))
        low = track((self.SPLIT, a0), (self.SPLIT_END, 0), (self.SWEEP, 0), (self.SWEEP + 1.5, 0.42), (self.ALL, 0),
                    (self.BACK, 0), (self.NOTHING, a0))

        def state():
            """(old point, new point A, new point B, weight of A) as distributions."""
            now = t()
            if now < self.NOTHING:
                a, b = float(share(up(now))), float(share(low(now)))
                w = (P0 - b) / (a - b) if a - b > 1e-6 else 0.5
                return edge(P0), edge(a), edge(b), w
            g = ramp(now, self.GLIDE, self.GLIDED)
            old = (1 - g) * edge(P0) + g * START
            s = ramp(now, self.AGAIN, self.AGAIN_END)
            return old, old + s * (UP_ - START), old + s * (CORNER - START), 0.5

        # ---- camera
        path = {
            # after the turn the camera goes on slowly to the end: the depth of the dome is seen from it
            "phi": track((go, 90), (there, rest["phi"] + 1.5, -0.3), (self.END + 1, rest["phi"])),
            "theta": track((go, -90), (there, rest["theta"] + 7, -1.3), (self.END + 1, rest["theta"])),
            "zoom": track((go, 1.0), (there - 2.0, rest["zoom"])),    # room for the dome before it opens
            "persp": track((go + 0.4, 0.0), (there, 0.008)),          # slight: what is vertical must look vertical
        }
        at = track((go, (-1.1, -2.3)), (there - 0.6, (rest["x"], rest["y"])))
        focus = np.array([SIDE / 2, SIDE / (2 * np.sqrt(3)), 0.0])
        view = self.view = View(persp=0)
        seen_at, seen = [None], {}

        def look(name):
            now = t()
            if seen_at[0] != now:                                     # once per frame
                seen_at[0] = now
                seen.update({k: float(f(now)) for k, f in path.items()})
                raw = view.rot() @ focus                              # sx, sy keep `focus` at its place on the screen
                k = seen["zoom"] / (1 - seen["persp"] * raw[2])
                seen["sx"], seen["sy"] = at(now) - raw[:2] * k
            return seen[name]
        view.get = look
        dome = Dome(view)
        on = lambda X: view.screen(X)
        dot = lambda X: view.screen(X)[0]

        opened = lambda: ramp(t(), go + 0.8, there - 0.8)         # how far the dome has opened
        flat = lambda: 1 - ramp(t(), go, go + 1.6)                    # the furniture of the flat picture

        # ---- layers, back to front
        def floor():
            g = opened()
            corners = ground(np.eye(3))
            out = []
            if g > 0:
                out.append(polygon(on(corners), MUTED, 0.075 * smooth(1.6 * g)))
                for axis in (0, 1):
                    p = section(axis, 0.0, 31)
                    out.append(stroke(on(ground(p)), MUTED, 2.2, 0.75 * np.asarray(smooth((g * 1.35 - p[:, 2]) / 0.35)), soft=True))
            out.append(stroke(on(ground(edge(np.array([0.0, 1.0])))), MUTED, 2.6, 0.9, soft=True))
            if flat() > 0.01:                                         # the axis of the bits
                out.append(stroke(on(np.array([[0, 0, 0], [0, 0, 1.12 * BIT]])), MUTED, 2.6, 0.9 * flat(), soft=True))
                for x, z in ((0.0, 1.0), (P0, 0.0), (1.0, 0.0)):
                    q = dot(np.array([[SIDE * x, 0, BIT * z]]))
                    d = np.array([0.08, 0, 0]) if z else np.array([0, 0.08, 0])
                    out.append(stroke(np.array([q - d, q + d]), MUTED, 2.6, 0.9 * flat(), soft=True))
            return out

        def back():
            g = opened()
            return dome.skin(False, 1.0, g) + dome.net(False, 1.0, g)

        def parts():
            """Opacity of the new points with their segment, opacity of the average, and how far the gap is drawn."""
            now = t()
            one = ramp(now, self.SPLIT, self.SPLIT + 0.5) * (1 - ramp(now, self.NOTHING - 0.25, self.NOTHING + 0.25))
            two = ramp(now, self.AGAIN, self.AGAIN + 0.5)
            mean = one * ramp(now, self.MEAN, self.MEAN + 0.5)
            return max(one, two), max(mean, two), max(float(ramp(now, self.MEAN + 0.35, self.MEAN + 1.25)), two)

        def inside():
            old, a, b, w = state()
            o, m, drawn = parts()
            X0 = lift(old)
            bits = w * entropy(a) + (1 - w) * entropy(b)
            mean = lift(old, bits)
            foot = ground(old)
            seen = ramp(t(), 0.9, 1.9)
            out = [stroke(on(np.array([foot, X0])), INK, 1.8, 0.42 * seen, soft=True)]
            out += spark(dot(foot), INK, 0.9 * seen, r=0.05, glow=0)
            if o > 0.01:
                A, B = lift(a), lift(b)
                out.append(stroke(on(np.array([ground(a), ground(b)])), BLUE, 3.0, 0.45 * o, soft=True))
                out += spark(dot(ground(a)), BLUE, 0.8 * o, r=0.045, glow=0) + spark(dot(ground(b)), BLUE, 0.8 * o, r=0.045, glow=0)
                out += glowing(on(np.array([A, B])), BLUE, 5.0, o, 0.8)
                if (X0[2] - mean[2]) * drawn > 1e-3:
                    out += glowing(on(np.array([mean, mean + drawn * (X0 - mean)])), RED, 7.0, m, 1.0)
                if m > 0.01:
                    c, x = dot(mean), (t() - self.MEAN - 0.1) / 1.2
                    if 0 < x < 1:
                        out.append(circle(c, 0.12 + 0.7 * (1 - (1 - x) ** 3), 3 * (1 - x), BLUE, 0.8 * (1 - x) ** 1.5))
                    out += [*spark(c, BLUE, m, r=0.115, glow=0.75), disc(c, 0.055, INK, m)]
            return out

        def calm(xy):
            """The front of the net steps back where the segment and the gap are."""
            o = parts()[0]
            if o < 0.01:
                return 1.0
            old, a, b, w = state()
            ends = on(np.array([lift(a), lift(b), lift(old), lift(old, w * entropy(a) + (1 - w) * entropy(b))]))
            out = np.ones(len(xy))
            for p, q in ((ends[0], ends[1]), (ends[2], ends[3])):
                d = q - p
                s = np.clip(((xy - p) @ d) / max(d @ d, 1e-9), 0, 1)
                out *= 1 - 0.7 * o * np.exp(-(np.linalg.norm(xy - p - s[:, None] * d, axis=1) / 0.25) ** 2)
            return out

        def front():
            g = opened()
            return dome.skin(True, 1.0, g) + dome.net(True, 1.0, g, calm=calm) + dome.outline(1.0, g)

        whole = section(2, 0.0, 181)

        def curve():
            head = np.pi * ramp(t(), *self.DRAW)
            p = whole if head >= np.pi else edge(share(np.linspace(0, head, 181)))
            calmer = ramp(t(), self.GLIDE, self.AGAIN)                # the split inside the dome is the subject then
            out = glowing(on(lift(p)), ORANGE, 6.5 - 1.7 * calmer, 1 - 0.2 * calmer, 1 - 0.45 * calmer)
            if head < np.pi - 1e-3 or t() < self.DRAW[1] + 0.6:
                fade = 1 - ramp(t(), self.DRAW[1] - 0.5, self.DRAW[1] + 0.4)
                out += spark(dot(lift(p[-1])), INK, fade, r=0.07, glow=0.9)
            return out

        heads = np.linspace(*self.DRAW, 2001)
        born = float(heads[np.argmax(np.pi * ramp(heads, *self.DRAW) >= a0)])     # the head passes 1/6

        def points():
            old, a, b, _ = state()
            o, out = parts()[0], []
            if o > 0.01:
                for q in (a, b):
                    out += spark(dot(lift(q)), BLUE, o, r=0.095, glow=1.0)
            x = t() - born
            if x > 0:
                pulse = 1 + 0.8 * np.exp(-2.4 * x)
                c = dot(lift(old))
                for delay in (0.0, 0.22):                             # two rings run out when the point is born
                    y = (x - delay) / 1.3
                    if 0 < y < 1:
                        out.append(circle(c, 0.12 + 1.0 * (1 - (1 - y) ** 3), 3 * (1 - y), INK, 0.7 * (1 - y) ** 1.5))
                out += spark(c, INK, smooth(x / 0.3), r=0.1, glow=min(1.0, 0.75 * pulse))
            return out

        layers = [floor, back, inside, front, curve, points]
        self.stage = InkPool(900)
        self.stage.add_updater(lambda m: m.draw([s for layer in layers for s in layer()]))
        self.add(self.clock, self.stage)

        # ---- words and numbers
        def lasting(mob, alpha, place=None):
            def follow(m):
                a = float(alpha())
                if place is not None and a > 0:
                    place(m)
                m.set_opacity(a)
            mob.add_updater(follow)
            follow(mob)
            self.add(mob)
            return mob

        def beside(mob, X, shift):
            return lambda m: m.move_to(dot(X()) + np.array([*shift, 0.0]))

        split_seen = lambda: max(ramp(t(), self.SPLIT + 0.7, self.SPLIT + 1.5) * (1 - ramp(t(), self.NOTHING + 0.1, self.NOTHING + 0.7)),
                                 ramp(t(), self.AGAIN + 0.7, self.AGAIN + 1.5))

        def apart():
            """0 while the two new points are too close for their letters, or B has left the axis of the bits."""
            _, a, b, _ = state()
            out = smooth((np.linalg.norm(lift(a) - lift(b)) - 0.5) / 0.8)
            return out if t() > self.NOTHING else out * (1 - smooth((b[0] * SIDE - 0.45) / 0.35))

        tick = lambda s, X, shift: lasting(MathTex(s, font_size=34, color=MUTED), flat, beside(None, lambda: X, shift))
        tick("0", ground(edge(0.0)), (0, -0.38))
        tick("1", ground(edge(1.0)), (0, -0.38))
        lasting(MathTex(r"\tfrac16", font_size=42, color=INK), lambda: flat() * ramp(t(), 0.9, 1.7),
                beside(None, lambda: ground(edge(P0)), (0, -0.46)))
        one = VGroup(MathTex("1", font_size=34, color=MUTED), label("բիթ", 22, MUTED)).arrange(buff=0.12, aligned_edge=DOWN)
        lasting(one, flat, lambda m: m.next_to(dot(np.array([[0, 0, BIT]])), LEFT, buff=0.2))
        lasting(label("մեղավոր լինելու հավանականությունը", 22, MUTED), flat,
                beside(None, lambda: ground(edge(0.62)), (0, -0.42)))

        def outward(which):
            """A little off the new point A or B, away from the curve; above it on the dome."""
            def place(m):
                X = lift(state()[which])
                q = view.screen(X)[0]
                if t() < self.NOTHING + 1:
                    n = normals(state()[which]) * [1, 0, 1]
                    n = np.array([n[0], n[2], 0]) / np.hypot(n[0], n[2])
                else:
                    n = np.array([0, 1.25, 0]) if which == 1 else np.array([1.0, 0.45, 0])
                p = q + 0.36 * n
                if which == 2 and t() < self.NOTHING + 1:             # never on the axis of the bits
                    p[0] = min(p[0], view.screen(np.zeros(3))[0, 0] - 0.3)
                m.move_to(p)
            return place
        for which, s in ((1, "A"), (2, "B")):
            lasting(MathTex(s, font_size=38, color=BLUE), lambda: split_seen() * apart(), outward(which))
        shown = lambda: ramp(t(), there - 1.6, there - 0.6)           # the start point has passed corner 3 by then
        for i, d in enumerate(((0.12, -0.40), (-0.32, -0.12), (-0.30, 0.10))):
            lasting(MathTex(str(i + 1), font_size=36, color=MUTED), shown, beside(None, lambda i=i: ground(np.eye(3)[i]), d))

        # the panel: heights as numbers
        g = Glyphs.of(42)
        x0, y0, row = 3.78, 1.0, 0.75                                # top, gap and bottom, in the order of the picture
        names = [(r"H(X)", INK), (r"I(X;Y)", RED), (r"H(X\,|\,Y)", BLUE)]
        gap_seen = lambda: max(ramp(t(), self.MEAN + 0.5, self.MEAN + 1.3) * (1 - ramp(t(), self.TURN - 0.2, self.TURN + 0.5)),
                               ramp(t(), self.AGAIN + 0.7, self.AGAIN + 1.5))
        alphas = [lambda: ramp(t(), 1.6, 2.4), gap_seen, gap_seen]

        def values():
            old, a, b, w = state()
            h, m = float(entropy(old)), float(w * entropy(a) + (1 - w) * entropy(b))
            return h, h - m, m
        for i, ((s, col), al) in enumerate(zip(names, alphas)):
            m = MathTex(s, font_size=42, color=col).move_to((x0 + 1.42, y0 - row * i, 0), aligned_edge=RIGHT)
            lasting(m, al)
        numbers = Pool(24)

        def digits(m):
            out = []
            for i, (v, (_, col), al) in enumerate(zip(values(), names, alphas)):
                if al() > 0.01:
                    more, x = g.text("=", x0 + 1.50, y0 - row * i - 0.14, col, al())
                    out += more + g.text(f"{abs(v):.2f}".replace(".", ","), x + 0.10, y0 - row * i - 0.14, col, al())[0]
            m.draw(out)
        numbers.add_updater(digits)
        digits(numbers)
        self.add(numbers)

        # the captions
        for s, a, b in (("Կոնկրետ ապացույցը կարող է մեծացնել անորոշությունը",self.SPLIT + 1.1, self.MEAN - 0.4),
                        ("Բայց միջինում անորոշությունը չի աճում", self.MEAN + 0.6, self.TURN - 0.2),
                        ("Երեք կասկածյալի դեպքում՝ նույնպես", self.AGAIN_END - 0.4, 99)):
            lasting(label(s, 30).to_edge(DOWN, buff=0.42), lambda a=a, b=b: ramp(t(), a, a + 0.7) * (1 - ramp(t(), b, b + 0.6)))


def stills():
    """A sheet with the moments given on the command line, without rendering a video."""
    import time

    from manim import tempconfig
    from PIL import Image
    ap = argparse.ArgumentParser()
    ap.add_argument("times", nargs="*", type=float)
    ap.add_argument("--name", default="look")
    ap.add_argument("--width", type=int, default=960)
    ap.add_argument("--cols", type=int, default=2)
    ap.add_argument("--rest", default="", help="other views of the dome, e.g. 'phi=62,theta=-104;phi=58,theta=-70'")
    a = ap.parse_args()
    out = Path("media/evi")
    out.mkdir(parents=True, exist_ok=True)
    with tempconfig({"pixel_width": a.width, "pixel_height": a.width * 9 // 16, "write_to_movie": False, "disable_caching": True}):
        pics, cost = [], []
        for rest in a.rest.split(";"):
            scene = EvidenceHero()
            scene.REST = {**scene.REST, **{k: float(v) for k, v in (x.split("=") for x in rest.split(",") if x)}}
            scene.build()
            for t in a.times:
                t0 = time.perf_counter()
                scene.clock.set_value(t)
                for m in scene.mobjects:
                    m.update(0)
                scene.renderer.update_frame(scene, ignore_skipping=True)
                pics.append(Image.fromarray(scene.renderer.get_frame()).convert("RGB"))
                cost.append(time.perf_counter() - t0)
    rows = -(-len(pics) // a.cols)
    w, h = pics[0].size
    sheet = Image.new("RGB", (a.cols * w, rows * h))
    for i, p in enumerate(pics):
        sheet.paste(p, (i % a.cols * w, i // a.cols * h))
    sheet.save(out / f"{a.name}.png")
    print(f"{out / a.name}.png: {len(pics)} stills, {1000 * np.mean(cost):.0f} ms each (max {1000 * max(cost):.0f}), "
          f"{scene.stage.used} shapes in the last one")


if __name__ == "__main__":
    stills()
