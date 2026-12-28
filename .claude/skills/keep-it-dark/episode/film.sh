# final picture: 3 renderers side by side, each writes chunks of 200 frames, every chunk becomes a clip and its frames are removed (disk)
cd "$(dirname "$0")"; N=$(python3 -c "import json;print(round(json.load(open('timeline.json'))['D']*30))"); mkdir -p out/seg
one(){ a=$1; b=$((a+200)); [ $b -gt $N ] && b=$N; s=out/seg/$(printf %05d $a); [ -s $s.mp4 ] && return; for try in 1 2; do rm -rf $s; PAGE=index.html node ../kit/render.cjs . $s "$a-$b" > $s.log 2>&1; [ "$(ls $s | wc -l)" = $((b-a)) ] && break; done
 ffmpeg -v error -y -framerate 30 -start_number $a -i $s/%05d.jpg -c:v libx264 -preset veryfast -crf 11 -pix_fmt yuv420p $s.tmp.mp4 && mv $s.tmp.mp4 $s.mp4 && rm -rf $s; }
export -f one; export N; seq 0 200 $((N-1)) | xargs -P 3 -I{} bash -c 'one {}'
echo SEGMENTS $(ls out/seg/*.mp4 | wc -l) of $(( (N+199)/200 ))
