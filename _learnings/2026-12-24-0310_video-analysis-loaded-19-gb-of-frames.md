# A script that looks for jumps in a finished video reserved 19 GB of RAM

**Symptom** On 24 Dec, about 03:05, the laptop (15.6 GB RAM) had 34.2 of 34.9 GB of committed memory in use. One Python process
(a throwaway script of a video agent, looking for sudden steps in the brightness of a curve) held 19 GB.

**Cause** The frames were already small (480 x 270), but the script read 120 seconds of them in one go and wrote
`np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(float)`. At 30 fps that is 3600 frames:

| what | bytes per value | GB |
|------|------|------|
| raw bytes from ffmpeg | 1 | 1.4 |
| the same as `float` (float64) | 8 | 11.2 |
| red minus blue, one channel | 8 | 3.7 |
| `np.clip` of that, a second copy | 8 | 3.7 |

About 20 GB for one number per frame. The first runs of the same script took 24 and 31 seconds of video and went unnoticed.

**Fix** Only that process was stopped. Such scripts now read one frame at a time from the ffmpeg pipe, keep at most two frames, and
reduce each frame to its number at once. They run on the render bench (`animations/cloud/bench/`), next to the MP4.

**Rule** Before a script reads a video: width x height x 3 x bytes per value x frames held at once, and `.astype(float)` means 8 bytes per
value. Scaling the picture down does not help when the number of frames is not limited.
