#!/bin/bash
# joins the rendered parts with the soundtrack: local re-renders win over the first set
cd "$(dirname "$0")"; D=$1; mkdir -p final; : > out/list.txt
for p in $(seq -w 0 19); do f=$D/a$p.mp4; [ -f parts/a$p.mp4 ] && f=$PWD/parts/a$p.mp4; echo "file '$f'" >> out/list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -i out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "final/I - The Telescope That Could Not Fail Once (Webb).mp4"
ffprobe -v error -select_streams v -count_packets -show_entries stream=width,height,nb_read_packets,r_frame_rate,bit_rate,duration -of default=nw=1 final/I*.mp4; ls -la final
