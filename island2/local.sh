cd /home/user/feckless-woof/island2
for p in $(seq 39 -1 0); do q=$(printf %02d $p); [ -f out/STOP ] && break; (cd ..; git fetch -q origin claude/isometric-infographic; git ls-tree -r FETCH_HEAD --name-only | grep -q "island2/parts/b$q.mp4") && continue; node partloc.cjs $p 40; rm -rf /tmp/lf$p; done
