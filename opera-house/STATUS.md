# The Roof Nobody Could Build (Sydney Opera House reel)
Approved script in script.py (the ending is a statement, not a question). Voice first, then render: they do not fit in memory together.
Steps: bash voice.sh; /opt/tv/bin/python timeline.py; node look.cjs out/x.jpg .5 <times>; node render.cjs 4 1.5; /opt/tv/bin/python sound.py; ./join.sh; send to the user and notify.

STATUS: finished and sent. 1:27, 1080x1920, 30 fps.
