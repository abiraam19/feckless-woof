#!/bin/bash
# joins the rendered parts with the soundtrack, after checking that every part has the right number of frames
cd "$(dirname "$0")"; mkdir -p final; : > out/list.txt; bad=0
while read p n; do q=$(printf %02d $p); f=$PWD/loc/s$q.mp4; [ -f $f ] || f=$1/s$q.mp4; m=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $f 2>/dev/null|tr -d ,); [ "$m" = "$n" ] || { echo "part $q expected $n got $m"; bad=1; }; echo "file '$f'" >> out/list.txt; done < out/exp60.txt
[ $bad = 1 ] && exit 1
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -i out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "final/M - The Station Built Between Two Trains (Hatsushima).mp4"
ffprobe -v error -select_streams v -count_packets -show_entries stream=width,height,nb_read_packets,duration,bit_rate -of default=nw=1 final/M*.mp4; ls -la final
