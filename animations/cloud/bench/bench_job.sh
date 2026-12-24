#!/bin/bash
# bench_job.sh <id> <cores> <key> <command string>: waits for <cores> free core slots, runs the command in its own copy of the
# project (two manim processes in one media/ break each other's LaTeX cache), writes log and exit code. LF only.
id=$1; n=$2; key=$3; cmd=$4
log=/work/jobs/$id.log
run=/work/runs/$id
echo "queued $(date +%s)" > /work/jobs/$id.state
# the code as it was when the job was started, not when its turn came
mkdir -p $run && cp -a /work/$key/animations $run/ || { echo "exit 98 $(date +%s)" > /work/jobs/$id.state; exit 98; }
t0=$(date +%s)
fds=()
collect() {                                      # take free slots until there are $n of them
  for i in 0 1 2 3 4 5 6 7 8 9 10 11; do
    [ ${#fds[@]} -eq $n ] && return
    exec {fd}>/work/slots/$i
    if flock -n $fd; then fds+=($fd); else exec {fd}>&-; fi
  done
}
while :; do
  exec 200>/work/slots/.gate; flock 200          # one job at a time collects slots, so two cannot block each other
  collect
  # a big job that has waited 4 minutes keeps the gate and what it has, until it has enough: small jobs cannot pass it for ever
  while [ ${#fds[@]} -lt $n ] && [ $(( $(date +%s) - t0 )) -gt 240 ]; do sleep 2; collect; done
  if [ ${#fds[@]} -eq $n ]; then flock -u 200; exec 200>&-; break; fi
  for fd in "${fds[@]}"; do exec {fd}>&-; done
  fds=()
  flock -u 200; exec 200>&-
  sleep 3
done
echo "running $(date +%s)" > /work/jobs/$id.state
mkdir -p /work/$key/cache/Tex /work/$key/cache/texts $run/animations/media/Tex $run/animations/media/texts
cp -an /work/$key/cache/Tex/. $run/animations/media/Tex/ 2>/dev/null
cp -an /work/$key/cache/texts/. $run/animations/media/texts/ 2>/dev/null
cd $run/animations
export PATH=/opt/venv/bin:/usr/local/bin:/usr/bin:/bin PYTHONUTF8=1 PYTHONUNBUFFERED=1 LANG=C.UTF-8 NARRATION_DRAFT=${NARRATION_DRAFT-1}
bash -c "$cmd" > $log 2>&1
code=$?
cp -an $run/animations/media/Tex/*.svg /work/$key/cache/Tex/ 2>/dev/null          # finished formulas for the next job
cp -an $run/animations/media/texts/*.svg /work/$key/cache/texts/ 2>/dev/null
rm -rf $run/animations/media/partial_movie_files
echo "exit $code $(date +%s)" > /work/jobs/$id.state
