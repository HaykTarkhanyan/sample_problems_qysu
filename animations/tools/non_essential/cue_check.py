"""Do the pictures of a narrated video come with their words? For any scene based on scenes/narration.py.

Runs the scene with every animation skipped (no video is written) and compares, for every until_phrase(), the moment the voice
reaches the phrase with the moment the scene goes on; right is `lead` (0.3 s) before the word. The word times come from the
pauses of the recorded clips (scenes/voice_cues.py), whatever the scene itself uses. Also lists beats that run over their clip
(the next voice then starts late) and how evenly the matched pieces were read (a piece far from 1.0 may be matched wrongly).

Run it on the real voice before the first voiced render, from animations/ in the manim environment:
    python tools/non_essential/cue_check.py scenes/<key>_narrated.py <SceneClass> [--limit 0.4]
Exits 1 when a picture is more than --limit off or a beat runs more than --limit over. Runtime: 1.5 to 4 min on one core; use the
render bench (animations/cloud/bench/, with NARRATION_DRAFT= in front of the command).
Written 2026-12-24 from the two cue checks of the linear algebra videos.
"""
import argparse
import importlib.util
import logging
import sys
import time
from pathlib import Path

ANIM = Path(__file__).resolve().parents[2]
ROOT = ANIM.parent
sys.path.insert(0, str(ANIM / "scenes"))
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "cue_check.log", encoding="utf-8")])
log = logging.getLogger("cue_check")


def run(path, name, rate):
    """The scene after a run without pictures, with `cues` and `beats_done`."""
    from manim import tempconfig

    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[path.stem] = module
    spec.loader.exec_module(module)

    class Timed(getattr(module, name)):
        def setup(self):
            self.cues, self.beats_done = [], []
            super().setup()

        def until_phrase(self, phrase, lead=0.3, **kw):
            super().until_phrase(phrase, lead=lead, **kw)
            self.cues.append((self._key, phrase, lead, self.renderer.time - self._t0))

        def finish_beat(self, *a, **kw):
            self.beats_done.append((self._key, self.renderer.time - self._beat_end))
            super().finish_beat(*a, **kw)

    with tempconfig({"from_animation_number": 10 ** 6, "disable_caching": True, "progress_bar": "none", "verbosity": "ERROR",
                     "frame_rate": rate, "media_dir": str(ANIM / "media"), "output_file": "cue_check_tmp"}):
        scene = Timed()
        scene.render()
    return scene


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("scene", type=Path)
    ap.add_argument("name")
    ap.add_argument("--limit", type=float, default=0.4)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    t0 = time.time()
    scene = run(a.scene, a.name, a.fps)
    from voice_cues import Voice
    voices, bad, share_off = {}, 0, 0
    for key, phrase, lead, start in scene.cues:
        beat = scene._beats[key]
        if key not in voices:
            v = voices[key] = Voice(beat["text"], Path(scene.NARRATION_DIR) / beat["file"])
            for text, s, e, speed in v.pieces():
                if len(text) > 25 and not 0.7 < speed < 1.4:
                    log.warning(f"     {key} {s:5.1f}-{e:5.1f} s was read at {speed:.2f} of the clip's pace: {text[:60]}")
        due = max(0.0, voices[key].find(phrase) - lead)
        share = max(0.0, beat["text"].find(phrase) / len(beat["text"]) * beat["seconds"] - lead)
        off, share_off = start - due, share_off + (abs(share - due) > a.limit)
        if abs(off) > a.limit:
            bad += 1
            log.error(f"{'LATE' if off > 0 else 'SOON'} {off:+5.2f} s  {key} at {due + lead:.1f} s: {phrase}")
    for key, over in scene.beats_done:
        if over > a.limit:
            bad += 1
            log.error(f"OVER {key} runs {over:.2f} s over its clip")
    log.info(f"{len(scene.cues)} cues, {len(scene.beats_done)} beats: {bad} problem(s) over {a.limit} s; the share of the text would put "
             f"{share_off} cues off; video {scene.renderer.time:.1f} s; done in {time.time() - t0:.0f} s")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
