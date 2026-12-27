#!/bin/bash
# render worker: waits for farm/job.json on the main branch, draws its share of chunks, pushes them to its own branch.  worker.sh <index> <own branch>
I=$1; BR=$2; MAIN=claude/nice-mendel-tlpewa; cd "$(git rev-parse --show-toplevel)"; mkdir -p /tmp/ch; last=none
while true; do
  git fetch -q origin $MAIN 2>/dev/null; rev=$(git show origin/$MAIN:last-train/farm/job.json 2>/dev/null | python3 -c "import json,sys;print(json.load(sys.stdin)['id'])" 2>/dev/null)
  if [ "$rev" = STOP ]; then exit 0; fi
  if [ -n "$rev" ] && [ "$rev" != "$last" ]; then
    last=$rev; git checkout -q -f origin/$MAIN; git checkout -q -B farmwork; rm -rf /tmp/ch/*; mkdir -p last-train/farm/out
    python3 -c "import json;[print(*c) for c in json.load(open('last-train/farm/job.json'))['work'][$I]]" > /tmp/ch.txt
    (cd last-train; xargs -P 4 -L 1 -a /tmp/ch.txt sh -c '"$HOME"/skv/bin/python film.py chunk $1 $2 /tmp/ch/$0.mp4 2>>/tmp/ch/err.log'; touch /tmp/ch/DONE) &
    while true; do
      sleep 12; n=0; for f in /tmp/ch/*.mp4; do [ -f "$f" ] && [ ! -f last-train/farm/out/$(basename $f) ] && cp $f last-train/farm/out/ && n=1; done
      [ -f /tmp/ch/err.log ] && tail -5 /tmp/ch/err.log > last-train/farm/out/err-$I.log
      fin=0; [ -f /tmp/ch/DONE ] && [ $n = 0 ] && fin=1 && echo $rev > last-train/farm/out/done-$I
      if [ $n = 1 ] || [ $fin = 1 ]; then git add -f last-train/farm/out; git commit -qm "frames"; git push -q -f origin HEAD:refs/heads/$BR; fi
      [ $fin = 1 ] && break
      git fetch -q origin $MAIN; r2=$(git show origin/$MAIN:last-train/farm/job.json | python3 -c "import json,sys;print(json.load(sys.stdin)['id'])"); [ "$r2" != "$rev" ] && pkill -f "film.py chunk" ; [ "$r2" != "$rev" ] && break
    done
  fi
  sleep 5
done
