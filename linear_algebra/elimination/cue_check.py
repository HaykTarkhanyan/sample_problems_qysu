"""Do the pictures of the elimination video come with their words? Runs the scene with every animation skipped and compares, for
each anchor (until_phrase), the time the word is spoken with the time its picture starts (0.3 s before the word is right).
The word times come from the pauses of the real clips (animations/scenes/elimination_cues.py), not from the script.

Run from animations/ with the manim environment, through the lock (2-6 min, no video is written):
    PY tools/non_essential/with_lock.py PY ../linear_algebra/elimination/cue_check.py
Needs the clips in animations/media/narration/elimination/. Logs to logs/cue_check_elimination.log at the repo root and exits 1
when an anchor is more than 0.4 s off, or a beat runs more than 0.4 s over its clip. For comparison it also says how many
anchors the share of the text (scenes/narration.py) would have put more than 0.4 s off.
"""
import logging
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "animations" / "scenes"))
LIMIT = 0.4
log = logging.getLogger("cue_check")


def run():
    """The scene after a run without pictures."""
    from manim import tempconfig
    from elimination_narrated import EliminationNarrated

    class Timed(EliminationNarrated):
        over = {}

        def finish_beat(self):
            self.over.setdefault(self._key, self.renderer.time - self._beat_end)
            super().finish_beat()

    with tempconfig({"from_animation_number": 10 ** 6, "disable_caching": True, "progress_bar": "none", "verbosity": "ERROR",
                     "frame_rate": 60, "media_dir": str(ROOT / "animations" / "media"), "output_file": "cue_check_tmp"}):
        scene = Timed()
        scene.render()
    return scene


def main():
    (ROOT / "logs").mkdir(exist_ok=True)
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", handlers=[
        logging.StreamHandler(sys.stdout), logging.FileHandler(ROOT / "logs" / "cue_check_elimination.log", encoding="utf-8")])
    t0 = time.time()
    scene = run()
    bad = share_off = 0
    for key, phrase, start, due, now in scene.anchors:
        beat = scene._beats[key]
        share = beat["text"].find(phrase) / len(beat["text"]) * beat["seconds"] - 0.3
        by_share = max(0.0, share) - max(0.0, due - start)
        off = max(now, due) - max(start, due)                     # until_phrase waits for a word, so a picture is never early
        share_off += abs(by_share) > LIMIT
        bad += off > LIMIT
        note = "LATE" if off > LIMIT else "ok  "
        log.log(logging.ERROR if off > LIMIT else logging.INFO,
                f"{note} {key:12s} word at {due - start + 0.3:5.2f}  picture {off:+5.2f}  by share {by_share:+5.2f}  {phrase}")
        if beat["text"].count(phrase) > 1:
            log.warning(f"     {key}: '{phrase}' is in the text more than once, the first one counts")
    for key, over in scene.over.items():
        if over > LIMIT:
            bad += 1
            log.error(f"OVER {key} runs {over:.2f} s over its clip")
    log.info(f"{len(scene.anchors)} anchors: {bad} problem(s) over {LIMIT} s; by the share of the text {share_off} would be off; "
             f"video {scene.renderer.time:.1f} s, check {time.time() - t0:.0f} s")
    return bad


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
