# manim's "does not support converting .dvi files to SVG" can be a one-off: rerun before reinstalling anything

**Symptom.** A render check of `OptimGradientNarrated` (2026-12-04, 16:09) died after 105 s, at animation 71, with

    ValueError: Your installation does not support converting .dvi files to SVG. Consider updating dvisvgm ...
    scene line: c_row = tex(r"-\nabla f(1,1)=(-3,\,-2)^{\top}", 38, RED)

**What it was not.** The formula is fine: the same four formulas of that beat compiled in a separate manim process in
the scratchpad within seconds (`ok` for each). No zero-byte file sat in `media/Tex`. dvisvgm had converted about 70
other formulas in the same run.

**Outcome.** The unchanged scene rendered to the end on the next run (165 s, `OK`). The message is manim's generic
text for "the SVG file was not there after dvisvgm ran"; a one-off failure of that step (a file lock, another
process writing at the same moment: the TTS job was running in parallel) produces the same text.

**Consequence.** On this error, first compile the named formula alone (a five-line script calling `MathTex(...)` in
the scratchpad), then rerun the render. Only if it fails again at the same formula look at the LaTeX log or at
dvisvgm itself.
