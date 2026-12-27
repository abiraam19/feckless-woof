#!/bin/bash
# brings recorded passages from the other machines into dub/ until all 20 are in
cd "$(git rev-parse --show-toplevel)"; D=last-train/dub
while true; do
  for b in lt-voice lt-voice-2 lt-voice-3 lt-farm-1 lt-farm-2 lt-farm-3; do git fetch -q origin claude/$b 2>/dev/null || continue; c=$(git rev-parse FETCH_HEAD)
    for f in $(git ls-tree --name-only $c $D/ 2>/dev/null | grep wav); do p=$(basename $f .wav); [ -f $D/$p.wav ] && continue; git show $c:$D/$p.json > /tmp/bf/v.json && git show $c:$f > /tmp/bf/v.wav && mv /tmp/bf/v.json $D/$p.json && mv /tmp/bf/v.wav $D/$p.wav && echo "$(date +%T) $p from $b"; done; done
  [ $(ls $D/*.wav 2>/dev/null | wc -l) = 20 ] && echo ALL && exit; sleep 8; done
