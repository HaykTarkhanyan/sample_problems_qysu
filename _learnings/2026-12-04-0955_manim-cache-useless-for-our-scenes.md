# manim's cache does not help these scenes: slower when cold, and it misses on an unchanged re-render

**Question (owner, 2026-12-04).** After a small edit, can the unchanged animations be reused instead of drawn again?
manim's cache does exactly that in principle: it fingerprints each play (scene objects, animation, camera, encoder
settings; not the time in the video) and reuses the matching partial movie file.

**Measured** (FunctionLimitNarrated, 4:43, 1080p30, laptop, one process at a time, `max_files_cached` raised to 5000
in a config file because the default 100 is less than the ~300 animations of the sequence video):

| run | time | reused |
|---|---|---|
| plain render (`--disable_caching`, as render_check.py does) | 589 s | - |
| A1: cache on, cold | 917 s | 0 |
| A2: cache on, same code, run straight after A1 | stopped at animation 14 by a session restart | animations 0-3 only; 5-14 were drawn again |

So hashing every play costs about 55% on a cold render, and the fingerprints are not stable between two runs of the
same code from the first beat with `always_redraw` objects on, so a warm run gains next to nothing. Likely reason, not
checked: the redrawn objects or their updater closures differ between runs in what manim serialises.

**Also found while preparing it.** With caching on, manim drops a sound added right after a cached animation:
`Manager.add_sound` returns while `renderer.skip_animations` is True, and a cached play leaves that flag True until
the next play starts. A narration beat starting after a cached animation would lose its voice. Not fixed, since the
cache is not used.

**Consequence.** Keep `--disable_caching` (render_check.py). Reusing unchanged parts would need our own stable key
per animation, which is not worth building while plain renders take 10-30 min (DECISIONS #35).
