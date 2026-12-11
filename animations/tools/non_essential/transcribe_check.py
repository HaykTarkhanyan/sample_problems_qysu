"""Ask Gemini to transcribe the TTS clips verbatim and compare HEARD with SCRIPT per beat, to catch words the voice
mangles (owner's review of the 100 prisoners draft, 2026-12-11: «սպառվեն» came out «պարվեն», «պարտվում» as
«պարտում», a glitch at «կա թղթիկ»). Ported from ughegh_amprop/03_shorts/tools/non_essential/transcribe_check.py.

Paid: gemini-3.8-flash, about $0.001 per clip; every call is a row in animations/gemini_ledger.csv.

Usage (from animations/; a few seconds per clip):
    uv run python tools/non_essential/transcribe_check.py narration/<scene>.hy.json media/narration/<scene>/ [--keys a b]
Writes <clip_dir>/transcripts.json and logs, per beat, the script words missing from what was heard and the heard
words that are not in the script (a quick pointer; read both texts before calling it a glitch).
"""
import argparse
import base64
import csv
import json
import logging
import re
import sys
import time
from datetime import datetime
from pathlib import Path

ANIM = Path(__file__).resolve().parents[2]
ROOT = ANIM.parent
sys.path.insert(0, str(ANIM / "tools"))
from tts_gemini import api_key, request  # noqa: E402

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "transcribe_check.log", encoding="utf-8")])
log = logging.getLogger("transcribe_check")
sys.stdout.reconfigure(encoding="utf-8")

API = "https://generativelanguage.googleapis.com/v1beta"
MODEL = "gemini-3.8-flash"
P_IN, P_OUT = 0.75, 3.75          # USD per 1M tokens, as in the ughegh tool
LEDGER = ANIM / "gemini_ledger.csv"
PROMPT = ("Transcribe this Armenian speech exactly as heard, in Armenian script. Write every number as words, exactly "
          "as pronounced. Do not correct or normalise anything: if a word is mispronounced, write what you hear. "
          "Output only the transcription.")


def words(s):
    """Armenian words only (letters U+0531-0556 and U+0561-0587; the marks ՝ ՞ ՛ ՜ ։ are not letters)."""
    s = s.lower()
    for m in "՞՛՜":
        s = s.replace(m, "")
    return re.findall(r"[Ա-Ֆա-և]+", s)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("beats", type=Path)
    ap.add_argument("clips", type=Path)
    ap.add_argument("--keys", nargs="*")
    ap.add_argument("--key-name", default="GEMINI_API_KEY")
    args = ap.parse_args()
    beats = {b["key"]: b["text"] for b in json.loads(args.beats.read_text(encoding="utf-8"))}
    if args.keys:
        missing = [k for k in args.keys if k not in beats]
        if missing:
            raise SystemExit(f"unknown beats: {missing}")
        beats = {k: beats[k] for k in args.keys}
    files = {k: m["file"] for k, m in json.loads((args.clips / "manifest.json").read_text(encoding="utf-8"))["beats"].items()}
    dest = args.clips / "transcripts.json"
    out = json.loads(dest.read_text(encoding="utf-8")) if dest.exists() else {}
    key = api_key(args.key_name)
    total, t0 = 0.0, time.time()
    new = not LEDGER.exists()
    for i, (k, text) in enumerate(beats.items(), 1):
        wav = args.clips / files[k]
        body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav",
                                                         "data": base64.b64encode(wav.read_bytes()).decode()}},
                                        {"text": PROMPT}]}], "generationConfig": {"temperature": 0}}
        resp = request("POST", f"{API}/models/{MODEL}:generateContent", key, body)
        cand = (resp.get("candidates") or [{}])[0]
        parts = (cand.get("content") or {}).get("parts")
        if not parts:
            log.error(f"{k}: no transcript returned (finishReason {cand.get('finishReason')}); "
                      f"listen to this clip by hand")
            out[k] = {"script": text, "heard": None, "error": cand.get("finishReason")}
            continue
        heard = "".join(p.get("text", "") for p in parts).strip()
        u = resp.get("usageMetadata", {})
        usd = u.get("promptTokenCount", 0) / 1e6 * P_IN + u.get("candidatesTokenCount", 0) / 1e6 * P_OUT
        total += usd
        with LEDGER.open("a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["datetime", "model", "what", "tokens_in", "tokens_out", "usd_est"])
                new = False
            w.writerow([datetime.now().isoformat(timespec="seconds"), MODEL, f"tts_check_{wav.name}",
                        u.get("promptTokenCount", 0), u.get("candidatesTokenCount", 0), round(usd, 5)])
        sw, hw = words(text), words(heard)
        lost = [x for x in sw if x not in hw]
        extra = [x for x in hw if x not in sw]
        out[k] = {"script": text, "heard": heard, "lost": lost, "extra": extra}
        log.info(f"{i}/{len(beats)} {k}: lost {lost} | extra {extra}")
    dest.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    log.info(f"wrote {dest}; {len(beats)} clips, ${total:.4f}, {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
