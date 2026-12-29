# finish.sh : joins the parts, lays the captions on, adds the sound
cd "$(dirname "$0")"; mkdir -p final; : > out/list.txt; bad=0
while read p n; do q=$(printf %02d $p); f=$PWD/loc/t$q.mp4; [ -f $f ] || f=$PWD/parts/t$q.mp4; m=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $f 2>/dev/null|tr -d ,); [ "$m" = "$n" ] || { echo "part $q expected $n got $m"; bad=1; }; echo "file '$f'" >> out/list.txt; done < out/exp.txt
[ $bad = 1 ] && exit 1
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -framerate 30 -i out/cap/f/%05d.png -i out/mix.wav -filter_complex "[0:v]setpts=N/30/TB[v];[v][1:v]overlay=0:1380:format=auto,format=yuv420p[o]" -map "[o]" -map 2:a -r 30 -c:v libx264 -preset fast -crf 14 -maxrate 24M -bufsize 36M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 320k -movflags +faststart "final/N - Nine Glass Cubes (Miami).mp4"
ffprobe -v error -select_streams v -count_packets -show_entries stream=width,height,nb_read_packets,duration,bit_rate -of default=nw=1 final/N*.mp4; ls -la final
