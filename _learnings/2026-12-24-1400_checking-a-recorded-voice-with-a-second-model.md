# Checking a recorded Armenian voice with a second model: what it finds, what it refuses, what it makes up

Measured on the 45 clips of the two information theory videos (voice Sadaltager, `gemini-3.8-flash-tts`, listening check
`animations/tools/non_essential/transcribe_check.py --batch`).

**Symptom 1: the voice stumbles over the same words again and again.** All results are what the second model heard, nobody has compared
them by ear yet.

| Script | Heard | How often |
|--------|-------|-----------|
| «Մեկ տասներորդի շուրջ» | «Մեկ տասնորդի շուրջ» | 3 of 5 takes |
| «նորից հին կետի տակ է» | «նորից հինգ կետի տակ է» | 5 of 5 takes |

**What worked:** three takes plus one version with changed words in ONE batch job, then the doubtful sentence of each take heard twice in a
second batch job (8 takes, 16 hearings, about $0.03, 5 minutes). «տասներորդի» was right in two of the new takes. «հին կետի» never was, so
the sentence now says «սկզբնական կետի». A word that fails twice should get another word. «հին» before a word that starts with «կ» is a risk,
because the two sounds together are close to «հինգ»; it is not always wrong: the same «հին կետի» in the beat `falls` was heard right the
second time and stayed.

**Symptom 2: the check refuses clips.** 4 of 45 clips came back empty with finishReason `SAFETY`, also with `safetySettings` BLOCK_NONE.
The text is harmless (patients, reports, bits). Cut into sentences, and the refused sentences into halves at the pauses
(`voice_cues.Voice.at`), nearly everything passes. Two stretches of 1 to 3 s in the lecture never did; they are named in the session log so
that a person listens to them.

**Symptom 3: the check makes words up.** For «բիթերն էնտրոպիայից քիչ են» it once wrote «բուժքույրերը չորսից քիչ են» ("the nurses are fewer
than four"); two hearings of a shorter cut were right. One bad hearing is no reason to record again: hear the place twice more, in another cut.

**Consequence:** order takes by the handful and compare, instead of one new take after another. Look at the script for pairs like «հին կ…»
before the first recording.
