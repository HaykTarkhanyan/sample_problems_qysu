"""Run one heavy command at a time on this PC, also across git worktrees and Claude agents.

The laptop has 16 GB of RAM and two manim or LaTeX runs at once slow each other down (or freeze it). Every local render,
layout check or dry run of an agent goes through this wrapper: it waits for its turn on a lock file in the user's temp
folder, runs the command and returns its exit code. The lock is an OS file lock, so it is freed even if the process is
killed.

Usage (from animations/):
    python tools/non_essential/with_lock.py <command> [args ...]
Prints how long it waited; gives up with exit code 75 after --max-wait minutes (default 40), without running anything.
"""
import argparse
import msvcrt
import subprocess
import sys
import tempfile
import time
from pathlib import Path

LOCK = Path(tempfile.gettempdir()) / "qysu_manim.lock"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--max-wait", type=float, default=40, help="minutes")
    ap.add_argument("command", nargs=argparse.REMAINDER)
    args = ap.parse_args()
    if not args.command:
        ap.error("no command given")
    t0 = time.time()
    with open(LOCK, "a+") as fh:
        said = False
        while True:
            try:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError:
                if not said:
                    print("with_lock: another render is running, waiting for it", flush=True)
                    said = True
                if time.time() - t0 > args.max_wait * 60:
                    print(f"with_lock: gave up after {args.max_wait:g} min; the command did not run", flush=True)
                    return 75
                time.sleep(2)
        print(f"with_lock: waited {time.time() - t0:.0f} s", flush=True)
        try:
            return subprocess.run(args.command).returncode
        finally:
            fh.seek(0)
            msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)


if __name__ == "__main__":
    sys.exit(main())
