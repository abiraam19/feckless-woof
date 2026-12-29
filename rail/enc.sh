# enc.sh part : encodes locally rendered frames of one part
cd "$(dirname "$0")"; read a b < <(python3 -c "
import json,sys;o=json.load(open('out/cuts.json'));print(o[$1],o[$1+1])"); n=$((b-a)); c=0; for i in $(seq $a $((b-1))); do [ -s /tmp/all/$(printf %05d $i).jpg ] && c=$((c+1)); done; [ $c = $n ] || { echo "part $1 has $c of $n"; exit 1; }
ffmpeg -y -v error -framerate 60 -start_number $a -i /tmp/all/%05d.jpg -frames:v $n -vf "scale=1080:1920:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset veryfast -crf 13 -maxrate 17500k -bufsize 28M -profile:v high -level 4.2 -x264-params open-gop=0 -colorspace bt709 -color_primaries bt709 -color_trc bt709 loc/r$(printf %02d $1).mp4 && echo "part $1 ok"
