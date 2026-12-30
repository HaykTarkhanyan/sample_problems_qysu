"""Base of the upright shorts (9:16, 1080x1920): frame, layout numbers, burned-in captions, plain numbers that move, small sounds.

    class XNarrated(ShortScene): ...          # scenes/x_narrated.py; render with --quality v (final) or d (draft)

Layout, in pixels of the 1080x1920 frame, y down, through P(x, y). The numbers come from Aik's Shorts
(ughegh_amprop/03_shorts/manim/layout.py): everything on the centre line, the picture between x 140 and 940,
nothing on the right below y 900 (the app's buttons) and nothing important below y 1530 (the app's title). The captions stand lower than there,
from y 1370 (Aik, 2026-12-30: "put subtitles more down").

Captions: say(key) lays the words of the beat out on pages of at most two lines and shows them with the voice (word times from the
pauses of the clip, voice_cues.py; in a silent draft by the share of the text). The word being said is yellow (Aik, 2026-12-30).
Two shapes hold the page, that word and all others; they get new points every frame and are never swapped (_learnings/2026-12-22-2001).

Numbers that move: `Box` holds plain floats, `To` moves them in a play(). A ValueTracker would be a point of the scene at x = its
value, and the layout check would report it outside the frame.
"""
import os
import re
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

from manim import BOLD, Animation, Mobject, Text, VMobject, config, linear, smooth  # noqa: E402

from _template import BG, BLUE, FONT, INK, MUTED, ORANGE, HouseScene  # noqa: E402,F401
from narration import NarratedScene  # noqa: E402

if config.pixel_width > config.pixel_height:                 # started without --quality v / d: a small upright picture
    config.pixel_width, config.pixel_height = 540, 960
config.frame_width, config.frame_height = 9.0, 16.0
config.background_color = BG

U = 1 / 120                                                  # one pixel of the 1080x1920 frame in scene units
CX = 540
CAP_TOP, CAP_W, CAP_SIZE, CAP_STEP = 1370, 804, 38, 72       # first line, widest line, font size, distance of the lines
SFX = Path(__file__).resolve().parents[1] / "media" / "sfx"
NOWHERE = np.zeros((4, 3))
YELLOW = "#ffd43b"                                          # only for the word being said; as in Aik's Shorts
TAIL = {"է", "են", "էր", "կա", "լիներ"}                       # never first on a line
PAIRS = {("կողք", "կողքի"), ("դրա", "համար"), ("մեկ", "երրորդ"), ("մեկ", "քառորդ"), ("ևս", "մեկ"), ("ըստ", "հերթականության"), ("առաջին", "բնիկը"), ("դրանցից", "ցանկացածում"), ("թե՞", "թողնել"),
         ("թմբուկը", "պտտում"), ("նորից", "դատարկն")}


def P(x, y):
    """A point of the 1080x1920 frame (y down) in scene units."""
    return np.array([(x - 540) * U, (960 - y) * U, 0.0])


def ease_out(t):
    """Fast at the start, no jump at the end: something that runs out."""
    return 1 - (1 - t) ** 3


# ---------------------------------------------------------------- numbers that move

class Box:
    """Plain numbers: box.x = 1.0; a list for one number per item."""

    def __init__(self, **values):
        self.__dict__.update(values)


class To(Animation):
    """To((box, "x", 2.0), (box, "cover", 3, 1.0), ...): moves box.x to 2 and box.cover[3] to 1 in one play()."""

    def __init__(self, *moves, rate_func=smooth, **kw):
        self.moves = [(b, n, None, v[0]) if len(v) == 1 else (b, n, v[0], v[1]) for b, n, *v in moves]
        super().__init__(Mobject(), rate_func=rate_func, **kw)

    @staticmethod
    def _get(b, n, i):
        return getattr(b, n) if i is None else getattr(b, n)[i]

    def begin(self):
        self.start = [self._get(b, n, i) for b, n, i, _ in self.moves]
        super().begin()

    def interpolate_mobject(self, alpha):
        a = self.rate_func(alpha)
        for (b, n, i, end), s in zip(self.moves, self.start):
            value = s + (end - s) * a
            if i is None:
                setattr(b, n, value)
            else:
                getattr(b, n)[i] = value


# ---------------------------------------------------------------- captions

def _outline(mob):
    """All curves of a text as one array of points."""
    return np.concatenate([m.points for m in mob.family_members_with_points()])


def _lines(ws, space):
    """The words of a sentence as lines: few, of even length, broken where one can breathe (one line more if that reads better)."""
    n, width = len(ws), CAP_W * U
    size = lambda i, j: sum(w[3] for w in ws[i:j]) + space * (j - i - 1)
    best = {0: (0, 0.0, [])}                                   # words used: (lines, cost, ends of the lines)
    for j in range(1, n + 1):
        for i in range(j):
            if i not in best or size(i, j) > width + 1e-6:
                continue
            count, cost, ends = best[i]
            cost += (1 - size(i, j) / width) ** 2
            if j < n:
                after, before = ws[j][1].rstrip("։.,՝"), ws[j - 1][1]
                cost += 1.2 * (after in TAIL) + 1.2 * ((before, after) in PAIRS) - 0.12 * before.endswith((",", "՝"))
                cost += 0.25 * (count % 2 == 1 and not before.endswith((",", "՝")))        # the page turns here
            new = (count + 1, cost, [*ends, j])
            if j not in best or 0.7 * new[0] + new[1] < 0.7 * best[j][0] + best[j][1]:
                best[j] = new
    if n not in best:
        raise ValueError(f"a word is wider than a caption line: {[w[1] for w in ws]}")
    ends = [0, *best[n][2]]
    return [ws[a:b] for a, b in zip(ends, ends[1:])]


