"""Check a narrated scene against its narration file before any voice or render is spent on it.

Every self.beat("key") must exist in the narration, every beat in the narration must be played, and every
self.until_phrase("...") phrase must occur verbatim in the text of the beat it sits in (a missing phrase would
raise in the middle of a render). Logs each anchor with its position (share of the beat text) and exits 1 on any
problem. Only string literals passed straight to until_phrase(...) are seen, so keep anchors literal.

Usage (from animations/):
    uv run python tools/non_essential/check_anchors.py scenes/<key>_narrated.py narration/<key>.hy.json
Runtime: well under a second.
"""
import json
import logging
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
(ROOT / "logs").mkdir(exist_ok=True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    handlers=[logging.StreamHandler(sys.stdout),
                              logging.FileHandler(ROOT / "logs" / "check_anchors.log", encoding="utf-8")])
log = logging.getLogger("check_anchors")


def check(scene: Path, narration: Path) -> int:
    """Return the number of problems found."""
    beats = {b["key"]: b["text"] for b in json.loads(narration.read_text(encoding="utf-8"))}
    cur, bad, n, used = None, 0, 0, []
    for line in scene.read_text(encoding="utf-8").splitlines():
        m = re.search(r'self\.beat\("(\w+)"\)', line)
        if m:
            cur = m.group(1)
            used.append(cur)
            if cur not in beats:
                log.error(f"beat missing in the narration: {cur}")
                bad += 1
        for phrase in re.findall(r'until_phrase\("([^"]+)"\)', line):
            n += 1
            text = beats.get(cur, "")
            if phrase in text:
                log.info(f"ok   {cur:16s} {text.find(phrase) / len(text):.2f}  {phrase}")
            else:
                log.error(f"MISS {cur:16s}       {phrase}")
                bad += 1
    unused = [k for k in beats if k not in used]
    if unused:
        log.error(f"beats never played in the scene: {unused}")
        bad += 1
    log.info(f"{n} anchors, {bad} problem(s)")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    t0 = time.time()
    problems = check(Path(sys.argv[1]), Path(sys.argv[2]))
    log.info(f"done in {time.time() - t0:.2f} s")
    sys.exit(1 if problems else 0)
