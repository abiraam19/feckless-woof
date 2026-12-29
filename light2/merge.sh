# merge.sh k : weaves the two passes of one part into 60 fps
cd /home/user/feckless-woof/light2; q=$(printf %02d $1); o=m60/m$q.mp4; [ -s $o ] && exit 0
a=parts/a$q.mp4; [ -f $a ] || a=loc/a$q.mp4; b=parts/b$q.mp4; [ -f $b ] || b=loc/b$q.mp4; [ -f $a ] && [ -f $b ] || exit 1
W="[0:v]setpts=2*N/60/TB[a];[1:v]setpts=(2*N+1)/60/TB[b];[a][b]interleave,setpts=N/60/TB"
C="-r 60 -c:v libx264 -preset veryfast -crf 14 -maxrate 17500k -bufsize 28M -profile:v high -level 4.2 -x264-params open-gop=0 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
ffmpeg -y -v error -i $a -i $b -filter_complex "$W[o]" -map "[o]" $C m60/t$q.mp4
n=$(awk -v k=$1 '$1==k{print $2*2}' out/exp.txt); m=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 m60/t$q.mp4 | tr -d ,); [ "$m" = "$n" ] && mv m60/t$q.mp4 $o && echo "merged $q" || echo "part $q expected $n got $m"
