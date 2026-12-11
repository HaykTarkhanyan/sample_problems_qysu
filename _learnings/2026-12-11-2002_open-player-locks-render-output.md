# A draft left open in the Windows player makes the next render fail at the very end

**Symptom.** The draft 3 render of `PrisonersNarrated` ran 330 s and then failed:

```
ERROR   PermissionError: [Errno 13] Permission denied
ERROR   raised at: .venv/Lib/site-packages/manim/scene/scene_file_writer.py:851 in combine_files
ERROR       output_container.mux(packet)
```

**Cause.** Draft 2 (`media/videos/prisoners_narrated/480p15/PrisonersNarrated.mp4`) had been opened for the owner with
`Start-Process`, and the Windows media player keeps the file locked. Manim renders every animation first and only
writes the final MP4 at the end, so the whole render is lost at the last step.

**What to do.** Before re-rendering a video that was shown to the owner, either render to a new name
(`uv run manim render -ql --disable_caching -o <Scene>_v3 scenes/<file>.py <Scene>`, then make the contact sheet from
that file) or make sure the player has released the file. Do not close a player window on the owner's PC without
asking. `tools/render_check.py` has no output-name option, so with `-o` the frames come from ffmpeg directly.
