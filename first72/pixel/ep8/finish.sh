# after the first full render: redraw the named shots, join, make the smaller copy. usage: finish.sh SHOT SHOT ...
cd "$(dirname "$0")"; until grep -q BUILT out/build.log; do sleep 3; done
python3 - "$@" <<'P'
import json,os,sys
for n,a,b in json.load(open('out/shots.json'))['SH']:
    if n in sys.argv[1:]:
        for i in range(max(0,int(a*30)-1),int(b*30)+2):
            f='out/f/%05d.jpg'%i
            if os.path.exists(f):os.remove(f)
P
bash build.sh keep > out/build2.log 2>&1
ffmpeg -y -v error -i out/first72-ep8-the-last-train-1080p.mp4 -c:v libx264 -preset veryfast -b:v 5800k -maxrate 7500k -bufsize 12M -c:a copy -movflags +faststart out/first72-ep8-the-last-train-review.mp4; tail -14 out/build2.log | cut -c1-700
