# a 4th renderer from the end of the film backwards; own folder names, so it never touches the other three
E=/home/user/feckless-woof/keep-it-dark/ep1; cd $E || exit 1; N=$(python3 -c "import json;print(round(json.load(open('timeline.json'))['D']*30))")
for a in $(seq 0 200 $((N-1)) | tac); do b=$((a+200)); [ $b -gt $N ] && b=$N; n=$(printf %05d $a); [ -e out/seg/$n -o -s out/seg/$n.mp4 ] && break; w=$E/out/seg/w$n; PAGE=index.html node ../kit/render.cjs . $w "$a-$b" > $w.log 2>&1; [ "$(ls $w | wc -l)" = $((b-a)) ] || continue
 ffmpeg -v error -y -framerate 30 -start_number $a -i $w/%05d.jpg -c:v libx264 -preset veryfast -crf 11 -pix_fmt yuv420p $w.tmp.mp4 && mv $w.tmp.mp4 out/seg/$n.mp4 && find $w -name '*.jpg' -delete && rmdir $w; done
