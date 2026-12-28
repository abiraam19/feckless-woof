# motion test 2: check, draw in three parts side by side, mix, join
cd "$(dirname "$0")"; mkdir -p out/f2; PAGE=motion2.html SCALE=.3 EVAL=check node ../kit/render.cjs . out/m2 | tee out/check.txt; grep -q CLEAN out/check.txt || exit 1
if [ -z "$1" ]; then P="0-256 256-512 512-768"; else P="$*"; fi; for r in $P; do PAGE=motion2.html node ../kit/render.cjs . out/f2 $r > out/r2-$r.log 2>&1 & done; wait
/root/lemo-opuscar/.venv/bin/python sound2.py; ffmpeg -y -v error -framerate 30 -i out/f2/%05d.jpg -i out/mix2.wav -c:v libx264 -crf 15 -preset medium -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -shortest -movflags +faststart out/motion2.mp4; echo BUILT; ls out/f2 | wc -l
