# renders pieces here from the last one down, skipping those already back from the other machines
cd /home/user/feckless-woof/$1
for p in $(seq 59 -1 0); do q=$(printf %02d $p); [ -f out/STOP ] && break; (cd ..; git fetch -q origin claude/isometric-infographic; git ls-tree -r FETCH_HEAD --name-only | grep -q "^$1/parts/a$q.mp4") && continue; TG=a node partx.cjs $p 60; done
