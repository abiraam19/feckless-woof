#!/bin/bash
# render.sh <film> [workers]: 4K frames in short chunks (resumable), then joined with the finished sound. Do not run next to the voice recorder: both need the memory.
cd "$(dirname "$0")"; F=$1; J=${2:-4}; O=out/$F; mkdir -p $O; N=$(python3 -c "import json;print(int(json.load(open('$F/timeline.json'))['dur']*24))"); C=48
one(){ F=$1;a=$2;b=$3;f=out/$F/$(printf %05d $a).mp4;[ -s $f ]&&exit 0;./$F/build/film run 2160 $a $b 2>/dev/null|ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s 2160x3840 -r 24 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -i - -c:v libx264 -preset veryfast -crf 18 -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -f mp4 $f.part && mv $f.part $f; }; export -f one
for a in $(seq 0 $C $((N-1)));do b=$((a+C));[ $b -gt $N ]&&b=$N;echo $F $a $b;done | xargs -P $J -L1 bash -c 'one $0 $1 $2'
echo done $F $N frames, chunks $(ls $O/*.mp4|wc -l)
