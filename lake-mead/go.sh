# go.sh <N>: four workers, interleaved blocks of 40 frames
cd "$(dirname "$0")"; for w in 0 1 2 3; do S=""; for((i=w*40;i<$1;i+=160)); do S="$S $i-$((i+40))"; done; node render.cjs 2 1440 out/f $S > out/r$w.log 2>&1 & done; wait; echo ALLDONE; ls out/f/*.jpg | wc -l; cat out/r?.log
