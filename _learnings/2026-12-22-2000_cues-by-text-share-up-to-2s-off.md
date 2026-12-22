# Cue times by share of the text are up to 2 s off; time them from the pauses in the recording

**Symptom** With the real voice, many pictures came before or after their words, although every anchor phrase was in place.
Measured on 2026-12-22 against the pauses in the clips:

| video | pictures checked | more than 0.4 s off | worst |
|-------|------------------|---------------------|-------|
| elimination | 154 | 72 | 2.0 s early |
| skew lines | 148 | 52 | 1.5 s |

**Cause** `NarratedScene.until_phrase` places a phrase at its share of the characters of the beat. The voice does not speak
evenly: it pauses at full stops, slows down on numbers and formulas, and runs through short sentences.

**Fix** `scenes/elimination_cues.py` and `scenes/skew_lines_voice.py` find the silences in each WAV, match them to the
punctuation of the text and use the character share only inside a sentence. After that 0 of 161 and 0 of 157 pictures are
more than 0.4 s off. A re-recorded clip is timed again by itself. `linear_algebra/<video>/cue_check.py` prints the table.

**Limits** Word times inside a sentence are still estimates. The check sees the first picture after an anchor, not later steps
that have no anchor of their own.

**Also** Transcribe every clip before rendering: one take said "three, two and a half" for the point (3, 2, 5). Three
transcriptions agreed, and a new take of the same text was right (`tools/non_essential/transcribe_check.py`). Most other
"lost" words were only the transcriber writing «ցե» as "c".
