# finish.sh <project> <name>: joins the pieces with the sound
cd /home/user/feckless-woof/$1; mkdir -p final; : > out/list.txt; N=0
for p in $(seq 0 59); do q=$(printf %02d $p); f=parts/a$q.mp4; [ -s $f ] || f=loc/a$q.mp4; [ -s $f ] || { echo "missing $q"; exit 1; }; echo "file '$PWD/$f'" >> out/list.txt; done
ffmpeg -y -v error -f concat -safe 0 -i out/list.txt -i out/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -movflags +faststart "final/$2.mp4"
ffprobe -v error -count_packets -show_entries stream=codec_type,width,height,r_frame_rate,nb_read_packets,duration -of csv=p=0 "final/$2.mp4"; ls -la final | tail -1
