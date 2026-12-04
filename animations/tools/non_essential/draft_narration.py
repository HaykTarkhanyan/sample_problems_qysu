"""Build a draft narration folder so a narrated scene can be rendered before (or between) voice runs.

For every beat of the narration JSON: if the real manifest (media/narration/<key>/) has the beat with the same text,
its clip is copied; otherwise a silent clip is written whose length is the beat's characters divided by the speaking
rate measured on the real clips (default 12.5 characters per second if there are none). The result goes to
media/narration_draft/<key>/, never into the real folder, so tts_gemini.py's reuse check is not fooled into skipping a
beat. Render the scene with the environment variable NARRATION_DRAFT=1 (scenes/narration.py then reads the draft).

Usage (from animations/, well under a second):
    uv run python tools/non_essential/draft_narration.py narration/<key>.en.json
    NARRATION_DRAFT=1 uv run python tools/render_check.py scenes/<key>_narrated.py <Scene>
"""
import json
import logging
import shutil
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ANIM = ROOT / "animations"
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "draft_narration.log", encoding="utf-8")])
log = logging.getLogger("draft_narration")


def silent_wav(path, seconds, rate=24000):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes(b"\x00\x00" * int(seconds * rate))


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    spec_path = Path(sys.argv[1])
    key = spec_path.name.split(".")[0]                      # narration/optim_gradient.en.json -> optim_gradient
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    real_dir = ANIM / "media" / "narration" / key
    draft_dir = ANIM / "media" / "narration_draft" / key
    draft_dir.mkdir(parents=True, exist_ok=True)
    real = json.loads((real_dir / "manifest.json").read_text(encoding="utf-8")) if (real_dir / "manifest.json").exists() \
        else {"beats": {}}
    rb = real.get("beats", {})
    chars = sum(len(b["text"]) for b in rb.values())
    secs = sum(b["seconds"] for b in rb.values())
    cps = chars / secs if secs else 12.5
    out = {"voice": real.get("voice"), "model": real.get("model"), "draft": True, "beats": {}}
    n_real = n_silent = 0
    for b in spec:
        prev = rb.get(b["key"])
        if prev and prev["text"] == b["text"] and (real_dir / prev["file"]).exists():
            shutil.copyfile(real_dir / prev["file"], draft_dir / prev["file"])
            out["beats"][b["key"]] = prev
            n_real += 1
        else:
            seconds = round(len(b["text"]) / cps + 0.4, 3)
            name = f"{b['key']}.wav"
            silent_wav(draft_dir / name, seconds)
            out["beats"][b["key"]] = {"text": b["text"], "file": name, "seconds": seconds, "silent": True}
            n_silent += 1
            log.info("silent %-16s %.1f s (%d chars at %.1f chars/s)", b["key"], seconds, len(b["text"]), cps)
    (draft_dir / "manifest.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("%s: %d real clips, %d silent placeholders -> %s", key, n_real, n_silent, draft_dir)


if __name__ == "__main__":
    main()
