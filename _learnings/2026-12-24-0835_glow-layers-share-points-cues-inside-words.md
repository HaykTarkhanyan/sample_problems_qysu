# Two faults no check saw: a glow that falls apart when it is scaled, a cue that matches inside another word

Both found on 24 Dec while 21 analysis videos were built; both give a wrong picture without any error message.

## A glow that is moved or scaled as a group falls apart

**Symptom** In the last frame of the polar video the small lemniscate on the takeaway card had come apart. `layout_check.py` had 0 findings.

**Cause** `Glow.put` (in `ma_darboux_stage.py` and its copies in most `ma_*_stage.py`) hands the same point array to all ten layers. `.scale()` or
`.shift()` on the group then changes that one array once per layer, so the glow moves ten times.

**Fix** Draw a glow again with `put` at its new place or size, never move the group; or give each layer a copy, `np.array(points, copy=True)`. The other finished
videos draw it with `put`, and their contact sheets show no broken glow.

## A cue that matches inside another word

**Symptom** Found by the Codex review of the Euler script: the picture for the sine series would have come with the words for the cosine series.

**Cause** `until_phrase("սինուսի շարքն է")` takes the first place in the text, and that lies inside «կոսինուսի շարքն է».

**Fix** A longer phrase («Դա սինուսի շարքն է»). `check_anchors.py` now reports a cue whose first place is inside another word, and warns when it lies before the cue above
it (harmless in a loop or branch) or stands twice. A check of all 21 finished videos (about 2 800 cues) found eight phrases that stand twice, each time with
the first place meant, and no wrong one.
