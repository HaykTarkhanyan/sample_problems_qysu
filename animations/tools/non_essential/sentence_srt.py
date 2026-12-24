"""Subtitles of a voiced video with one entry per sentence, from the .srt with one entry per beat.

The start of every beat comes from the .srt that the render writes next to the video, the time of every sentence inside
it from the pauses of the recorded clip (animations/scenes/voice_cues.py). A sentence of more than LONGEST characters
is split, best at a comma or another mark inside it, otherwise before «և», «որ» or «կամ». A long piece with none of these stops
the tool: name the words that start its second half with --cut. The text stays exactly as spoken.

Usage (from animations/, under 10 s):
    python tools/non_essential/sentence_srt.py <folder>/<Name>Narrated.srt media/narration/<key>/ [--cut "words" "other words"]
Writes <folder>/<Name>Narrated_sentences.srt. Exit code 1 if an entry is too long or the text changed.
Written for the skew lines video, for all videos since 2026-12-24.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]                # animations/
sys.path.insert(0, str(ROOT / "scenes"))
from voice_cues import Voice  # noqa: E402

LONGEST = 90                                 # characters in one entry


def split(text, a, b, named=()):
    """text[a:b] as pieces (from, to) of at most LONGEST characters, cut where the two halves are most alike."""
    if len(text[a:b].strip()) <= LONGEST:
        return [(a, b)]
    end = a + len(text[a:b].rstrip())                                # a cut at the very end would leave the same piece again
    ways = [[a + m.end() for m in re.finditer(places, text[a:b])] for places in (r"(?<=[.,՝]) ", r" (?=(?:և|որ|կամ) )")]
    for cuts in (*ways, [text.find(words, a, b) for words in named]):
        cuts = [c for c in cuts if a < c < end]
        if cuts:
            c = min(cuts, key=lambda c: abs((a + b) / 2 - c))
            return split(text, a, c, named) + split(text, c, b, named)
    raise ValueError(f"no place to split, name the words that start the second half with --cut: {text[a:b]!r}")


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main(path, clips, named=()):
    sys.stdout.reconfigure(encoding="utf-8")
    beats = json.loads((clips / "manifest.json").read_text(encoding="utf-8"))["beats"]
    unknown = [words for words in named if not any(words in b["text"] for b in beats.values())]
    if unknown:
        raise ValueError(f"--cut words that are not in the narration: {unknown}")
    blocks = re.findall(r"\d+\n(\d\d):(\d\d):(\d\d),(\d+) --> .*\n(.+)", path.read_text(encoding="utf-8"))
    if [b[4].strip() for b in blocks] != [b["text"].strip() for b in beats.values()]:
        raise ValueError(f"{path}: the beats are not those of {clips}")
    out = []                                                         # [from, to, text]
    for (h, m, s, ms, text), beat in zip(blocks, beats.values()):
        t0, voice = int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000, Voice(beat["text"], clips / beat["file"])
        text, ends = beat["text"], [m.end() for m in re.finditer(r"։\s*", beat["text"])]
        for a, b in zip([0, *ends], [*ends, len(text)]):
            for c, d in split(text, a, b, named) if text[a:b].strip() else []:
                last = voice.last if d >= len(text) else next((q for i, q, _ in voice.knots if i == d), voice.at(d))
                out.append([t0 + voice.at(c), t0 + last, text[c:d].strip()])
    for x, y in zip(out, [*out[1:], [out[-1][1] + 9, 0, ""]]):       # it stays a moment, but not into the next one
        x[1] = min(x[1] + 0.8, y[0] - 0.02)
    said = " ".join(x[2] for x in out)
    same = said.split() == " ".join(b["text"] for b in beats.values()).split()
    longest = max(len(x[2]) for x in out)
    fast = max(out, key=lambda x: len(x[2]) / (x[1] - x[0]))
    new = path.with_name(path.stem + "_sentences.srt")
    new.write_text("\n".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{t}\n" for i, (a, b, t) in enumerate(out, 1)), encoding="utf-8")
    print(f"{new}: {len(out)} entries, longest {longest} characters, shortest {min(b - a for a, b, _ in out):.1f} s, "
          f"at most {len(fast[2]) / (fast[1] - fast[0]):.0f} characters a second; text unchanged: {same}; "
          f"in order: {all(x[0] < x[1] < y[0] for x, y in zip(out, out[1:]))}")
    return int(not same or longest > LONGEST)


if __name__ == "__main__":
    if len(sys.argv) < 3 or (len(sys.argv) > 3 and sys.argv[3] != "--cut"):
        sys.exit(__doc__)
    sys.exit(main(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[4:]))
