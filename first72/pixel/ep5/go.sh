cd "$(dirname "$0")"; while [ ! -f dub/n9.wav ] || [ ! -f dub/n9.json ]; do pgrep -f "dub.py" >/dev/null || break; sleep 1; done; sleep 1
[ -f dub/n9.wav ] && [ -f dub/n8.wav ] && bash build.sh > out/build.log 2>&1; tail -3 out/build.log
