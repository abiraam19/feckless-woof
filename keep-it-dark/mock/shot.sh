# draws mockup pictures in parallel: shot.sh SCALE n n n
S=$1; shift; cd "$(dirname "$0")"; for n in "$@"; do (SCALE=$S timeout 115 node ../kit/render.cjs . out/p$n "$n-$((n+1))" 2>&1 | grep -iv "frames\|first" | head -5) & [ $(jobs -r | wc -l) -ge 3 ] && wait -n; done; wait
