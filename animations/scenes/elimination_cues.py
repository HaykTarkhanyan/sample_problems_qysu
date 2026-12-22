"""When is each word of a narration clip spoken? The pauses of the WAV are matched to the punctuation of the text, and the
letters are counted between them. until_phrase() of scenes/narration.py takes a word's share of the whole text instead,
which is off by up to seconds when the voice rests longer in one place than in another.

    cue = Cues(text, wav);  cue.at(i)  ->  the second in the clip at which character i starts
A clip that is recorded again is timed again by itself. A silent draft clip has no pauses: cue.at is then the share.
"""
import wave

import numpy as np

STEP = 0.01                                                 # s, one level reading
QUIET = 0.055                                               # a pause is below this share of the loud level of the clip
SHORTEST = 0.10                                             # s, the shortest pause that counts
BLIP = 0.10                                                 # s, a shorter sound between two pauses is a breath, not a word
VOWELS = set("աեէըիոօԱԵԷԸԻՈՕև")
# marks after which the voice may rest: (mark, cost of not resting there)
MARKS = {"։": 9.0, ".": 2.0, ",": 0.7, "՝": 0.6}


def weight(ch):
    """How long a letter lasts, in vowels. ւ is the second half of ու."""
    if ch in VOWELS:
        return 1.0
    return 0.45 if ch.isalpha() and ch != "ւ" else 0.0


def pauses(path):
    """[(start, end), ...] of the silences of a WAV, the ones at the two ends included, and its length in seconds."""
    with wave.open(str(path)) as w:
        rate, raw = w.getframerate(), w.readframes(w.getnframes())
        if w.getnchannels() != 1 or w.getsampwidth() != 2:
            raise ValueError(f"{path}: expected 16-bit mono")
    x = np.frombuffer(raw, dtype=np.int16).astype(float)
    n = int(rate * STEP)
    level = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(axis=1))
    loud = np.percentile(level, 90)
    seconds = len(x) / rate
    if loud < 1:
        return [], seconds
    quiet = np.concatenate([[False], level < QUIET * loud, [False]])
    edges = np.flatnonzero(quiet[1:] != quiet[:-1]).reshape(-1, 2) * STEP
    out = []
    for a, b in ((a, b) for a, b in edges if b - a >= SHORTEST or a == 0 or b >= seconds - 2 * STEP):
        if out and a - out[-1][1] < BLIP:
            out[-1] = (out[-1][0], b)
        else:
            out.append((a, b))
    return out, seconds


class Cues:
    def __init__(self, text, path):
        self.text = text
        found, self.seconds = pauses(path)
        self.w = np.concatenate([[0.0], np.cumsum([weight(c) for c in text])])
        self.rests = []                                     # (character after the mark, pause start, pause end, mark)
        if not found:
            self.xs, self.ts, self.inner = np.array([0.0, len(text)]), np.array([0.0, self.seconds]), []
            return
        head = found.pop(0)[1] if found[0][0] == 0 else 0.0
        tail = found.pop()[0] if found and found[-1][1] >= self.seconds - 2 * STEP else self.seconds
        self._match(found, head, tail)

    def _speech(self, a, b):
        """Seconds of speech between a and b: the pauses inside are left out."""
        return b - a - sum(q - p for p, q in self.found if p >= a - 1e-6 and q <= b + 1e-6)

    def _match(self, found, head, tail):
        """The cheapest way to put the marks of the text on the pauses, in order. Between two rests the voice should keep
        its average pace; a full stop without a rest is dear, a comma is not, and a long pause without a mark costs too."""
        self.found = found
        marks = [(i + 1, c, MARKS[c]) for i, c in enumerate(self.text[:-1]) if c in MARKS]
        nodes = [(0, None, 0.0)] + marks + [(len(self.text), None, 0.0)]
        slots = [(head, head)] + found + [(tail, tail)]
        pace = self._speech(head, tail) / self.w[-1]
        skip = np.concatenate([[0.0], np.cumsum([c for _, _, c in nodes[1:-1]]), [0.0]])
        left = np.concatenate([[0.0], np.cumsum([6.0 * (q - p) for p, q in found]), [0.0]])
        N, S = len(nodes), len(slots)
        best, came = np.full((N, S), np.inf), {}
        best[0, 0] = 0.0
        for i in range(1, N):
            for s in range(1, S):
                if (i == N - 1) != (s == S - 1):
                    continue
                for h in range(i):
                    for r in range(s):
                        if not np.isfinite(best[h, r]):
                            continue
                        said = self._speech(slots[r][1], slots[s][0])
                        want = pace * (self.w[nodes[i][0]] - self.w[nodes[h][0]])
                        cost = best[h, r] + (said - want) ** 2 / (0.03 * want + 0.01)
                        cost += skip[i - 1] - skip[h] + left[s - 1] - left[r]
                        if cost < best[i, s]:
                            best[i, s], came[i, s] = cost, (h, r)
        path, at = [], (N - 1, S - 1)
        while at != (0, 0):
            path.append(at)
            at = came[at]
        self.rests = [(nodes[i][0], *slots[s], nodes[i][1]) for i, s in reversed(path[1:])]
        used = {(p, q) for _, p, q, _ in self.rests}
        self.inner = [f for f in found if f not in used]
        self.ends = [(0, head, head)] + [r[:3] for r in self.rests] + [(len(self.text), tail, tail)]

    def until(self, i):
        """The second at which everything before character i has been said: the start of the pause, if the voice rests there."""
        return next((stop for b, stop, _ in getattr(self, "ends", []) if b == i), self.at(i))

    def at(self, i):
        """The second at which character i of the text starts."""
        if not self.rests:
            return i / len(self.text) * self.seconds
        for (a, _, start), (b, stop, _) in zip(self.ends, self.ends[1:]):
            if a <= i < b:
                whole = self.w[b] - self.w[a]
                t = start + self._speech(start, stop) * (self.w[i] - self.w[a]) / whole
                for p, q in self.inner:                     # pauses without a mark push the rest back
                    if start <= p < t:
                        t += q - p
                return t
        return self.seconds
