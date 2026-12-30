#!/bin/bash
# GCE startup script: render Manim scenes in parallel at 1080p30 and upload videos plus render_check sheets.
# Built from the gcp-compute skill's template (log everything, upload after every scene, power off on any exit,
# skip scenes already in the bucket so a replacement VM resumes). Runs as root at boot. Keep this file LF-only.
#
# Metadata set by the launcher (see animations/cloud/README.md):
#   bucket  bucket name without gs://          out    folder in the bucket, e.g. render_2026-11-27a
#   scenes  "file.py:Class,file.py:Class,..."  jobs   renders at the same time (one core each)
#   split   optional: chunks per scene for tools/split_render.py (keep jobs x split <= vCPUs); 0 or unset = one
#           render_check process per scene, as before
#   quality optional: f = 1080p30 (default), h = 1080p60 (linear algebra videos), v = 1080x1920 at 60 fps (shorts), l / m / d for quick tests
# Fonts: gs://$B/fonts/*.ttf (Arial from Windows; Armenian captions use font="Arial", Pango silently substitutes
# another font if it is missing, so the script stops if fontconfig does not list Arial).

exec > >(tee -a /var/log/job.log) 2>&1
export HOME=/root
META=http://metadata.google.internal/computeMetadata/v1/instance/attributes
meta() { curl -s -H "Metadata-Flavor: Google" $META/$1; }
B=$(meta bucket); OUT=$(meta out); SCENES=$(meta scenes); JOBS=$(meta jobs)
SPLIT=$(curl -sf -H "Metadata-Flavor: Google" $META/split || echo 0)   # -f: a missing key is a 404, not its HTML
QUALITY=$(curl -sf -H "Metadata-Flavor: Google" $META/quality || echo f)
case $QUALITY in l) QDIR=480p15;; m) QDIR=720p30;; h) QDIR=1080p60;; f) QDIR=1080p30;; v) QDIR=1920p60;; d) QDIR=960p30;; *) echo "bad quality $QUALITY"; shutdown -h now; exit 1;; esac
W=/root/w/animations

upload() {
  gcloud storage cp /var/log/job.log gs://$B/$OUT/job.log
}
finish() {
  status=$?
  echo "==== exit status $status at $(date -u +%H:%M:%S) UTC ===="
  upload
  shutdown -h now
}
trap finish EXIT
set -e

echo "==== start $(date -u +%H:%M:%S) UTC, bucket $B, out $OUT, jobs $JOBS, quality $QUALITY ===="
nproc; free -g | head -2
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq curl git build-essential pkg-config fontconfig \
  libcairo2-dev libpango1.0-dev texlive-latex-base texlive-latex-extra texlive-fonts-recommended \
  texlive-lang-english dvisvgm ffmpeg > /dev/null
echo "==== apt done $(date -u +%H:%M:%S) UTC ===="

mkdir -p /usr/share/fonts/truetype/arial
gcloud storage cp "gs://$B/fonts/*.ttf" /usr/share/fonts/truetype/arial/
fc-cache -f > /dev/null
fc-list | grep -i "arial" || { echo "==== Arial missing from fontconfig ===="; exit 1; }

curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH=/root/.local/bin:$PATH
mkdir -p /root/w && cd /root/w
# the run's own code archive (gs://$B/$OUT/code.tar.gz) wins over the shared one at the bucket root: several sessions
# use this bucket, and one overwriting the root archive while another VM boots would render the wrong code
if gcloud storage ls "gs://$B/$OUT/code.tar.gz" > /dev/null 2>&1; then
  gcloud storage cp "gs://$B/$OUT/code.tar.gz" .
else
  gcloud storage cp gs://$B/code.tar.gz .
fi
tar xzf code.tar.gz
# narrated scenes need their voice clips, which live in the gitignored media/: gs://$B/$OUT/narration.tar.gz holds
# media/narration/<scene>/ (WAVs + manifest.json) relative to animations/
if gcloud storage ls "gs://$B/$OUT/narration.tar.gz" > /dev/null 2>&1; then
  gcloud storage cp "gs://$B/$OUT/narration.tar.gz" .
  tar xzf narration.tar.gz -C animations
  echo "==== narration clips: $(ls animations/media/narration/*/*.wav | wc -l) ===="
fi
cd $W
export UV_PROJECT_ENVIRONMENT=/opt/venv       # one shared venv; every scene runs in its own copy of animations/
uv sync --frozen --python 3.12
PY=/opt/venv/bin/python
$PY -c "import manim; print('manim', manim.__version__)"
latex --version | head -1
dvisvgm --version | head -1
echo "==== setup done $(date -u +%H:%M:%S) UTC ===="

set +e
mkdir -p /root/results
render_one() {                                # $1 = file.py:Class
  local f=${1%%:*} c=${1##*:}
  if gcloud storage ls "gs://$B/$OUT/results/$c/$c.mp4" > /dev/null 2>&1; then
    echo "==== $c: already in the bucket, skipped ===="; return 0
  fi
  local d=/root/r/$c                          # own media/, TeX cache and logs/ per scene (render_check writes
  rm -rf $d; mkdir -p $d; cp -r $W $d/        # media/ next to the scene file and logs/ in the parent folder)
  cd $d/animations
  local t0=$(date +%s)
  if [ "${SPLIT:-0}" -gt 1 ]; then            # one scene in SPLIT parallel chunks, then the usual checks
    $PY tools/split_render.py scenes/$f $c --jobs $SPLIT --quality $QUALITY > /root/results/$c.render.txt 2>&1 \
      && $PY tools/render_check.py scenes/$f $c --quality $QUALITY --holds --skip-render >> /root/results/$c.render.txt 2>&1
  else
    $PY tools/render_check.py scenes/$f $c --quality $QUALITY --holds > /root/results/$c.render.txt 2>&1
  fi
  local st=$?
  mkdir -p /root/results/$c
  cp media/videos/${f%.py}/$QDIR/$c.mp4 media/videos/${f%.py}/$QDIR/$c.srt /root/results/$c/ 2>/dev/null
  cp media/checks/$c/* /root/results/$c/ 2>/dev/null
  cp /root/results/$c.render.txt /root/results/$c/render.txt
  echo "==== $c: exit $st in $(( $(date +%s) - t0 )) s ===="
  gcloud storage rsync -r /root/results/$c "gs://$B/$OUT/results/$c"
  gcloud storage cp /var/log/job.log "gs://$B/$OUT/job.log"
}
export -f render_one
export B OUT PY W SPLIT QUALITY QDIR
( while sleep 120; do echo "progress: $(ls /root/results/*.render.txt 2>/dev/null | wc -l) started, $(grep -l 'OK  total\|FAIL' /root/results/*.render.txt 2>/dev/null | wc -l) finished, $(date -u +%H:%M:%S) UTC"; done ) &
PROGRESS=$!
echo "$SCENES" | tr ',' '\n' | xargs -P "$JOBS" -I{} bash -c 'render_one {}'
kill $PROGRESS 2>/dev/null
echo "==== job done $(date -u +%H:%M:%S) UTC ===="
