# animations/cloud/bench/: one render machine for many videos

Use this instead of `../gce_render.sh` when several videos are built at the same time (24 Dec 2026: 16 videos, one agent each).
`gce_render.sh` starts a machine per render, about 2 minutes of setup each time, and a layout check of 100 seconds is not worth that.
The bench is one `c2d-highcpu-8` that stays on; agents push their code and run checks, parts and full drafts there over ssh. The
laptop only edits, runs the light checks and shows pictures. Why: DECISIONS #53.

| file | runs on | what it does |
|------|---------|--------------|
| `bench.py` | laptop | the client: `push`, `run`, `wait`, `get`, `load` (usage in its docstring) |
| `bench_job.sh` | bench, `/work/bin/` | one job: waits for free core slots, works in its own copy of the code, writes log and exit code |
| `review_copy.sh` | bench, `/work/bin/` | light 720p30 copy of a finished draft with the narration as captions, for watching without sound |
| `bench_status.sh` | bench, piped over ssh | who runs, who waits and for how long, RAM, disk |
| `bench_setup.sh` | bench, at boot | installs everything; done when `/opt/bench_ready` exists |

## Start one

Check the shared quota first (`../README.md`: 16 vCPUs for all sessions). Everything private stays in `BENCH_HOME`, a folder outside
the repo.

```bash
G="/c/Users/hayk_/AppData/Local/Google/Cloud SDK/google-cloud-sdk/bin/gcloud.cmd"
B=qysu-manim-313180; OUT=bench_2026-12-24; export BENCH_HOME=<scratchpad>/bench; mkdir -p "$BENCH_HOME"
"$G" compute instances list
ssh-keygen -q -t ed25519 -N "" -C bench -f "$BENCH_HOME/bench_key"
echo "bench:$(cat "$BENCH_HOME/bench_key.pub")" > "$BENCH_HOME/ssh_keys.txt"
tar --force-local -czf "$BENCH_HOME/env.tar.gz" -C animations pyproject.toml uv.lock
"$G" storage cp "$BENCH_HOME/env.tar.gz" "gs://$B/$OUT/"
"$G" storage cp animations/cloud/bench/*.sh "gs://$B/$OUT/bin/"
"$G" compute instances create qysu-bench-1224 --zone europe-west1-b --machine-type c2d-highcpu-8 \
  --image-family debian-12 --image-project debian-cloud --boot-disk-size 60GB \
  --scopes storage-rw,logging-write --metadata bucket=$B,out=$OUT \
  --metadata-from-file 'startup-script=<Windows path>\animations\cloud\bench\bench_setup.sh,ssh-keys=<Windows path>\ssh_keys.txt' \
  --max-run-duration 9h --instance-termination-action DELETE
"$G" compute instances describe qysu-bench-1224 --zone europe-west1-b --format="value(networkInterfaces[0].accessConfigs[0].natIP)" > "$BENCH_HOME/ip.txt"
```

**A second machine** (when the other 8 vCPUs of the quota are free): the same command with another name; write its address to
`$BENCH_HOME/ip2.txt` only when `/opt/bench_ready` exists there, because from that moment `bench.py` sends jobs to it. `run` takes the machine
with the shorter line, `push` goes to both, and job numbers with ten digits belong to the second one. To take it out of use, delete `ip2.txt`
first and let its jobs end.

Ready after about 2 minutes (measured: 1 min 55 s). It deletes itself after `--max-run-duration`; fetch the results before that, and
delete it earlier when the work is done.

## Rules for whoever uses it

- `push` after every change (2 s). A job copies the code when it is started, so several jobs of one video can run side by side.
- `--cores` honestly: 1 for `layout_check` or one part, 4 for `split_render --jobs 4`. A job gets 4 at most; two such jobs side by side
  finish sooner than one with 8 that blocks the line.
- Two lanes: 8 slots for jobs with 3 or more cores, 4 slots for small ones. With one line for all, a check of 100 s waited 10 minutes
  behind full renders. 12 slots on 8 cores: a manim process also waits for LaTeX and ffmpeg.
- `bench.py wait` keeps one connection open until the job's state changes. The first version asked every 6 s with a new `ssh.exe`; with 20
  waiting clients that was about 70 of the 234 new processes in 20 s that Windows Defender had to scan on the laptop.
- A big job that has waited 4 minutes keeps the slots it finds until it has enough. Without that, small jobs passed one big job for 26 minutes.
- In Git Bash write `bash /work/...`: an argument that starts with a slash is turned into a Windows path.
- Analysis of finished videos (jumps, contact sheets) runs here too, frame by frame, never a whole video in RAM
  (`_learnings/2026-12-24-0310_*`).
