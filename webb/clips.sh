#!/bin/bash
# turns the real NASA clips into numbered frames for the film page
cd "$(dirname "$0")"; mkdir -p cf; for f in footage/*.mp4; do n=$(basename $f .mp4); mkdir -p cf/$n; ffmpeg -y -v error -i $f -q:v 2 cf/$n/%04d.jpg & done; wait; du -sh cf; for d in cf/*; do echo $d $(ls $d | wc -l); done
