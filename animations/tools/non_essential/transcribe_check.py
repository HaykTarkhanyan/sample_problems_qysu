"""Ask Gemini to transcribe the TTS clips verbatim and compare HEARD with SCRIPT per beat, to catch words the voice
mangles (owner's review of the 100 prisoners draft, 2026-12-11: «սպառվեն» came out «պարվեն», «պարտվում» as
«պարտում», a glitch at «կա թղթիկ»). Ported from ughegh_amprop/03_shorts/tools/non_essential/transcribe_check.py.

Paid: gemini-3.8-flash, about $0.001 per clip; every call is a row in animations/gemini_ledger.csv.

Usage (from animations/; a few seconds per clip):
    uv run python tools/non_essential/transcribe_check.py narration/<scene>.hy.json media/narration/<scene>/ [--keys a b] [--batch]
--batch sends all clips as one Batch API job at half price (usually minutes, at most 24 h; run it in the background). The
clips go out as MP3 then, because one job may carry 20 MB and ten minutes of WAV are 39 MB in base64.
Writes <clip_dir>/transcripts.json and logs, per beat, the script words missing from what was heard and the heard
words that are not in the script (a quick pointer; read both texts before calling it a glitch).
"""
import argparse
import base64
import csv
import json
import logging
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ANIM = Path(__file__).resolve().parents[2]
ROOT = ANIM.parent
sys.path.insert(0, str(ANIM / "tools"))
from tts_gemini import api_key, find_inlined, request  # noqa: E402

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


def ask(wav, mp3=False):
    """The request for one clip."""
    data, mime = wav.read_bytes(), "audio/wav"
    if mp3:
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-b:a", "96k", "-f", "mp3", "-"], capture_output=True, check=True)
        data, mime = r.stdout, "audio/mp3"
    return {"contents": [{"role": "user", "parts": [{"inlineData": {"mimeType": mime, "data": base64.b64encode(data).decode()}},
                                                    {"text": PROMPT}]}], "generationConfig": {"temperature": 0},
            "safetySettings": [{"category": f"HARM_CATEGORY_{c}", "threshold": "BLOCK_NONE"} for c in
                               ("HARASSMENT", "HATE_SPEECH", "SEXUALLY_EXPLICIT", "DANGEROUS_CONTENT")]}      # our own mathematics


def batch_answers(requests, key, name):
    """{beat: response} of one Batch API job with all requests, asked for every 20 s until it is done."""
    body = {"batch": {"display_name": f"check-{name}-{datetime.now():%Y%m%d-%H%M}", "input_config": {"requests": {"requests": [
        {"request": r, "metadata": {"key": k}} for k, r in requests.items()]}}}}
    log.info(f"batch of {len(requests)} clips, {len(json.dumps(body)) / 1e6:.1f} MB")
    resp = request("POST", f"{API}/models/{MODEL}:batchGenerateContent", key, body)
    job = resp.get("name") or resp.get("metadata", {}).get("name")
    if not job:
        raise SystemExit(f"no batch name in the response: {json.dumps(resp)[:500]}")
    t0 = time.time()
    while True:
        st = request("GET", f"{API}/{job}", key)
        state = st.get("metadata", {}).get("state") or st.get("state") or "?"
        log.info(f"batch {job}: {state}, {time.time() - t0:.0f} s")
        if any(x in state for x in ("FAILED", "CANCELLED", "EXPIRED")):
            raise SystemExit(f"batch ended in {state}: {json.dumps(st.get('error', st))[:800]}")
        if st.get("done") or "SUCCEEDED" in state:
            break
        time.sleep(20)
    items = find_inlined(st)
    if items is None:
        raise SystemExit("the batch is done, but its answers are not inline")
    got = {}
    for it in items:
        if it.get("error"):
            raise SystemExit(f"{it.get('metadata')}: {json.dumps(it['error'])[:300]}")
        got[it["metadata"]["key"]] = it["response"]
    return got


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("beats", type=Path)
    ap.add_argument("clips", type=Path)
    ap.add_argument("--keys", nargs="*")
    ap.add_argument("--key-name", default="GEMINI_API_KEY")
    ap.add_argument("--batch", action="store_true", help="one Batch API job at half price")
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
    answers = batch_answers({k: ask(args.clips / files[k], mp3=True) for k in beats}, key, args.clips.name) if args.batch else {}
    price = 0.5 if args.batch else 1.0
    for i, (k, text) in enumerate(beats.items(), 1):
        wav = args.clips / files[k]
        resp = answers[k] if args.batch else request("POST", f"{API}/models/{MODEL}:generateContent", key, ask(wav))
        cand = (resp.get("candidates") or [{}])[0]
        parts = (cand.get("content") or {}).get("parts")
        if not parts:
            log.error(f"{k}: no transcript returned (finishReason {cand.get('finishReason')}); "
                      f"listen to this clip by hand")
            out[k] = {"script": text, "heard": None, "error": cand.get("finishReason")}
            continue
        heard = "".join(p.get("text", "") for p in parts).strip()
        u = resp.get("usageMetadata", {})
        usd = price * (u.get("promptTokenCount", 0) / 1e6 * P_IN + u.get("candidatesTokenCount", 0) / 1e6 * P_OUT)
        total += usd
        with LEDGER.open("a", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            if new:
                w.writerow(["datetime", "model", "what", "tokens_in", "tokens_out", "usd_est"])
                new = False
            w.writerow([datetime.now().isoformat(timespec="seconds"), MODEL + (" (batch)" if args.batch else ""), f"tts_check_{wav.name}",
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
