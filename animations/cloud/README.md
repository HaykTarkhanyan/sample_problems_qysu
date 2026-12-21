# animations/cloud/

`gce_render.sh` is the startup script of a Compute Engine VM that renders Manim scenes at 1080p30, uploads each
video with its subtitles and `render_check` sheets to the bucket, and powers off. The launch follows the gcp-compute
skill; this file has the commands for this repo. History and timings: DECISIONS #31, #35 and
`_learnings/2026-11-28-1017_gcp-render-recipe.md`.

## Facts to check first

- gcloud is not on PATH: `G="/c/Users/hayk_/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"`.
  `"$G" config list` must show the trial project `project-313180ba-2c4a-4140-982`, zone `europe-west1-b`.
- **The quota is 16 vCPUs for the whole project, shared with every other session** (gcp-compute skill, 4 Dec 2026).
  `"$G" compute instances list` first: a VM of another session (e.g. `bcfinal-1212`, a c2d-highcpu-16, on 12 Dec)
  leaves nothing; wait for it, never stop or delete it.
- Bucket `gs://qysu-manim-313180`; Arial is already in `gs://qysu-manim-313180/fonts/` (Debian has none, and Pango
  would silently replace the Armenian font).

## Launch one narrated video (Git Bash, from the repo root)

Example: the 100 prisoners video (16:41, about 30,000 frames at 1080p30). `OUT` names the run; use a new one each
time (the script skips scenes whose MP4 is already in `gs://$B/$OUT/results/`).

```bash
G="/c/Users/hayk_/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
B=qysu-manim-313180; OUT=render_2026-12-12a; S=<scratchpad>
git status --short animations          # commit first: the VM gets `git archive HEAD`, not the working tree
git archive HEAD animations -o "$S/code.tar.gz"
tar --force-local -czf "$S/narration.tar.gz" -C animations media/narration/prisoners
printf 'prisoners_narrated.py:PrisonersNarrated' > "$S/scenes.txt"
"$G" storage cp "$S/code.tar.gz" "$S/narration.tar.gz" "gs://$B/$OUT/"      # the run's own code, never the root
"$G" storage ls -L "gs://$B/$OUT/code.tar.gz" | grep -i md5                  # compare with: md5sum (base64)
"$G" compute instances create render-1212a --zone europe-west1-b --machine-type c2d-highcpu-16 \
  --image-family debian-12 --image-project debian-cloud --boot-disk-size 30GB \
  --scopes storage-rw,logging-write --metadata bucket=$B,out=$OUT,jobs=1,split=12 \
  --metadata-from-file 'scenes=C:\...\scratchpad\scenes.txt,startup-script=C:\Users\hayk_\OneDrive\Desktop\misc\sample_problems_qysu\animations\cloud\gce_render.sh' \
  --max-run-duration 2h --instance-termination-action DELETE
```

- `split=12` on 16 vCPUs: twelve chunk renders at once (each uses 1-1.5 cores, x264 encodes in its own thread).
  `jobs` x `split` must stay at or below the vCPUs.
- Windows paths in `--metadata-from-file`, in single quotes; `scenes` comes from a file because gcloud splits
  `--metadata` values on commas.

When another session's VM holds 8 of the 16 vCPUs, use `c2d-highcpu-8` with `split=6` instead of waiting: the Penney
video (18:52, 40 beats) took 485 s to render there against 371 s on `c2d-highcpu-16` with `split=12` (18:57, silent),
both plus about 2 min 10 s of setup (2026-12-22).

## Watch, fetch, clean up

```bash
"$G" compute instances get-serial-port-output render-1212a --zone europe-west1-b | grep '===='   # milestones
"$G" storage cat "gs://$B/$OUT/job.log" | tail -20                                             # survives the VM
"$G" storage cp -r "gs://$B/$OUT/results/PrisonersNarrated" "<local folder>"
ffprobe -v error -show_entries format=duration -of csv=p=0 "<local folder>/PrisonersNarrated.mp4"
"$G" compute instances list            # TERMINATED or gone; delete it if it is still listed after the run
```

Measured on 2026-12-12 (the 100 prisoners video, 16:41, 30,025 frames at 1080p30, c2d-highcpu-16 with split=12,
36 chunks): setup 2 min 14 s (apt 1:52), render job 589 s (plan pass, 36 chunks in 369 s, join), whole VM about
12.5 minutes from create to power-off; about $0.15 of the trial credit (VM-minutes times the list price, not checked
live). The same video takes about 6 minutes at 480p15 on the laptop, and at 1080p30 an estimated hour (not measured).
