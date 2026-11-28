"""Turn Gemini's audible breath catches in narration clips down to near-silence, in place, without changing lengths.

The owner dislikes the inhales Gemini TTS inserts between sentences (2026-11-28). A breath is a run of 10 ms frames
(30 ms windows) that is quiet but not silent (-60..-22 dBFS), unvoiced (weak pitch periodicity) and noise-like (high
spectral flatness), 120-700 ms long, with silence or the clip start before it, speech after it, and at least 40 ms
of near-silence right after it. That last rule keeps word-initial «հ», «ս», «շ», which run straight into a vowel,
out of it. The detector was measured on the Shorts series in the ughegh_amprop repo (2026-11-27); no maintained
package detects TTS inhales, so it is written out here.

Each breath is multiplied by -40 dB with 20 ms fades on both sides; the sample count stays the same, so the manifest
durations and the scene timing stay valid. The softened spans go into manifest.json (`breaths_softened`); a beat
that has them is skipped, so a rerun after tts_gemini.py re-synthesized a changed beat treats only that beat. Run it
before tools/level_narration.py.

Usage (from animations/):
    uv run python tools/soften_breaths.py media/narration/<scene>/
Runtime: about 1-3 s per clip of 15-40 s (numpy, one core).
"""
import argparse
import json
import logging
import sys
import time
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
GAIN_DB = -40.0
FADE_S = 0.02

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "soften_breaths.log", encoding="utf-8")])
log = logging.getLogger("soften_breaths")


def load(path):
    with wave.open(str(path), "rb") as w:
        if w.getsampwidth() != 2:
            raise ValueError(f"{path}: expected 16-bit PCM, got {8 * w.getsampwidth()}-bit")
        params = w.getparams()
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
    if params.nchannels != 1:
        raise ValueError(f"{path}: expected mono, got {params.nchannels} channels")
    return params, x


def save(path, params, x):
    with wave.open(str(path), "wb") as w:
        w.setparams(params)
        w.writeframes(np.clip(np.round(x * 32768), -32768, 32767).astype(np.int16).tobytes())


def features(x, sr, hop=0.01, win=0.03):
    """Per frame: time, level (dBFS), spectral flatness, voicing (autocorrelation peak at 70-400 Hz pitch)."""
    h, n = int(hop * sr), int(win * sr)
    window = np.hanning(n)
    rows = []
    for i in range(0, len(x) - n, h):
        f = x[i:i + n] * window
        db = 20 * np.log10(np.sqrt(np.mean(f ** 2)) + 1e-9)
        spec = np.abs(np.fft.rfft(f)) + 1e-12
        flat = np.exp(np.mean(np.log(spec))) / np.mean(spec)
        ac = np.correlate(f, f, "full")[n - 1:]
        lo, hi = int(sr / 400), int(sr / 70)
        voiced = ac[lo:hi].max() / ac[0] if ac[0] > 0 else 0.0
        rows.append((i / sr, db, flat, voiced))
    return np.array(rows)


def breaths(feats):
    """(start s, end s) of each breath-like run; see the module docstring for the rules."""
    t, db, flat, vo = feats.T
    cand = (db > -60) & (db < -22) & (vo < 0.45) & (flat > 0.08)
    silent = db < -55
    speech = (db > -30) & (vo > 0.5)
    out, i, n = [], 0, len(t)
    while i < n:
        if not cand[i]:
            i += 1
            continue
        j = i
        while j < n and cand[j]:
            j += 1
        dur = t[min(j, n - 1)] - t[i]
        before = i == 0 or silent[max(0, i - 8):i].any()
        after = speech[j:min(n, j + 25)].any()
        gap_after = (db[j:min(n, j + 4)] < -50).all()
        if 0.12 <= dur <= 0.7 and before and after and gap_after:
            out.append((float(t[i]), float(t[min(j, n - 1)])))
        i = j
    return out


def soften(x, sr, spans):
    env = np.ones(len(x))
    g, fade = 10 ** (GAIN_DB / 20), int(FADE_S * sr)
    for a, b in spans:
        i, j = int(a * sr), min(len(x), int(b * sr) + int(0.03 * sr))   # the last frame's window reaches 30 ms on
        env[i:j] = g
        env[max(0, i - fade):i] = np.linspace(1, g, i - max(0, i - fade))
        env[j:min(len(x), j + fade)] = np.linspace(g, 1, min(len(x), j + fade) - j)
    return x * env


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("narration_dir", type=Path)
    args = ap.parse_args()
    t0 = time.time()
    man_path = args.narration_dir / "manifest.json"
    manifest = json.loads(man_path.read_text(encoding="utf-8"))
    total = 0
    for key, beat in manifest["beats"].items():
        if "breaths_softened" in beat:
            log.info("%-12s already treated (%d span(s))", key, len(beat["breaths_softened"]))
            continue
        wav = args.narration_dir / beat["file"]
        params, x = load(wav)
        spans = breaths(features(x, params.framerate))
        if spans:
            y = soften(x, params.framerate, spans)
            if len(y) != len(x):
                raise RuntimeError(f"{wav.name}: length changed")
            save(wav, params, y)
        beat["breaths_softened"] = [[round(a, 2), round(b, 2)] for a, b in spans]
        total += len(spans)
        log.info("%-12s %d breath(s): %s", key, len(spans), ", ".join(f"{a:.2f}-{b:.2f} s" for a, b in spans))
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    log.info("%d breath(s) softened by %.0f dB, done in %.1f s", total, GAIN_DB, time.time() - t0)


if __name__ == "__main__":
    main()
