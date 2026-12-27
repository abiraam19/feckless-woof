#!/bin/bash
# joins the pieces, adds the sound, writes both versions
cd "$(dirname $0)/.."; O=out/send; mkdir -p $O; ls /tmp/ch/*.mp4 | sort | sed "s/.*/file '&'/" > /tmp/ch/list.txt
ffmpeg -y -v error -f concat -safe 0 -i /tmp/ch/list.txt -c copy /tmp/ch.film.mp4 && N=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 /tmp/ch.film.mp4); echo "frames $N"
A="-c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest"; C="-pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -tag:v hvc1"
ffmpeg -y -v error -i /tmp/ch.film.mp4 -i out/mix.wav -map 0:v -map 1:a -c:v libx264 -preset fast -crf 17 -maxrate 8200k -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A $O/last-train-iphone-fullscreen.mp4 &
ffmpeg -y -v error -stats -i /tmp/ch.film.mp4 -i out/mix.wav -map 0:v -map 1:a -vf "crop=1320:2346:0:260,hqdn3d=2:1.5:4:4,scale=2160:3840:flags=bicubic" -c:v libx264 -preset veryfast -crf 18 -maxrate 8200k -bufsize 24M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 $A $O/last-train-tiktok-4k.mp4 & wait; ls -la $O
