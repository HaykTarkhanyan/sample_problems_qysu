"""When the voice says a phrase: the text of a narration clip laid over its recording by the pauses.

The share of the text before a phrase, taken as its share of the clip, can be up to two seconds off: a real voice pauses
between sentences and does not read every sentence at the same speed (_learnings/2026-12-22-2000). Here every sentence end and comma is matched with a pause of the recording, in order, so that the speed of reading stays
as even as possible (dynamic programming); the other pauses go to the nearest gap between two words; between two pauses
the time goes by the letters.

    v = Voice(text, wav);  v.at(i): seconds from the start of the clip to character i of the text

A clip without any sound (tools/non_essential/draft_narration.py) has no pauses to match: there the time goes by the
characters alone. Used by NarratedScene (narration.py), so by every narrated video, and by tools/non_essential/cue_check.py;
written for the skew lines video (skew_lines_voice.py until 2026-12-24). Needs numpy only, about 0.1 s a clip.
"""
import wave
from pathlib import Path

import numpy as np

STEP = 0.01                                  # seconds of one loudness value
QUIET_DB = -38.0                             # below this level it is a pause
SHORTEST = 0.09                              # a shorter gap belongs to a word (a stop before «պ», «տ», «կ»)
WORD_GAP = 0.16                              # a pause of this length or more stands between two words
MARKS = {"։": 6.0, ".": 4.0, ",": 0.6, "՝": 0.6}      # cost of a mark that gets no pause


def pauses(path):
    """(length of the clip, [(start, end), ...]) of the quiet places, in seconds."""
    with wave.open(str(path)) as f:
        if f.getsampwidth() != 2:
            raise ValueError(f"{path}: 16-bit samples expected")
        rate, x = f.getframerate(), np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(float) / 32768
        x = x.reshape(-1, f.getnchannels()).mean(axis=1)
    n = int(rate * STEP)
    level = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(axis=1))
    quiet = np.concatenate([[False], 20 * np.log10(level + 1e-9) < QUIET_DB, [False]])
    edges = np.nonzero(np.diff(quiet.astype(int)))[0].reshape(-1, 2) * STEP
    return len(x) / rate, [(float(a), float(b)) for a, b in edges if b - a >= SHORTEST]


