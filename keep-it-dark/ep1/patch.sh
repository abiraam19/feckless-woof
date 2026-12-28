# bash patch.sh shot shot ...  renders single shots again and lays them over the finished film -> out/full.mp4
E=/home/user/feckless-woof/keep-it-dark/ep1; cd $E || exit 1; mkdir -p out/patch
python3 - "$@" > out/patch/jobs <<'P'
import json,sys
for n,a,b in json.load(open('timeline.json'))['SH']:
    if n in sys.argv[1:]:
        a=round(a*30);b=round(b*30)
        for c in range(a,b,120):print(f'{n}_{c:05d}',c,min(b,c+120))
P
p(){ w=$E/out/patch/$1; PAGE=index.html node ../kit/render.cjs . $w "$2-$3" > $w.log 2>&1; [ "$(ls $w | wc -l)" = $(($3-$2)) ] && ffmpeg -v error -y -framerate 30 -start_number $2 -i $w/%05d.jpg -c:v libx264 -preset veryfast -crf 11 -pix_fmt yuv420p $w.tmp.mp4 && mv $w.tmp.mp4 $w.mp4 && find $w -name '*.jpg' -delete && rmdir $w; }
export -f p; export E; xargs -P 4 -L1 bash -c 'p $0 $1 $2' < out/patch/jobs
[ "$(ls out/patch/*_?????.mp4 | wc -l)" -ge "$(wc -l < out/patch/jobs)" ] && echo PATCHED
