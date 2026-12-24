"""NarratedScene: play pre-synthesized narration clips in sync with the animation.

Workflow (from animations/):
    1. write narration/<scene>.hy.json: [{"key": "...", "text": "..."}, ...], one beat per step of the scene;
    2. uv run python tools/tts_gemini.py beats narration/<scene>.hy.json media/narration/<scene>/
       (one Gemini TTS clip per beat, cached; writes manifest.json with each beat's duration);
    3. in the scene: subclass NarratedScene, set NARRATION_DIR, and wrap each step in
           self.say("key")            # starts the clip and its subtitle
           self.play(...)             # the animation for this beat
           self.finish_beat()         # waits until the clip has been spoken (plus a short pad)
       The video gets the audio track and an .srt subtitle file next to the MP4.

A missing manifest or beat raises at once (no silent narration gaps).
"""
import json
import os
from pathlib import Path

from manim import TAU, Scene, Wiggle, config

from voice_cues import Voice


def soft_wiggle(mob, scale_value=1.1):
    """A calm wiggle: one sway each way per call and a smaller swell. Owner, 2026-12-04: manim's default (6 shakes,
    in these videos usually within about 1 s, swelling up to 2.2x) was too harsh and too quick. The run time comes
    from self.play(..., run_time=...), so swapping it for Wiggle moves no timing."""
    return Wiggle(mob, scale_value=min(scale_value, 1.5), rotation_angle=0.006 * TAU, n_wiggles=2)


class NarratedScene(Scene):
    NARRATION_DIR: Path = None   # set in the subclass, e.g. Path(__file__).parents[1] / "media/narration/x"
    PAD = 0.35                   # silence after each beat, seconds

    def setup(self):
        if self.NARRATION_DIR is None:
            raise ValueError(f"{type(self).__name__}.NARRATION_DIR is not set")
        if os.environ.get("NARRATION_DRAFT"):
            # media/narration/<key> -> media/narration_draft/<key>, built by tools/non_essential/draft_narration.py:
            # real clips where the text is unchanged, silent placeholders of estimated length elsewhere
            d = Path(self.NARRATION_DIR)
            self.NARRATION_DIR = d.parent.parent / "narration_draft" / d.name
        manifest = Path(self.NARRATION_DIR) / "manifest.json"
        self._beats = json.loads(manifest.read_text(encoding="utf-8"))["beats"]
        self._beat_end = 0.0

    def say(self, key):
        """Start beat `key`: add its audio clip and subtitle at the current time; return its duration."""
        beat = self._beats[key]
        start = self.renderer.time
        self.add_sound(str(Path(self.NARRATION_DIR) / beat["file"]))
        self.add_subcaption(beat["text"], duration=beat["seconds"])
        self._beat_end = start + beat["seconds"] + self.PAD
        return beat["seconds"]

    def finish_beat(self):
        """Wait until the current beat's clip has been spoken."""
        rest = self._beat_end - self.renderer.time
        if rest > 0.01:
            self.wait(rest)

    def beat(self, key):
        """say(key), remembering the beat for until() and until_phrase(); returns its duration."""
        self._key, self._t0 = key, self.renderer.time
        self._dur = self.say(key)
        return self._dur

    def until(self, frac):
        """Wait until frac of the current beat's clip has been spoken."""
        rest = self._t0 + frac * self._dur - self.renderer.time
        if rest > 1 / config.frame_rate:      # a shorter wait is below one frame (manim warns and rounds it)
            self.wait(rest)

    def spoken(self, phrase):
        """Seconds from the start of the beat until the voice reaches `phrase`, by the pauses of the recorded clip
        (voice_cues.py); in a silent draft by the share of the text. Raises if the phrase is not in the beat's text.
        A scene with its own until_phrase() or cue times calls this too, never i / len(text): that is up to 2 s off."""
        voices = self.__dict__.setdefault("_voices", {})
        if self._key not in voices:
            beat = self._beats[self._key]
            voices[self._key] = Voice(beat["text"], Path(self.NARRATION_DIR) / beat["file"])
        return voices[self._key].find(phrase)

    def until_phrase(self, phrase, lead=0.3):
        """Wait until `lead` seconds before the voice reaches `phrase`, so that a picture arrives with its words."""
        rest = self._t0 + max(0.0, self.spoken(phrase) - lead) - self.renderer.time
        if rest > 1 / config.frame_rate:
            self.wait(rest)
