"""Client of the shared render bench (one or two cloud machines that stay on for some hours). Heavy work runs there, not on the laptop.
How to start such a machine: README.md next to this file.

    export BENCH_HOME=<folder outside the repo with bench_key, ip.txt, known_hosts and, for a second machine, ip2.txt>
    B="python <repo>/animations/cloud/bench/bench.py"
    $B push <key> <worktree>                     copy the worktree's animations/ (code, narration JSON, draft clips of <key>)
    $B run  <key> [--cores N] "<command>"        run it in animations/ there, wait, print the end of its log (default 1 core)
    $B wait <job id>                             go on waiting after a lost connection; the job itself keeps running
    $B get  <job id> <path under animations/> <local folder>    what that job made, e.g. media/checks/<Scene>
    $B load                                      who runs, who waits

`python` in a command is the manim environment. --cores is what the job really uses: layout_check or one part 1, split_render --jobs 4 needs 4 (the most a job gets).
A machine has 8 cores for everybody; a job waits in line until its cores are free. Every job works in its own copy of the code as pushed at its
start, so several jobs of one video may run at once. NARRATION_DRAFT=1 is set (silent clips); for a voiced run start the command with NARRATION_DRAFT=.
With two machines `run` takes the one with the shorter line, but a command that names a file of an earlier job (/work/runs/<job id>/...) goes to
that job's machine. Job numbers of the second machine have ten digits, so wait and get find it by themselves.
"""
import argparse
import io
import os
import re
import subprocess
import sys
import tarfile
import time
from pathlib import Path

if not os.environ.get("BENCH_HOME"):
    raise SystemExit("set BENCH_HOME to the folder with bench_key and ip.txt (outside the repo)")
HOME = Path(os.environ["BENCH_HOME"])                  # the private key never lies in the repo
SSH_DIR = Path("C:/Program Files/Git/usr/bin")
KEY = HOME / "bench_key"
IPS = {1: HOME / "ip.txt", 2: HOME / "ip2.txt"}
OPTS = ["-i", KEY.as_posix(), "-o", "StrictHostKeyChecking=accept-new", "-o", f"UserKnownHostsFile={(HOME / 'known_hosts').as_posix()}",
        "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15", "-o", "ServerAliveCountMax=4", "-o", "BatchMode=yes", "-o", "LogLevel=ERROR"]
JOB = r"[a-z0-9_]+-[0-9]+"


def machines():
    return [m for m, f in IPS.items() if f.exists()]


def host(machine):
    return "bench@" + IPS[machine].read_text(encoding="utf-8").strip()


def machine_of(job):
    return 2 if re.fullmatch(r"[a-z0-9_]+-[0-9]{10}", job) else 1


def ssh(command, machine, data=None, tries=4, timeout=600):
    """Run a command there; a lost connection (exit 255) is tried again."""
    for i in range(tries):
        r = subprocess.run([str(SSH_DIR / "ssh.exe"), *OPTS, host(machine), command], input=data, capture_output=True, timeout=timeout)
        if r.returncode != 255:
            return r.returncode, r.stdout.decode("utf-8", "replace"), r.stderr.decode("utf-8", "replace")
        time.sleep(10 * (i + 1))
    raise SystemExit(f"no connection to bench machine {machine}: " + r.stderr.decode("utf-8", "replace")[-300:])


def push(key, tree):
    root = Path(tree) / "animations"
    if not root.is_dir():
        raise SystemExit(f"no animations/ in {tree}")
    buf = io.BytesIO()
    n = 0
    with tarfile.open(fileobj=buf, mode="w:gz", compresslevel=3) as tar:
        for sub in ("scenes", "narration", "tools", "pyproject.toml", "uv.lock"):
            for f in ([root / sub] if (root / sub).is_file() else sorted((root / sub).rglob("*"))):
                if f.is_file() and "__pycache__" not in f.parts:
                    tar.add(f, arcname=f"animations/{f.relative_to(root).as_posix()}")
                    n += 1
        for kind in ("narration_draft", "narration"):
            folder = root / "media" / kind / key
            for f in sorted(folder.glob("*")) if folder.is_dir() else []:
                tar.add(f, arcname=f"animations/media/{kind}/{key}/{f.name}")
                n += 1
    for m in machines():
        code, out, err = ssh(f"mkdir -p /work/{key} && rm -rf /work/{key}/animations && tar xzf - -C /work/{key}", m, data=buf.getvalue())
        if code:
            raise SystemExit(f"push to machine {m} failed: " + err[-400:])
    print(f"pushed {n} files, {buf.tell() / 1e6:.1f} MB to /work/{key} on {len(machines())} machine(s)")


