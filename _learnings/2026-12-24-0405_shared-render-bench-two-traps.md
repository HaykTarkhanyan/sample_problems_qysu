# A shared render machine: three traps, in media/, in the queue and in the job numbers

Both met in the first half hour of the render bench (`animations/cloud/bench/`, DECISIONS #53).

## Two manim processes in one media/ break each other's LaTeX

**Symptom** A layout check and a part of the same video ran side by side; one of them stopped with `ValueError: Your installation does
not support converting .dvi files to SVG`. The installation was fine: the same formulas compiled a minute later.

**Cause** Both worked in the same `media/Tex`, so one did not find the files of the other finished (manim reports every missing SVG with
that sentence). Same family as `2026-11-28-1016_no-latex-next-to-a-render.md`.

**Fix** Every job gets its own copy of `animations/`, made when the job is started (so it also renders the code as it was then). Finished
formula SVGs are copied to a cache per video and into the next job, so nothing is compiled twice.

## Small jobs starve a big one

**Symptom** A full draft that needed 4 or more cores waited 26 minutes while one-core jobs that came later kept passing it.

**Cause** A job took its slots only when all of them were free at the same moment. With a steady stream of small jobs that moment never
comes.

**Fix** After 4 minutes of waiting a job keeps the gate and every slot it finds until it has enough; nobody passes it any more. Big jobs
are capped at 4 cores, so two of them run side by side.

**Trap while repairing it** To restart the waiting job under the new rule its command was read from `/proc/<pid>/cmdline`, and the first
try restarted it with an empty command. The real one still stood in the command line of the waiting client on the laptop. Print and
check a command before the old process is stopped, not after.

## Two jobs with one number

**Symptom** An agent started several parts at once; two of them had the same number, wrote into one folder and one log, and both waiting
clients got the first one's result. It came back after the numbers had been made finer, from seconds to milliseconds.

**Cause** A clock does not give unique numbers when several processes start together, however fine it is.

**Fix** The machine gives out every number: `mkdir /work/jobs/<number>.taken` succeeds only once, and the client takes a new number when it fails.
