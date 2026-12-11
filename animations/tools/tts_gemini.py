"""Gemini text-to-speech for narration tests (standard library only, no SDK).

Usage (from animations/):
    uv run python tools/tts_gemini.py say TEXT_FILE OUT.wav [--voice Sadaltager] [--model gemini-3.8-flash-tts]
                                     [--style "calm university lecturer"]
    uv run python tools/tts_gemini.py beats narration/<scene>.hy.json media/narration/<scene>/
    uv run python tools/tts_gemini.py voices [--lang hy-AM]
    uv run python tools/tts_gemini.py batch-submit narration/<scene>.hy.json media/narration/<scene>/
    uv run python tools/tts_gemini.py batch-fetch media/narration/<scene>/ [--wait]

`batch-submit` sends the beats that need a new clip as one Batch API job (half price, done within 24 h, often in
minutes) and writes batch.json next to the manifest; `batch-fetch` writes the clips and the manifest when the job has
succeeded (--wait keeps polling every 30 s, for a background run). The ledger rows say "(batch)".

`beats` synthesizes one clip per beat and writes manifest.json (text and duration per beat), which a scene
based on scenes/narration.py (NarratedScene) reads to play each clip and wait until it has been spoken.

The API key is read from the environment variable named by --key-name (default GEMINI_API_KEY_VOICE) or, if
unset, from the line KEY=... in ~/OneDrive/Desktop/00_notes/.secrets/api_keys.env. The key is never printed.
Every synthesis call appends one row to animations/tts_ledger.csv (date, model, voice, characters, tokens, audio
seconds, estimated USD), so the spend is answerable from data.

Runtime: about 5-20 s per clip of 20-40 s audio (network bound). Prices used for the estimate are the ones the
research found on 2026-11-24 (_knowledge/manim_llm_video/research.md): Flash TTS $0.50 per 1M input tokens and
$9 per 1M audio tokens, Flash-Lite TTS $6 per 1M audio tokens; they roughly double from 2027-01-01.
"""
import argparse
import base64
import csv
import io
import json
import logging
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENV_FILE = Path.home() / "OneDrive/Desktop/00_notes/.secrets/api_keys.env"
LEDGER = Path(__file__).resolve().parents[1] / "tts_ledger.csv"
API = "https://generativelanguage.googleapis.com/v1beta"
# Owner's choice after the listening test on 2026-11-24 (DECISIONS #29): Sadaltager on 3.8 Flash TTS
DEFAULT_VOICE = "Sadaltager"
DEFAULT_MODEL = "gemini-3.8-flash-tts"
DEFAULT_STYLE = "Calm, clear university lecturer explaining mathematics to students, moderate pace"
PRICES = {  # USD per 1M tokens: (text input, audio output)
    "gemini-3.8-flash-tts": (0.50, 9.0),
    "gemini-3.8-flash-lite-tts": (0.50, 6.0),
}
# Batch API: half price (pricing page, checked 2026-12-11 via Context7: 3.8 Flash TTS batch $0.25 text / $4.50 audio
# per 1M tokens through 2026-12-31, doubling from 2027-01-01); results within 24 h, often much sooner.
PRICES_BATCH = {m: (p_in / 2, p_out / 2) for m, (p_in, p_out) in PRICES.items()}
AUDIO_TOKENS_PER_S = 25      # ledger: 719 tokens for 28.8 s, 568 for 22.7 s
CHARS_PER_S = 12.0           # Armenian narration, measured on the voiced videos (lean_riemann/PLAN.md)

(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "tts_gemini.log", encoding="utf-8")])
log = logging.getLogger("tts_gemini")


