# merge.sh k : weaves the two passes of one part into 60 fps; part 29 also gets the corrected river frames
cd /home/user/feckless-woof/apoc; q=$(printf %02d $1); o=m60/m$q.mp4; [ -s $o ] && exit 0
a=parts/a$q.mp4; [ -f $a ] || a=loc/a$q.mp4; b=parts/b$q.mp4; [ -f $b ] || b=loc/b$q.mp4; [ -f $a ] && [ -f $b ] || exit 1
W="[0:v]setpts=2*N/60/TB[a];[1:v]setpts=(2*N+1)/60/TB[b];[a][b]interleave,setpts=N/60/TB"
C="-r 60 -c:v libx264 -preset veryfast -crf 14 -maxrate 17500k -bufsize 28M -profile:v high -level 4.2 -x264-params open-gop=0 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv"
if [ $1 = 29 ]; then ffmpeg -y -v error -i $a -i $b -framerate 60 -start_number 6708 -i /tmp/riv/%05d.jpg -filter_complex "$W,split[p][r];[p]trim=end_frame=38,setpts=N/60/TB[x];[2:v]scale=1080:1920:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,trim=end_frame=151,setpts=N/60/TB[y];[r]trim=start_frame=189,setpts=N/60/TB[z];[x][y][z]concat=n=3:v=1[o]" -map "[o]" $C m60/t$q.mp4
else ffmpeg -y -v error -i $a -i $b -filter_complex "$W[o]" -map "[o]" $C m60/t$q.mp4; fi
n=$(awk -v k=$1 '$1==k{print $2*2}' out/exp.txt); m=$(ffprobe -v error -select_streams v -count_packets -show_entries stream=nb_read_packets -of csv=p=0 m60/t$q.mp4 | tr -d ,); [ "$m" = "$n" ] && mv m60/t$q.mp4 $o && echo "merged $q" || echo "part $q expected $n got $m"
