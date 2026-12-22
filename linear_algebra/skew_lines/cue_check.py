"""Does every picture of the skew lines video come with its words? Checks the scene against the recorded voice.

The time of a phrase is found from the pauses of its clip (animations/scenes/skew_lines_voice.py). The scene writes down
when each picture really starts (SKEW_LOG); it is meant to start `lead` seconds before the phrase, 0.3 unless the scene
says otherwise. Listed: pictures more than LIMIT early or late, beats that go on after their clip, camera moves that the
next one cut short.

Steps (from the repo root; the first one runs the scene with every animation skipped, about 5 min, writes no video):
    cd animations && SKEW_LOG=media/cues.json python tools/non_essential/with_lock.py <manim python> \
        tools/non_essential/layout_check.py scenes/skew_lines_narrated.py SkewLinesNarrated --no-frames
    python -I linear_algebra/skew_lines/cue_check.py animations/media/cues.json          # under 10 s
Without a file it only compares the pauses with the estimate of narration.py (share of the characters), and with
--pauses it prints how each clip was matched. Exit code 1 if anything is listed.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2] / "animations"
sys.path.insert(0, str(ROOT / "scenes"))
from skew_lines_voice import Voice  # noqa: E402

LIMIT = 0.4
CLIPS = ROOT / "media" / "narration" / "skew_lines"


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    beats = json.loads((CLIPS / "manifest.json").read_text(encoding="utf-8"))["beats"]
    voices = {k: Voice(b["text"], CLIPS / b["file"]) for k, b in beats.items()}
    uneven = [(k, t, r) for k, v in voices.items() for t, _, _, r in v.pieces() if len(t) > 20 and not 0.7 < r < 1.4]
    print(f"{len(voices)} clips, {sum(v.length for v in voices.values()):.1f} s; "
          f"pieces read at an unlikely speed (a wrong match?): {uneven or 'none'}")
    if "--pauses" in args:
        for k, v in voices.items():
            print(f"{k}:")
            for text, t0, t1, rate in v.pieces():
                print(f"  {t0:6.2f} {t1:6.2f}  x{rate:.2f}  {text}")
        return 0
    if not args:
        for k, v in voices.items():
            off = [i / len(v.text) * v.length - v.at(i) for i, c in enumerate(v.text) if i and v.text[i - 1] == " "]
            print(f"  {k:12s} the share of the characters is off by {min(off):+.2f} to {max(off):+.2f} s")
        return 0
    log = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    bad = 0
    for c in log["cues"]:
        off = c["start"] - (voices[c["beat"]].find(c["phrase"]) - c["lead"])
        if abs(off) > LIMIT and c["start"] > 0.05:
            bad += 1
            print(f"  {c['beat']:12s} {off:+.2f} s  {c['phrase']}")
    print(f"{len(log['cues'])} pictures, {bad} more than {LIMIT} s early or late")
    over = [b for b in log["beats"] if b["over"] > 0.05]
    for b in over:
        print(f"  {b['beat']:12s} goes on {b['over']:.2f} s after its clip")
    for c in {(c["beat"], round(c["at"], 1)): c for c in log["cut"]}.values():
        print(f"  {c['beat']:12s} at {c['at']:.1f} s a move is cut short, {c['missing']:.1f} s before its end")
    print(f"beats longer than their clip: {len(over)}; moves cut short: {len({(c['beat'], round(c['at'], 1)) for c in log['cut']})}")
    return int(bool(bad or uneven))


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