def wait(job, lines=40):
    """One connection that stays open until the job's state changes (at most 9 minutes, then a new one). Asking every few seconds with a
    fresh ssh.exe from 20 clients kept Windows Defender busy with a fifth of the laptop's processor (24 Dec 2026)."""
    t0, known = time.time(), "none"
    if not re.fullmatch(JOB, job):
        raise SystemExit(f"not a job id: {job}")
    m = machine_of(job)
    while True:
        code, out, err = ssh(f"for i in $(seq 270); do s=missing; read -r s _ < /work/jobs/{job}.state; [ \"$s\" != {known} ] && break; sleep 2; done 2>/dev/null; "
                             f"cat /work/jobs/{job}.state 2>/dev/null || echo missing", m, timeout=900)
        state = out.split()
        if not state or state[0] == "missing":
            raise SystemExit(f"job {job} is unknown")
        if state[0] == "exit":
            _, log, _ = ssh(f"tail -n {lines} /work/jobs/{job}.log", m)
            print(log.rstrip())
            print(f"[bench] job {job}: exit {state[1]} after {time.time() - t0:.0f} s; full log /work/jobs/{job}.log")
            return int(state[1])
        print(f"[bench] job {job} {state[0]}, {time.time() - t0:.0f} s", flush=True)
        known = state[0]


def shortest_line(cores):
    """The machine whose lane (small jobs, or jobs with 3 and more cores) has the fewest cores running and waiting."""
    lane = "$4 >= 3" if cores >= 3 else "$4 < 3"
    seen = {}
    for m in machines():                               # args of a job: /bin/bash bench_job.sh <id> <cores> ...
        _, out, _ = ssh("ps -eo args | grep '^/bin/bash /work/bin/[b]ench_job.sh' | awk '" + lane + " {n += $4} END {print n + 0}'", m)
        seen[m] = int(out.split()[0])
    return min(seen, key=lambda m: (seen[m], m))


def run(key, cores, command, on=None):
    if not re.fullmatch(r"[a-z0-9_]+", key) or not 1 <= cores <= 8:
        raise SystemExit("key: letters, digits, _; cores: 1 to 8")
    if cores > 4:                                      # two big jobs side by side finish sooner than one that blocks the line
        command = re.sub(r"--jobs [5-8]\b", "--jobs 4", command)
        cores = 4
        print("[bench] big jobs run with 4 cores and --jobs 4 now, two at a time")
    named = {machine_of(j) for j in re.findall(rf"/work/runs/({JOB})", command)}
    if len(named) > 1:
        raise SystemExit("the command names files of jobs on both machines; fetch one of them with get first")
    m = on or (named.pop() if named else None) or (shortest_line(cores) if len(machines()) > 1 else 1)
    quoted = "'" + command.replace("'", "'\\''") + "'"
    for _ in range(20):                                # mkdir gives every number once, also to two starts in the same millisecond
        stamp = f"{time.strftime('%H%M%S')}{time.time_ns() // 1_000_000 % 1000:03d}"
        job = f"{key}-{'2' if m == 2 else ''}{stamp}"
        code, out, err = ssh(f"test -d /work/{key}/animations || exit 9; mkdir /work/jobs/{job}.taken 2>/dev/null || exit 8; "
                             f"setsid nohup /work/bin/bench_job.sh {job} {cores} {key} {quoted} > /dev/null 2>&1 < /dev/null & sleep 0.5", m)
        if code != 8:
            break
        time.sleep(0.05 + os.getpid() % 100 / 100)
    else:
        raise SystemExit("no free job number after 20 tries")
    if code == 9:
        raise SystemExit("push first")
    if code:
        raise SystemExit(f"the job did not start (exit {code}): " + err[-300:])
    print(f"[bench] job {job} started ({cores} core(s), machine {m}); after a lost connection: bench.py wait {job}", flush=True)
    return wait(job)


def get(job, path, dest):
    Path(dest).mkdir(parents=True, exist_ok=True)
    for i in range(4):
        r = subprocess.run([str(SSH_DIR / "scp.exe"), "-r", "-q", *OPTS, f"{host(machine_of(job))}:/work/runs/{job}/animations/{path}", Path(dest).as_posix() + "/"],
                           capture_output=True, timeout=1800)
        if r.returncode == 0:
            print(f"got {path} -> {dest}")
            return 0
        if b"No such file" in r.stderr:
            break
        time.sleep(10 * (i + 1))
    raise SystemExit("get failed: " + r.stderr.decode("utf-8", "replace")[-300:])


def load():
    script = (Path(__file__).resolve().parent / "bench_status.sh").read_bytes().replace(b"\r\n", b"\n")
    for m in machines():
        _, out, _ = ssh("bash -s", m, data=script)
        print(f"== machine {m}\n{out.rstrip()}")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="what", required=True)
    p = sub.add_parser("push"); p.add_argument("key"); p.add_argument("tree")
    p = sub.add_parser("run"); p.add_argument("key"); p.add_argument("--cores", type=int, default=1); p.add_argument("command")
    p.add_argument("--on", type=int, choices=(1, 2), help="this machine, not the one with the shorter line")
    p = sub.add_parser("wait"); p.add_argument("job")
    p = sub.add_parser("get"); p.add_argument("job"); p.add_argument("path"); p.add_argument("dest")
    sub.add_parser("load")
    a = ap.parse_args()
    if a.what == "push":
        return push(a.key, a.tree)
    if a.what == "run":
        return run(a.key, a.cores, a.command, a.on)
    if a.what == "wait":
        return wait(a.job)
    if a.what == "get":
        return get(a.job, a.path, a.dest)
    return load()


if __name__ == "__main__":
    sys.exit(main() or 0)
