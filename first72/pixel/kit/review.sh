#!/bin/bash
# review.sh <episode folder>: 60 stills, two per shot (30% and 80%), as out/rv1.jpg .. rv3.jpg for the reviewer
cd "$1"; rm -rf out/rs out/rs0 out/rs1 out/rs2; T=$(python3 -c "
import json;print(','.join(f'{a+(b-a)*k:.2f}' for n,a,b in json.load(open('out/shots.json'))['SH'] for k in (.3,.8)))")
if [ -n "$FRAMES" ]; then mkdir -p out/rs; python3 - "$T" "$FRAMES" <<'P'
import sys,shutil
for i,t in enumerate(sys.argv[1].split(',')):shutil.copy(f'{sys.argv[2]}/{int(float(t)*30):05d}.jpg',f'out/rs/{i:05d}.jpg')
P
else IFS=, read -ra A <<< "$T"; for w in 0 1 2; do L=""; for((i=w;i<${#A[@]};i+=3)); do L="$L,${A[i]}"; done; SCALE=.4 node ../kit/render.cjs . out/rs$w "${L#,}" >/dev/null & done; wait; mkdir -p out/rs; mv out/rs[012]/*.jpg out/rs/; rmdir out/rs[012]; fi
F=(out/rs/*.jpg); n=${#F[@]}; h=$(((n+2)/3)); for k in 0 1 2; do montage "${F[@]:k*h:h}" -resize 420x -tile 7x -geometry +4+4 out/rv$((k+1)).jpg; done; ls out/rs | wc -l
