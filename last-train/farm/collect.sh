#!/bin/bash
# brings finished pieces from the render machines into /tmp/ch and prints how many are in
cd "$(git rev-parse --show-toplevel)"; mkdir -p /tmp/ch; ID=$(python3 -c "import json;print(json.load(open('last-train/farm/job.json'))['id'])")
for i in lt-farm-1 lt-farm-2 lt-farm-3 lt-voice lt-voice-2 lt-voice-3; do git fetch -q origin claude/$i 2>/dev/null || continue; c=$(git rev-parse FETCH_HEAD); base=$(git merge-base $c HEAD); [ "$(git show $c:last-train/farm/job.json 2>/dev/null | python3 -c "import json,sys;print(json.load(sys.stdin)['id'])" 2>/dev/null)" = "$ID" ] || continue
  for f in $(git ls-tree --name-only $c last-train/farm/out/ 2>/dev/null); do o=/tmp/ch/$(basename $f); [ -f $o ] || { git show $c:$f > $o.tmp && mv $o.tmp $o; }; done; done
ls /tmp/ch/*.mp4 2>/dev/null | wc -l; cat /tmp/ch/err* 2>/dev/null | tail -5