class Voice:
    """`knots`: [(character, start of the pause before it, end of that pause)], the first one is the start of the sound."""

    def __init__(self, text, path):
        self.text, self.name = text, Path(path).stem
        self.length, gaps = pauses(path)
        self.letters = np.concatenate([[0], np.cumsum([c.isalpha() for c in text])])      # letters before character i
        self.silent = len(gaps) == 1 and gaps[0][0] < 0.05 and gaps[0][1] > self.length - 0.1
        if self.silent:
            return
        self.first = gaps.pop(0)[1] if gaps and gaps[0][0] < 0.05 else 0.0
        self.last = gaps.pop()[0] if gaps and gaps[-1][1] > self.length - 0.05 else self.length
        self.gaps = gaps
        self.marks = self._match()
        self.knots = self._words(self.marks)

    def _match(self):
        """The pauses at the marks of the text."""
        text, gaps = self.text, self.gaps
        quiet = np.concatenate([[0], np.cumsum([e - s for s, e in gaps])])                   # silence before pause k
        lost = np.concatenate([[0], np.cumsum([min(6.0, ((e - s) / 0.22) ** 2) for s, e in gaps])])      # cost, no mark
        ends = [(i + 1, MARKS[c]) for i, c in enumerate(text[:-1]) if c in MARKS]
        speed = (self.last - self.first - quiet[-1]) / self.letters[-1]
        # a node: (character, cost of leaving it out, pause); pause -1 is the start of the sound, len(gaps) its end
        nodes = [(0, 0.0, -1)] + [(i, c, k) for i, c in ends for k in range(len(gaps))] + [(len(text), 0.0, len(gaps))]
        skipped = np.concatenate([[0], np.cumsum([c for _, c in ends])])
        order = {0: 0, **{i: j + 1 for j, (i, _) in enumerate(ends)}, len(text): len(ends) + 1}
        best, back = {nodes[0]: 0.0}, {}
        for n in nodes[1:]:
            stop = self.last if n[2] == len(gaps) else gaps[n[2]][0]
            short = 0.0 if n[2] == len(gaps) else n[1] * max(0.0, 0.3 - (gaps[n[2]][1] - gaps[n[2]][0])) / 0.3
            for m, value in list(best.items()):
                if m[0] >= n[0] or m[2] >= n[2]:
                    continue
                start = self.first if m[2] < 0 else gaps[m[2]][1]
                read = (self.letters[n[0]] - self.letters[m[0]]) * speed
                off = stop - start - (quiet[n[2]] - quiet[m[2] + 1]) - read
                cost = (value + off**2 / (0.02 * read + 0.01) + skipped[order[n[0]] - 1] - skipped[order[m[0]]]
                        + lost[n[2]] - lost[m[2] + 1] + short)
                if cost < best.get(n, np.inf):
                    best[n], back[n] = cost, m
        out, n = [], nodes[-1]
        while n in back:
            n = back[n]
            out.append((n[0], *((self.first, self.first) if n[2] < 0 else gaps[n[2]])))
        return out[::-1]

    def _words(self, knots):
        """The remaining longer pauses, each at the nearest gap between two words."""
        for s, e in self.gaps:
            if e - s < WORD_GAP or any(abs(s - b) < 1e-6 for _, b, _ in knots):
                continue
            k = max(j for j, (_, _, b) in enumerate(knots) if b <= s)
            c, c1 = knots[k][0], knots[k + 1][0] if k + 1 < len(knots) else len(self.text)
            places = [i + 1 for i in range(c, c1 - 1) if self.text[i] == " " and i > c]
            if not places:
                continue
            t0, t1 = knots[k][2], knots[k + 1][1] if k + 1 < len(knots) else self.last
            inner = [(a, b) for a, b in self.gaps if a > t0 and b < t1]
            sound = lambda a, b: b - a - sum(y - x for x, y in inner if x >= a and y <= b)
            here = self.letters[c] + (self.letters[c1] - self.letters[c]) * sound(t0, s) / sound(t0, t1)
            i = min(places, key=lambda p: abs(self.letters[p] - here))
            if abs(self.letters[i] - here) <= 5:
                knots = sorted([*knots, (i, s, e)])
        return knots

    def at(self, i):
        """The time at which character i of the text is spoken."""
        if self.silent:
            return i / len(self.text) * self.length
        k = max(j for j, (c, _, _) in enumerate(self.knots) if c <= i)
        c, _, t0 = self.knots[k]
        c1, t1 = self.knots[k + 1][:2] if k + 1 < len(self.knots) else (len(self.text), self.last)
        share = (self.letters[i] - self.letters[c]) / max(1, self.letters[c1] - self.letters[c])
        return t0 + share * (t1 - t0)

    def find(self, phrase):
        """The time at which the phrase begins; raises if the text does not have it."""
        i = self.text.find(phrase)
        if i < 0:
            raise ValueError(f"phrase {phrase!r} not in clip {self.name!r}")
        return self.at(i)

    def pieces(self):
        """[(text between two pauses at marks, start, end, speed against the whole clip)], to check the matching."""
        if self.silent:
            return [(self.text, 0.0, self.length, 1.0)]
        sound = lambda a, b: b - a - sum(e - s for s, e in self.gaps if s >= a and e <= b)
        whole = self.letters[-1] / sound(self.first, self.last)
        ends = [(c, s) for c, s, _ in self.marks[1:]] + [(len(self.text), self.last)]
        return [(self.text[c:c1].strip(), t0, t1, (self.letters[c1] - self.letters[c]) / sound(t0, t1) / whole)
                for (c, _, t0), (c1, t1) in zip(self.marks, ends)]
