# merge.sh k : weaves the two passes of one part into 60 fps; the parts around 17 to 25 s get the corrected count scene
cd /home/user/feckless-woof/island2; q=$(printf %02d $1); o=m60/m$q.mp4; [ -s $o ] && exit 0
a=parts/a$q.mp4; [ -f $a ] || a=loc/a$q.mp4; b=parts/b$q.mp4; [ -f $b ] || b=loc/b$q.mp4; [ -f $a ] && [ -f $b ] || exit 1
W="[0:v]setpts=2*N/60/TB[a];[1:v]setpts=(2*N+1)/60/TB[b];[a][b]interleave,setpts=N/60/TB"
C="-r 60 -c:v libx264 -preset veryfast -crf 14 -maxrate 17500k -bufsize 28M -profile:v high -level 4.2 -x264-params open-gop=0 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
S=$(awk -v k=$1 '$1<k{s+=$2*2}END{print s+0}' out/exp.txt); n=$(awk -v k=$1 '$1==k{print $2*2}' out/exp.txt); X=1000; Y=1512
J="scale=1080:1920:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p"
if [ $S -lt $Y ] && [ $((S+n)) -gt $X ]; then [ -s /tmp/cnt/0$((Y-1)).jpg ] || exit 1; p=$((X>S?X-S:0)); q2=$((Y<S+n?Y-S:n))
  if [ $p = 0 ] && [ $q2 = $n ]; then ffmpeg -y -v error -framerate 60 -start_number $S -i /tmp/cnt/%05d.jpg -frames:v $n -vf "$J" $C m60/t$q.mp4
  elif [ $p -gt 0 ]; then ffmpeg -y -v error -i $a -i $b -framerate 60 -start_number $X -i /tmp/cnt/%05d.jpg -filter_complex "$W,trim=end_frame=$p,setpts=N/60/TB[x];[2:v]$J,trim=end_frame=$((n-p)),setpts=N/60/TB[y];[x][y]concat=n=2:v=1[o]" -map "[o]" $C m60/t$q.mp4
  else ffmpeg -y -v error -i $a -i $b -framerate 60 -start_number $S -i /tmp/cnt/%05d.jpg -filter_complex "[2:v]$J,trim=end_frame=$q2,setpts=N/60/TB[x];$W,trim=start_frame=$q2,setpts=N/60/TB[y];[x][y]concat=n=2:v=1[o]" -map "[o]" $C m60/t$q.mp4; fi
else ffmpeg -y -v error -i $a -i $b -filter_complex "$W[o]" -map "[o]" $C m60/t$q.mp4; fi
n=$(awk -v k=$1 '$1==k{print $2*2}' out/exp.txt); m=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 m60/t$q.mp4 | tr -d ,); [ "$m" = "$n" ] && mv m60/t$q.mp4 $o && echo "merged $q" || echo "part $q expected $n got $m"
