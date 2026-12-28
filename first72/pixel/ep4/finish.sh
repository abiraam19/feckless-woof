# after the first full render: redraw a changed stretch of frames, join, make the smaller copy. usage: finish.sh FROM TO
cd "$(dirname "$0")"; until grep -q BUILT out/build.log; do sleep 3; done
for i in $(seq $1 $2); do rm -f out/f/$(printf %05d $i).jpg; done; bash build.sh keep > out/build2.log 2>&1
ffmpeg -y -v error -i out/first72-ep4-the-bridge-1080p.mp4 -c:v libx264 -preset veryfast -b:v 5800k -maxrate 7500k -bufsize 12M -c:a copy -movflags +faststart out/first72-ep4-the-bridge-review.mp4; tail -14 out/build2.log | cut -c1-700
