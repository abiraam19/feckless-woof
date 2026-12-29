#!/bin/bash
# joins picture and sound into the final file and checks it
cd "$(dirname "$0")"; O=out/the-tunnel-lowered-onto-the-seabed-1080p.mp4
ffmpeg -y -v error -framerate 24 -i out/film/%05d.jpg -i out/mix.wav -vf "scale=1080:1920:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset fast -crf 16 -maxrate 18M -bufsize 27M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=size,bit_rate -of compact $O
ffmpeg -hide_banner -nostats -i $O -vf "scale=270:-2,blackdetect=d=0.05,freezedetect=n=0.0003:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ *(I|Peak):"
