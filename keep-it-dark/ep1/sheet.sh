# contact sheets: sh sheet.sh [shot names...]  two pictures per shot
cd "$(dirname "$0")"; T=$(python3 - "$@" <<'P'
import json,sys
print(','.join('%.2f'%(a+(b-a)*k) for n,a,b in json.load(open('timeline.json'))['SH'][:-1] if len(sys.argv)<2 or n in sys.argv[1:] for k in (.3,.8)))
P
); rm -rf out/all; mkdir -p out/all; for i in 0 1; do L=$(python3 -c "print(','.join('$T'.split(',')[$i::2]))"); PAGE=index.html SCALE=${SC:-.4} timeout 118 node ../kit/render.cjs . out/all "$L" 2>&1 | grep -i "err\|404" & done; wait; cd out/all; ls *.jpg | split -l ${PER:-20} - s_; for f in s_*; do montage $(cat $f) -tile ${COL:-10}x -geometry ${G:-250x444}+3+3 -background '#333' ../$f.jpg; done; ls s_*
