cd "$(dirname "$0")"; while [ ! -f dub/n16.wav ] || [ ! -f dub/n16.json ]; do pgrep -f "dub.py" >/dev/null || break; sleep 1; done; sleep 1
[ -f dub/n16.wav ] && [ -f dub/n15.wav ] && bash build.sh > out/build.log 2>&1; tail -3 out/build.log
