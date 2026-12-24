#!/bin/bash
# Startup script of the shared render bench: a machine that stays on for some hours and runs layout checks, parts and drafts for
# several videos at a time. Same packages as ../gce_render.sh. Runs as root at boot; the end is the file /opt/bench_ready. LF only.
# The first machine (24 Dec 2026) carried an older bench_job inside this file and got the present one by hand; this form, which
# fetches the three scripts from the bucket, has not been booted yet.
exec > >(tee -a /var/log/bench.log) 2>&1
[ -f /opt/bench_ready ] && exit 0
export HOME=/root
META=http://metadata.google.internal/computeMetadata/v1/instance/attributes
B=$(curl -s -H "Metadata-Flavor: Google" $META/bucket)
OUT=$(curl -s -H "Metadata-Flavor: Google" $META/out)
set -e
echo "start $(date -u +%H:%M:%S)"
apt-get update -qq
DEBIAN_FRONTEND=noninteractive apt-get install -y -qq curl git build-essential pkg-config fontconfig \
  libcairo2-dev libpango1.0-dev texlive-latex-base texlive-latex-extra texlive-fonts-recommended \
  texlive-lang-english dvisvgm ffmpeg util-linux > /dev/null
echo "apt done $(date -u +%H:%M:%S)"
mkdir -p /usr/share/fonts/truetype/arial
gcloud storage cp "gs://$B/fonts/*.ttf" /usr/share/fonts/truetype/arial/
fc-cache -f > /dev/null
fc-list | grep -qi arial
curl -LsSf https://astral.sh/uv/install.sh | env UV_INSTALL_DIR=/usr/local/bin sh
mkdir -p /opt/setup && cd /opt/setup
gcloud storage cp "gs://$B/$OUT/env.tar.gz" .
tar xzf env.tar.gz                                          # pyproject.toml and uv.lock of animations/
export UV_PROJECT_ENVIRONMENT=/opt/venv UV_PYTHON_INSTALL_DIR=/opt/python
uv sync --frozen --python 3.12
chmod -R a+rX /opt/venv /opt/python
/opt/venv/bin/python -c "import manim; print('manim', manim.__version__)"
mkdir -p /work/jobs /work/slots /work/bin /work/runs /work/finals
gcloud storage cp "gs://$B/$OUT/bin/*.sh" /work/bin/
chmod 755 /work/bin/*.sh
test -x /work/bin/bench_job.sh
id bench > /dev/null 2>&1 || useradd -m -s /bin/bash bench
chown -R bench:bench /work
touch /opt/bench_ready
echo "ready $(date -u +%H:%M:%S)"
