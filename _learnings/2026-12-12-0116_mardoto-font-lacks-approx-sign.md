# The Mardoto font has no "≈": check glyphs before putting symbols on a thumbnail

**Symptom.** The first V1 thumbnail said «Պատահական՝ ≈0%»; Pillow drew a box with "NOT DEF" in it where the "≈"
should be. Nothing warned: Pillow renders a missing glyph as the font's .notdef box without an error.

**Cause.** Mardoto (umath's font, `timestamp_generation_agentic/fonts/mardoto/`) covers Armenian and ASCII but not
the math block. Checked with fontTools on Mardoto-Bold.ttf:

```
'≈' 0x2248 False      '~' 0x7e True       '∼' 0x223c False
'՞' 0x55e True        '՝' 0x55d True      '%' 0x25 True
```

**Fix.** «~0%» on the thumbnail. Before any symbol beyond ASCII and Armenian (≈, ≤, →, −, ×, superscripts) goes into
a Mardoto text, check it:

```python
from fontTools.ttLib import TTFont
cmap = TTFont("Mardoto-Bold.ttf").getBestCmap()
print({ch: ord(ch) in cmap for ch in "≈≤→−×²"})
```

and look at the rendered image, not only the log line. Math inside the videos is MathTex, which has every symbol;
only thumbnails and other Pillow text use Mardoto.
