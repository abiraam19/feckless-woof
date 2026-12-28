# The City That Floats (Icon of the Seas reel)
Approved script: script.py. Voice: 2-true-crime-host, positive and slightly upbeat. The final film must be 1080x1920, 30 fps.

Order of work (record first, then render: the voice model and the browsers do not fit in memory together):
1. `bash voice.sh` records missing lines into dub/ (finished lines are skipped)
2. `/opt/tv/bin/python timeline.py` cleans and times the lines
3. `node look.cjs out/x.jpg .5 <times>` checks frames
4. `node render.cjs` renders out/film/*.jpg, `/opt/tv/bin/python sound.py` makes out/mix.wav, then join and check
5. Send the film to the user, push notification, update the progress page

Photo used in the film: Chakie2, Wikimedia Commons, CC BY-SA 4.0 (credit shown on screen and at the end).

STATUS: finished. Final file out/the-city-that-floats-1080p.mp4 (1:54, 1080x1920, 30 fps) was sent to the user. To rebuild: node render.cjs 4 1.5, then sound.py, then join.sh.