class Captions:
    def __init__(self, scene):
        self.scene, self.pages = scene, []                    # [(from, to, [(time, points)])]
        self.rest, self.now = (VMobject(stroke_width=0, fill_color=c, fill_opacity=0) for c in (INK, YELLOW))
        for m in (self.rest, self.now):
            m.points = NOWHERE.copy()
            m.layout_ok = True                                # its band is reserved: nothing else is drawn there
            m.set_z_index(50)
        self.rest.add_updater(self._draw)
        scene.add(self.rest, self.now)

    def add(self, text, start, at, seconds):
        """Pages for one beat: at(i) = seconds from `start` until character i is spoken."""
        words = [(m.start(), m.group()) for m in re.finditer(r"\S+", text)]
        ref = Text("Ընկ", font=FONT, font_size=CAP_SIZE, weight=BOLD)       # same baseline for every word
        drawn = []
        for i, w in words:
            pair = Text(f"{w}Ընկ", font=FONT, font_size=CAP_SIZE, weight=BOLD)   # the reference glyphs fix the baseline
            n = len(pair.submobjects) - len(ref.submobjects)
            pair.shift([-pair[0].get_left()[0], -pair[n:].get_bottom()[1], 0])
            k = min(1.0, CAP_W * U / pair[:n].width)           # a single word wider than the line gets smaller
            drawn.append((i, w, _outline(pair[:n]) * k, pair[:n].width * k))
        space, pages, sentence = 0.155, [], []
        for d in drawn:                                        # a sentence always starts a new page
            sentence.append(d)
            if d[1].endswith(("։", ".")) or d is drawn[-1]:
                lines = _lines(sentence, space)
                pages += [lines[k:k + 2] for k in range(0, len(lines), 2)]
                sentence = []
        begins = [start + at(p[0][0][0]) - 0.08 for p in pages] + [start + seconds + 0.3]
        for k, p in enumerate(pages):
            items = []
            for row, ln in enumerate(p):
                w = sum(d[3] for d in ln) + space * (len(ln) - 1)
                x = -w / 2
                for i, _, pts, dw in ln:
                    items.append((start + at(i) - 0.05, pts + P(CX, CAP_TOP + 50 + row * CAP_STEP) + [x, 0, 0]))
                    x += dw + space
            self.pages.append((begins[k], begins[k + 1], items))

    def _draw(self, _, dt):                                    # with dt: manim draws a wait() frame by frame only for such an updater
        t = self.scene.renderer.time
        page = next((p for p in reversed(self.pages) if p[0] <= t < p[1]), None)
        items = page[2] if page else []
        k = sum(s <= t for s, _ in items) - 1                  # the word being said; after the last one of a page a moment longer
        if k == len(items) - 1 and k >= 0 and t > items[k][0] + 0.9:
            k = -1
        for m, pts in ((self.rest, [q for i, (_, q) in enumerate(items) if i != k]), (self.now, [items[k][1]] if k >= 0 else [])):
            m.points = np.concatenate(pts) if pts else NOWHERE.copy()
            m.set_fill(opacity=1.0 if pts else 0.0)


# ---------------------------------------------------------------- sounds

def sound(name, make, rate=24000):
    """A short sound as a mono 16-bit WAV like the narration clips, made once. Chunks of a render may ask at the same time."""
    f = SFX / f"{name}.wav"
    if not f.exists():
        SFX.mkdir(parents=True, exist_ok=True)
        tmp = SFX / f"{name}_{os.getpid()}.tmp"
        with wave.open(str(tmp), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(rate)
            w.writeframes((np.clip(make(rate), -1, 1) * 32767).astype(np.int16).tobytes())
        os.replace(tmp, f)
    return str(f)


def _click(rate):
    """A hammer on an empty chamber: a hard tap and a short ring of metal."""
    t = np.arange(int(0.16 * rate)) / rate
    noise = np.random.default_rng(509).normal(size=len(t)) * np.exp(-t / 0.004)
    ring = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for a, f, d in ((0.5, 2350, 0.022), (0.35, 3710, 0.015), (0.4, 910, 0.018)))
    return 0.42 * (0.55 * noise + ring)


def _tick(rate):
    """The drum turning by one chamber."""
    t = np.arange(int(0.05 * rate)) / rate
    return 0.13 * (np.random.default_rng(510).normal(size=len(t)) * np.exp(-t / 0.002) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.006))


# ---------------------------------------------------------------- the scene

class ShortScene(HouseScene, NarratedScene):
    PAD = 0.3

    def setup(self):
        super().setup()
        self.captions = Captions(self)

    def say(self, key):
        seconds = super().say(key)
        self._key = key
        self.spoken(self._beats[key]["text"][:3])              # reads the clip
        self.captions.add(self._beats[key]["text"], self.renderer.time, self._voices[key].at, seconds)
        return seconds

    def go(self, *moves, t=0.6, rate=smooth, anims=()):
        """Moves numbers (see To), and plays other animations beside them."""
        self.play(To(*moves, rate_func=rate), *anims, run_time=t)

    def click(self):
        self.add_sound(sound("click", _click))

    def ticks(self, *offsets):
        for s in offsets:
            self.add_sound(sound("tick", _tick), time_offset=s)


__all__ = ["BG", "BLUE", "Box", "CX", "FONT", "INK", "MUTED", "ORANGE", "P", "ShortScene", "To", "U", "ease_out", "linear", "smooth"]
