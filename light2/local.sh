# renders the second pass here, from the last part down
cd /home/user/feckless-woof/light2
for p in $(seq 59 -1 0); do q=$(printf %02d $p); [ -f out/STOP ] && break; [ -s parts/b$q.mp4 ] && continue; TG=b node partx.cjs $p 60; done
