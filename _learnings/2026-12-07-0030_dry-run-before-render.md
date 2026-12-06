# Import test and `manim --dry_run` before a full render of a new long scene

**Symptom:** the first silent-draft render of `LatticePathsNarrated` (2026-12-06) failed twice: after 4 s with
`ImportError: cannot import name 'title' from '_discrete'`, then after 73 s with `TypeError: 'VMobject' object is not
callable`. `py_compile` and `check_anchors.py` had both passed.

**Cause:** `py_compile` checks syntax only. The second error was a name clash: `self.leg1` was both a method and the
path drawn in an earlier beat (`self.leg1 = path_mob(...)`), so calling `self.leg1()` later called the mobject. The same
scene also overwrote the base class's `self.ring()` with a circle in `hook()`, which would have failed even later.

**What works (measured):**
- `uv run python -c "import sys; sys.path.insert(0, 'scenes'); import <module>"` catches import errors in about 2 s.
- `NARRATION_DRAFT=1 uv run manim --dry_run -ql --disable_caching scenes/<scene>.py <Class>` runs the whole scene
  without writing video: a 10-minute scene took about 1.5 min and stopped on a wrong anchor phrase and an off-frame
  label that a full render would only have shown after minutes.
- A quick search for clashes: collect `self.<name> =` assignments and `def <name>(self` methods and intersect them.
- A full `-ql` render of these 9-11 min scenes then took 2.5-4.5 min on this laptop.

**Consequences:** for a new long scene, run the import test and a dry run first; render only after both pass.