def api_key(name):
    key = os.environ.get(name)
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            if line.strip().startswith(name + "="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
    if not key:
        raise SystemExit(f"API key {name} not found in the environment or in {ENV_FILE}")
    return key


def request(method, url, key, body=None, retries=6):
    """One API call. 429 (rate limit) and 5xx are retried with growing waits, honouring the server's
    suggested retryDelay; any other error, or running out of retries, raises."""
    data = json.dumps(body).encode("utf-8") if body is not None else None
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=data, method=method,
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            text = e.read().decode("utf-8", "replace")
            if (e.code == 429 or e.code >= 500) and attempt < retries:
                wait = 10 * 2 ** attempt
                m = re.search(r'"retryDelay":\s*"(\d+(?:\.\d+)?)s"', text)
                if m:
                    wait = max(wait, float(m.group(1)) + 1)
                if wait > 300:
                    # a daily quota (2026-11-24: the free tier gave a 44156 s delay after about 10 TTS calls)
                    log.error("HTTP %s with a %.0f s retry delay: quota exhausted for this key, try --key-name "
                              "with another project's key or wait. %s", e.code, wait, text[:300])
                    raise
                log.warning("HTTP %s, retry %d/%d in %.0f s", e.code, attempt + 1, retries, wait)
                time.sleep(wait)
                continue
            log.error("HTTP %s from %s: %s", e.code, url.split("?")[0], text[:800])
            raise


def to_wav(audio, mime):
    """The API returns a WAV by default; wrap raw 16-bit PCM (24 kHz mono) if that is what came back."""
    if audio[:4] == b"RIFF":
        return audio
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(audio)
    log.info("wrapped raw PCM (%s) into WAV", mime)
    return buf.getvalue()


def say(args):
    key = api_key(args.key_name)
    text = Path(args.text_file).read_text(encoding="utf-8").strip()
    part = {"text": text}
    if args.style:
        part["speech_metadata"] = {"style": args.style}
    body = {"contents": [{"role": "user", "parts": [part]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"voice": args.voice}}}}
    t0 = time.time()
    resp = request("POST", f"{API}/models/{args.model}:generateContent", key, body)
    inline = resp["candidates"][0]["content"]["parts"][0]["inlineData"]
    wav = to_wav(base64.b64decode(inline["data"]), inline.get("mimeType", "?"))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(wav)
    with wave.open(str(out), "rb") as w:
        seconds = w.getnframes() / w.getframerate()
    usage = resp.get("usageMetadata", {})
    tin, tout = usage.get("promptTokenCount", 0), usage.get("candidatesTokenCount", 0)
    p_in, p_out = PRICES.get(args.model, (0.0, 0.0))
    usd = tin * p_in / 1e6 + tout * p_out / 1e6
    log.info("%s | voice %s | %d chars | tokens in %d, audio %d | %.1f s audio | ~$%.4f | %.1f s wall | %s",
             args.model, args.voice, len(text), tin, tout, seconds, usd, time.time() - t0, out)
    new = not LEDGER.exists()
    with LEDGER.open("a", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        if new:
            wr.writerow(["datetime", "model", "voice", "chars", "tokens_in", "tokens_audio", "audio_s", "usd_est", "out"])
        wr.writerow([datetime.now().isoformat(timespec="seconds"), args.model, args.voice, len(text), tin, tout,
                     f"{seconds:.1f}", f"{usd:.5f}", out.name])


def beats(args):
    """Synthesize every beat of a narration JSON ([{"key", "text"}, ...]) into OUT_DIR/<key>.wav and write
    OUT_DIR/manifest.json with each beat's text and duration. A beat whose text, voice and model are unchanged
    since the last run is reused (no API call)."""
    spec = json.loads(Path(args.beats_file).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    man_path = out_dir / "manifest.json"
    old = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    manifest = {"voice": args.voice, "model": args.model, "style": args.style, "beats": {}}
    # start from the old entries, so a run that stops early (quota) keeps the beats it has not reached yet: an
    # unchanged one is reused next time, a changed one still differs in text and is synthesized then. Without this
    # a quota error on 2026-12-05 left manifests with only the beats before the failure (repaired by hand).
    if old.get("voice") == args.voice and old.get("model") == args.model and old.get("style") == args.style:
        manifest["beats"] = {b["key"]: old["beats"][b["key"]] for b in spec if b["key"] in old.get("beats", {})}
    for b in spec:
        wav = out_dir / f"{b['key']}.wav"
        prev = old.get("beats", {}).get(b["key"])
        if (prev and prev["text"] == b["text"] and old.get("voice") == args.voice and old.get("model") == args.model
                and old.get("style") == args.style and wav.exists()):
            log.info("reuse %s (%.1f s)", b["key"], prev["seconds"])
            manifest["beats"][b["key"]] = prev
            continue
        txt = out_dir / f"{b['key']}.txt"
        txt.write_text(b["text"], encoding="utf-8")
        say(argparse.Namespace(key_name=args.key_name, text_file=str(txt), out=str(wav), voice=args.voice,
                               model=args.model, style=args.style))
        with wave.open(str(wav), "rb") as w:
            seconds = w.getnframes() / w.getframerate()
        manifest["beats"][b["key"]] = {"text": b["text"], "file": wav.name, "seconds": round(seconds, 3)}
        # saved after every beat, so a failure later keeps the clips already paid for
        man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    total = sum(v["seconds"] for v in manifest["beats"].values())
    log.info("manifest %s: %d beats, %.1f s of speech", man_path, len(manifest["beats"]), total)


def tts_body(text, voice, style):
    part = {"text": text}
    if style:
        part["speech_metadata"] = {"style": style}
    return {"contents": [{"role": "user", "parts": [part]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"voice": voice}}}}


def batch_submit(args):
    """Submit every beat that needs a new clip (same reuse rule as `beats`) as ONE Batch API job at half price.
    Writes OUT_DIR/batch.json (the job name and the requested beats); `batch-fetch` collects the clips later."""
    spec = json.loads(Path(args.beats_file).read_text(encoding="utf-8"))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    pending = out_dir / "batch.json"
    if pending.exists():
        raise SystemExit(f"{pending} exists: a batch is still open; run batch-fetch first (or delete it after checking)")
    man_path = out_dir / "manifest.json"
    old = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    same = old.get("voice") == args.voice and old.get("model") == args.model and old.get("style") == args.style
    force = set(getattr(args, "force", None) or [])
    unknown = force - {b["key"] for b in spec}
    if unknown:
        raise SystemExit(f"--force names beats that are not in {args.beats_file}: {sorted(unknown)}")
    todo = [b for b in spec
            if b["key"] in force or not (same and old.get("beats", {}).get(b["key"], {}).get("text") == b["text"]
                                         and (out_dir / f"{b['key']}.wav").exists())]
    if not todo:
        log.info("all %d beats are up to date, nothing to submit", len(spec))
        return
    chars = sum(len(b["text"]) for b in todo)
    est_s = chars / CHARS_PER_S
    p_in, p_out = PRICES_BATCH.get(args.model, (0.0, 0.0))
    est = est_s * AUDIO_TOKENS_PER_S * p_out / 1e6 + chars / 4 * p_in / 1e6
    log.info("submitting %d of %d beats, %d characters, about %.0f s of speech, about $%.3f at batch prices",
             len(todo), len(spec), chars, est_s, est)
    body = {"batch": {"display_name": f"tts-{out_dir.name}-{datetime.now():%Y%m%d-%H%M}",
                      "input_config": {"requests": {"requests": [
                          {"request": tts_body(b["text"], args.voice, args.style), "metadata": {"key": b["key"]}}
                          for b in todo]}}}}
    key = api_key(args.key_name)
    resp = request("POST", f"{API}/models/{args.model}:batchGenerateContent", key, body)
    name = resp.get("name") or resp.get("metadata", {}).get("name")
    if not name:
        raise SystemExit(f"no batch name in the response: {json.dumps(resp)[:500]}")
    pending.write_text(json.dumps({"name": name, "submitted": datetime.now().isoformat(timespec="seconds"),
                                   "voice": args.voice, "model": args.model, "style": args.style,
                                   "beats": {b["key"]: b["text"] for b in todo}, "spec": args.beats_file},
                                  ensure_ascii=False, indent=2), encoding="utf-8")
    log.info("batch %s submitted; collect with: tools/tts_gemini.py batch-fetch %s", name, out_dir)


def find_inlined(obj):
    """The list of inlined responses wherever the batch status puts it (response.inlinedResponses[.inlinedResponses]
    or dest.inlinedResponses)."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == "inlinedResponses":
                return v.get("inlinedResponses", v) if isinstance(v, dict) else v
            got = find_inlined(v)
            if got is not None:
                return got
    return None


def batch_fetch(args):
    """Check the open batch of OUT_DIR once (or every 30 s with --wait, for a background run); when it has
    succeeded, write the clips, merge them into manifest.json and add one ledger row per clip at batch prices."""
    out_dir = Path(args.out_dir)
    pend_path = out_dir / "batch.json"
    if not pend_path.exists():
        raise SystemExit(f"no open batch in {out_dir}")
    pend = json.loads(pend_path.read_text(encoding="utf-8"))
    key = api_key(args.key_name)
    t0 = time.time()
    while True:
        st = request("GET", f"{API}/{pend['name']}", key)
        state = st.get("metadata", {}).get("state") or st.get("state") or "?"
        log.info("batch %s: %s, done=%s, %.0f s since this check started", pend["name"], state, st.get("done"),
                 time.time() - t0)
        if state in ("JOB_STATE_FAILED", "JOB_STATE_CANCELLED", "JOB_STATE_EXPIRED", "BATCH_STATE_FAILED",
                     "BATCH_STATE_CANCELLED", "BATCH_STATE_EXPIRED"):
            raise SystemExit(f"batch ended in {state}: {json.dumps(st.get('error', st))[:800]}")
        if st.get("done") or state in ("JOB_STATE_SUCCEEDED", "BATCH_STATE_SUCCEEDED"):
            break
        if not args.wait:
            return
        time.sleep(30)
    items = find_inlined(st)
    if items is None:
        rf = (st.get("response") or {}).get("responsesFile") or (st.get("dest") or {}).get("fileName")
        if not rf:
            (out_dir / "batch_status.json").write_text(json.dumps(st, indent=2)[:200000], encoding="utf-8")
            raise SystemExit(f"batch done but no inlined responses or responses file; status saved to {out_dir}")
        raise SystemExit(f"results are in a file ({rf}); downloading files is not implemented yet")
    man_path = out_dir / "manifest.json"
    old = json.loads(man_path.read_text(encoding="utf-8")) if man_path.exists() else {}
    same = (old.get("voice") == pend["voice"] and old.get("model") == pend["model"]
            and old.get("style") == pend["style"])
    manifest = {"voice": pend["voice"], "model": pend["model"], "style": pend["style"],
                "beats": dict(old.get("beats", {})) if same else {}}
    p_in, p_out = PRICES_BATCH.get(pend["model"], (0.0, 0.0))
    got, failed, total_usd = set(), [], 0.0
    for it in items:
        k = (it.get("metadata") or {}).get("key")
        if k not in pend["beats"]:
            raise SystemExit(f"a response without a known metadata key: {json.dumps(it)[:300]}")
        if "error" in it or "response" not in it:
            failed.append((k, json.dumps(it.get("error", it))[:300]))
            continue
        resp = it["response"]
        inline = resp["candidates"][0]["content"]["parts"][0]["inlineData"]
        wav = out_dir / f"{k}.wav"
        wav.write_bytes(to_wav(base64.b64decode(inline["data"]), inline.get("mimeType", "?")))
        with wave.open(str(wav), "rb") as w:
            seconds = w.getnframes() / w.getframerate()
        text = pend["beats"][k]
        (out_dir / f"{k}.txt").write_text(text, encoding="utf-8")
        manifest["beats"][k] = {"text": text, "file": wav.name, "seconds": round(seconds, 3)}
        usage = resp.get("usageMetadata", {})
        tin, tout = usage.get("promptTokenCount", 0), usage.get("candidatesTokenCount", 0)
        usd = tin * p_in / 1e6 + tout * p_out / 1e6
        total_usd += usd
        new = not LEDGER.exists()
        with LEDGER.open("a", newline="", encoding="utf-8") as fh:
            wr = csv.writer(fh)
            if new:
                wr.writerow(["datetime", "model", "voice", "chars", "tokens_in", "tokens_audio", "audio_s", "usd_est", "out"])
            wr.writerow([datetime.now().isoformat(timespec="seconds"), f"{pend['model']} (batch)", pend["voice"],
                         len(text), tin, tout, f"{seconds:.1f}", f"{usd:.5f}", wav.name])
        got.add(k)
        log.info("%s: %.1f s, tokens in %d, audio %d, ~$%.4f", k, seconds, tin, tout, usd)
    # the manifest lists the beats in the narration's order
    spec = json.loads(Path(pend["spec"]).read_text(encoding="utf-8")) if Path(pend["spec"]).exists() else []
    order = [b["key"] for b in spec if b["key"] in manifest["beats"]] or list(manifest["beats"])
    manifest["beats"] = {k: manifest["beats"][k] for k in order}
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    missing = sorted(set(pend["beats"]) - got)
    log.info("batch: %d clips written, ~$%.4f at batch prices; manifest %s", len(got), total_usd, man_path)
    if failed or missing:
        for k, e in failed:
            log.error("beat %s failed: %s", k, e)
        log.error("beats without a clip: %s (batch.json kept; submit them again with batch-submit after removing it)",
                  missing)
        raise SystemExit(1)
    pend_path.rename(out_dir / f"batch_done_{datetime.now():%Y%m%d-%H%M%S}.json")


def voices(args):
    key = api_key(args.key_name)
    q = {"page_size": 1000}
    if args.lang:
        q["language_code"] = args.lang
    resp = request("GET", f"{API}/voices?{urllib.parse.urlencode(q)}", key)
    vs = resp.get("voices", [])
    for v in vs:
        log.info("%s | %s | %s | %s | %s | %s", v.get("id"), v.get("displayName") or v.get("display_name"),
                 v.get("languageCode") or v.get("language_code"), v.get("gender"), v.get("pitch"),
                 (v.get("description") or "")[:90])
    log.info("%d voices%s", len(vs), f" for {args.lang}" if args.lang else "")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--key-name", default="GEMINI_API_KEY_VOICE")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("say", "beats", "batch-submit"):
        p = sub.add_parser(name)
        if name == "say":
            p.add_argument("text_file")
            p.add_argument("out")
        else:
            p.add_argument("beats_file")
            p.add_argument("out_dir")
        p.add_argument("--voice", default=DEFAULT_VOICE)
        p.add_argument("--model", default=DEFAULT_MODEL)
        p.add_argument("--style", default=DEFAULT_STYLE)
        if name == "batch-submit":
            p.add_argument("--force", nargs="*", default=[],
                           help="beats to voice again even if their text is unchanged (a glitch in the old take)")
    f = sub.add_parser("batch-fetch")
    f.add_argument("out_dir")
    f.add_argument("--wait", action="store_true", help="poll every 30 s until the batch ends (run in the background)")
    v = sub.add_parser("voices")
    v.add_argument("--lang", default="")
    args = ap.parse_args()
    t0 = time.time()
    {"say": say, "beats": beats, "voices": voices, "batch-submit": batch_submit,
     "batch-fetch": batch_fetch}[args.cmd](args)
    log.info("done in %.1f s", time.time() - t0)


if __name__ == "__main__":
    main()
