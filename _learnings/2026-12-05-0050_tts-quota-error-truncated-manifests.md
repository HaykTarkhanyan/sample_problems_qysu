# A voice run that hits the quota used to truncate the manifest, so the next run re-voiced unchanged beats

**Symptom (2026-12-05, 00:20).** `tts_gemini.py beats` on the three optimization narrations stopped with HTTP 429
(quota, 31146 s retry delay) after 6 new clips. Afterwards `media/narration/optim_gradient/manifest.json` held 4 of 16
beats, `optim_golden_brent` 1 of 22, `optim_coordinate` 7 of 13, although every unchanged clip was still on disk. A
draft built from those manifests marked 40 beats as missing.

**Cause.** `beats()` built a fresh manifest dict and saved it after every synthesized beat. Beats after the failure
were never added, so the saved file lost them. The next run would have treated each as new and paid for it again,
replacing clips the owner may already have approved.

**Repair (one-off).** For every missing beat: the `<key>.txt` written just before synthesis equals the current text,
and the `.wav` is newer than the `.txt` (for the beat that failed, the new `.txt` came after the old `.wav`). That
re-added 25 entries and left exactly the 14 changed, unvoiced beats missing.

**Fix.** `beats()` now starts from the old entries of every beat in the narration (same voice, model and style) and
overwrites each as it is reused or synthesized. A run that stops early keeps the beats it has not reached: unchanged
ones are reused next time, changed ones still differ in text and get synthesized.

**Also.** While the keys are exhausted, `tools/non_essential/draft_narration.py` builds `media/narration_draft/<key>/`
(real clips for unchanged beats, silent clips of estimated length for the rest) and `NARRATION_DRAFT=1` renders a scene
from it, so layout work does not wait for the quota.
