# the whole motion test: draws in three parts side by side, mixes, joins
cd "$(dirname "$0")"; rm -rf out/f; mkdir -p out/f; for r in 0-152 152-304 304-456; do PAGE=motion.html node ../kit/render.cjs . out/f $r > out/r$r.log 2>&1 & done; wait
/root/lemo-opuscar/.venv/bin/python sound.py; ffmpeg -y -v error -framerate 30 -i out/f/%05d.jpg -i out/mix.wav -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart out/motion.mp4; echo BUILT; ls out/f | wc -l
