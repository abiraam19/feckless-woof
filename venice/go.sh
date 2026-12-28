#!/bin/bash
# finishes the film in one chain: narration, timing, sound, picture, join
cd "$(dirname "$0")"; P=$1
until [ -f dub/wood.json ] || ! kill -0 $P 2>/dev/null; do sleep 1; done; sleep .5; kill -9 $P 2>/dev/null; sleep 1
bash voice.sh >> out/voice.log 2>&1; echo "voice $(date +%s)"; /opt/tv/bin/python timeline.py; echo "timed $(date +%s)"
rm -rf out/film; /opt/tv/bin/python sound.py > out/sound.log 2>&1 & node render.cjs 4 1 > out/render.log 2>&1; wait; echo "rendered $(date +%s)"; ./join.sh; echo "ALLDONE $(date +%s)"
