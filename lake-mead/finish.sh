cd "$(dirname "$0")"; N=$(python3 -c "import json;print(round(json.load(open('timeline.json'))['dur']*30))"); bash go.sh $N; date -u +%T
ffmpeg -y -v error -framerate 30 -i out/f/%05d.jpg -i out/mix.wav -c:v libx264 -preset medium -b:v 17M -maxrate 26M -bufsize 40M -profile:v high -pix_fmt yuv420p -vf "scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart -shortest out/lake-mead-reel-4k.mp4
date -u +%T; ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -show_entries format=size -of compact out/lake-mead-reel-4k.mp4
ffmpeg -hide_banner -nostats -i out/lake-mead-reel-4k.mp4 -vf "scale=270:-2,blackdetect=d=0.05,freezedetect=n=0.0003:d=0.5" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_(start|dur)|^ *(I|Peak):"
ffmpeg -y -v error -i out/lake-mead-reel-4k.mp4 -vf "fps=1/2.7,scale=216:-2,tile=8x4" -frames:v 1 out/final.jpg
/tmp/claude-0/s/114017275567/scratchpad/tvenv/bin/python -c "
from faster_whisper import WhisperModel
print(' '.join(s.text for s in WhisperModel('small.en',compute_type='int8').transcribe(__import__('librosa').load('out/mix.wav',sr=16000)[0])[0]))"
