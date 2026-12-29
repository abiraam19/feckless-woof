cd /home/user/feckless-woof/apoc
while pgrep -f "partloc.cjs 10 40" >/dev/null; do sleep 1; done; for p in 16 23 19 15; do q=$(printf %02d $p); (cd ..; git fetch -q origin claude/isometric-infographic; git ls-tree -r FETCH_HEAD --name-only | grep -q "apoc/parts/b$q.mp4") && continue; node partloc.cjs $p 40; done
