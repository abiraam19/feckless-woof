# voice -> timing -> picture (4 workers) + sound -> 1080p file -> checks.  usage: build.sh [skip-picture]
cd "$(dirname "$0")"; PY=/root/lemo-opuscar/.venv/bin/python; $PY timeline.py; N=$(python3 -c "import json;print(int(json.load(open('timeline.json'))['dur']*30))")
SC=1 node render.cjs out/t mid; if [ -z "$1" ]; then rm -rf out/f; for w in 0 1 2 3; do S=""; for((i=w*40;i<N;i+=160)); do S="$S $i-$((i+40))"; done; node render.cjs out/f $S > out/r$w.log 2>&1 & done; wait; cat out/r?.log; ls out/f | wc -l; fi
$PY sound.py 2>&1 | grep -v Warn | cut -c1-420
O=out/first72-ep1-1080p.mp4; ffmpeg -y -v error -framerate 30 -i out/f/%05d.jpg -i out/mix.wav -c:v libx264 -preset medium -crf 19 -maxrate 11M -bufsize 18M -profile:v high -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -af "aresample=192000,alimiter=limit=0.78:level=0:attack=1:release=60,aresample=48000" -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest $O
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=size -of compact $O
ffmpeg -hide_banner -nostats -i $O -vf "scale=270:-2,blackdetect=d=0.05,freezedetect=n=0.0003:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ *(I|Peak):"
ffmpeg -y -v error -i $O -vf "fps=2/3,scale=236:-2,tile=11x5" -frames:v 1 out/final.jpg; echo BUILT
