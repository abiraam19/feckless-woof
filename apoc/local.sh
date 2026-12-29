cd /home/user/feckless-woof/apoc
for p in 39 38 37 36 35 34 33 32 31 30 29 28 27 26; do q=$(printf %02d $p); [ -f out/STOP ] && break; (cd ..; git fetch -q origin claude/isometric-infographic; git ls-tree -r FETCH_HEAD --name-only | grep -q "apoc/parts/b$q.mp4") && continue; node partloc.cjs $p 40; done
