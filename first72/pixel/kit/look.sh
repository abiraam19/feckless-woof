#!/bin/bash
# look.sh <episode> [k 0..1 of each shot | "1.5,3"]: quick stills on 4 workers -> out/look1.jpg, look2.jpg (needs timeline.js)
cd "$1"; K=${2:-.6}; rm -rf out/lk; mkdir -p out/lk; SCALE=.3 node ../kit/render.cjs . out/lk0 "0" | grep -v frames; [ -f out/shots.json ] || exit 1
if [[ "$K" == *,* ]]; then T="$K"; else T=$(python3 -c "
import json;print(','.join(f'{a+(b-a)*$K:.2f}' for n,a,b in json.load(open('out/shots.json'))['SH']))"); fi
IFS=, read -ra A <<< "$T"; for w in 0 1 2 3; do L=""; for((i=w;i<${#A[@]};i+=4)); do L="$L,${A[i]}"; done; [ -n "$L" ] && SCALE=${SC:-.4} node ../kit/render.cjs . out/lk "${L#,}" | grep -v frames & done; wait
F=(out/lk/*.jpg); n=${#F[@]}; h=$(((n+1)/2)); for k in 0 1; do montage "${F[@]:k*h:h}" -resize 340x -tile 6x -geometry +3+3 out/look$((k+1)).jpg; done; echo $n stills
