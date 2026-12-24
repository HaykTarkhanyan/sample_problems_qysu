#!/bin/bash
# review_copy.sh <Name>: light 720p30 copy of /work/finals/<Name>.mp4 with the narration as captions in a band under the picture.
# Runs inside a bench job (in animations/ of any pushed video). Result: /work/finals/<Name>_captions.mp4. LF only.
set -e
n=$1
mkdir -p media/review
ffmpeg -v error -y -i /work/finals/$n.mp4 -an -vf "scale=1280:720:flags=lanczos,fps=30" -c:v libx264 -preset veryfast -crf 16 -threads ${2:-3} media/review/$n.mp4
cp /work/finals/$n.srt media/review/$n.srt
python tools/non_essential/caption_draft.py media/review/$n.mp4
ls -la media/review
ffmpeg -v error -y -i media/review/${n}_captions.mp4 -c:v libx264 -preset medium -crf 24 -movflags +faststart -threads ${2:-3} /work/finals/${n}_captions.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 /work/finals/${n}_captions.mp4
