"""Subtitles of the elimination video, one entry per sentence (the .srt of the render has one per beat). A sentence of more than
90 characters is split at commas or at the dot between two clauses. The text is exactly the narration; the times come from the
pauses of the clips (animations/scenes/elimination_cues.py) and the starts of the beats from the .srt of the render.

Run from animations/ with the manim environment (about 2 s):
    PY ../linear_algebra/elimination/subtitles.py VIDEO.srt OUT.srt
Checks that the entries put together are the narration, that none is longer than 90 characters and that they do not overlap.
Logs to logs/subtitles_elimination.log at the repo root.
"""
import json
import logging
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "animations" / "scenes"))
from elimination_cues import Cues  # noqa: E402

LONGEST = 90
HOLD = 0.35                                                 # s an entry stays after its last word, if the next one leaves room
CLIPS = ROOT / "animations" / "media" / "narration" / "elimination"
log = logging.getLogger("subtitles")


def pieces(text, a, b):
    """[a, b) cut into the fewest pieces of at most LONGEST characters, as even as possible, after , or . followed by a space."""
    cuts = [a] + [i + 1 for i in range(a, b - 1) if text[i] in ",." and text[i + 1] == " "] + [b]
    best = {a: (0, 0.0, None)}                              # position: (pieces, unevenness, where the piece starts)
    for j in cuts[1:]:
        for i in cuts[:cuts.index(j)]:
            n = len(text[i:j].strip())
            if i in best and n <= LONGEST:
                dot = 400 if j < b and text[j - 1] == "." else 0        # a clause dot is a better place than a comma
                new = (best[i][0] + 1, best[i][1] + n * n - dot, i)
                if j not in best or new[:2] < best[j][:2]:
                    best[j] = new
    if b not in best:
        raise ValueError(f"no comma to split at: {text[a:b]}")
    out, j = [], b
    while j != a:
        out.append((best[j][2], j))
        j = best[j][2]
    return out[::-1]


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main(source, target):
    (ROOT / "logs").mkdir(exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", handlers=[
        logging.StreamHandler(sys.stdout), logging.FileHandler(ROOT / "logs" / "subtitles_elimination.log", encoding="utf-8")])
    beats = json.loads((ROOT / "animations" / "narration" / "elimination.hy.json").read_text(encoding="utf-8"))
    starts = [int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000 for h, m, s, ms in
              re.findall(r"(\d+):(\d+):(\d+),(\d+) -->", source.read_text(encoding="utf-8"))]
    if len(starts) != len(beats):
        raise ValueError(f"{len(starts)} entries in {source}, {len(beats)} beats in the narration")
    entries = []
    for beat, t0 in zip(beats, starts):
        text, cue, first = beat["text"], Cues(beat["text"], CLIPS / f"{beat['key']}.wav"), len(entries)
        for m in re.finditer(r"[^։]+(։|$)", text):
            for i, j in pieces(text, m.start(), m.end()):
                entries.append([t0 + cue.at(i), t0 + cue.until(j), text[i:j].strip()])
        if " ".join(e[2] for e in entries[first:]) != text:
            raise ValueError(f"{beat['key']}: the entries are not the narration")
    for e, after in zip(entries, entries[1:] + [[entries[-1][1] + 1, 0, ""]]):
        e[1] = min(e[1] + HOLD, after[0] - 0.04)
        if e[1] - e[0] < 0.5 or len(e[2]) > LONGEST:
            raise ValueError(f"too short or too long: {e}")
    target.write_text("\n".join(f"{k}\n{stamp(a)} --> {stamp(b)}\n{t}\n" for k, (a, b, t) in enumerate(entries, 1)), encoding="utf-8")
    log.info(f"{target}: {len(entries)} entries, longest {max(len(e[2]) for e in entries)} characters, shortest "
             f"{min(b - a for a, b, _ in entries):.2f} s, fastest {max(len(t) / (b - a) for a, b, t in entries):.0f} characters a second")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
