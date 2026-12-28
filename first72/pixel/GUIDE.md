# The First 72 Hours: series guide
Read this page first in every new episode. It is enough to build one; open kit files only to add something.

## Fixed decisions
- 2.5D pixel art, 1080 x 1920, 30 fps, about 70 s, 25 to 32 shots. Voice 2 narrates, voice 5 is the radio (filtered in timeline.py).
- Serious and plain. Gore stays off screen. Mara always wears the red scarf, the one bright colour. Cold blue outside, warm lamps inside.
- Real silences around the big moments. Music never stops by accident: it rings out at the end.
- Every episode ends on the clock (72:00:00 counting down), one question for the comments and "NEXT: ...".
- Text stays inside x 100-980, y 220-1520.

## Story
1 He Sat Up (hour 0-4, clock 68). 2 No Signal (6). 3 Empty Shelves (12). 4 The Bridge (24). 5 Lights Out (36). 6 The Safe Zone (48). 7 Eli (60). 8 The Voice (72). They hunt by sound. Eli is Mara's brother across the river. The twist: Mara becomes the voice on the radio.

## Kit
- `kit/people.js`: LOOK (mara, hale, bed6, z1-z4), POSE (stand fear reach bend limp grab sit), `actor(look).at(x,y,z,[dx,dz],pose,cam)`, `walk(phase, pose, size)`, `mixP(a,b,k)`, `portrait(look).at(x,y,z,{eye,open,worry,lx,br,wet},cam)`. New person = one line in LOOK.
- `kit/sets.js`: `ward street bath hall city`. Each returns handles (lamp, home, car, tub, sink, pot, radio, handle, lock, door, power, sirens, fire, flash).
- `kit/film.js`: shots are data `{set, a, b, k: [[0..1, x, y, z, azimuth, elevation, distance], ...]}` plus `act`. Also captions, dialogue box, cards, clock, fades.
- `kit/sound_kit.py`: all instruments and effects, voice ducking, mix to -14 LUFS.
- `kit/render.cjs`: `SCALE=.4 node ../kit/render.cjs . out/t mid` draws one small frame per shot in seconds.

## Steps for an episode
1. `cp` from ep1: dub.py script.py timeline.py guess.py index.html build.sh. Change the lines in script.py. Record with dub.py (about 2 min per part, never two at once).
2. `python3 guess.py` gives stand-in timing, so the shots can be built while the voice records.
3. Write film.js (shots) and sound.py (cues by word and shot name).
4. Small frames, fix, score (table below), then `bash build.sh`. After a fix, delete only the changed frames in out/f and run `bash build.sh keep`.

## Score, 90 of 100 needed, nothing under 80% of its points
Hook 15, story clear 15, voice 15, sound 15, camera 10, animation 10, picture 10, captions 5, ending 5.

## Learned in episode 1
- Lamp glows and monitors burn out fast: keep `glow` under .4 opacity close to the camera.
- Close-up faces need the long body (default), or the picture shows a cut chest.
- Whisper writes "11" and "2.14": put the wanted words in FIX in timeline.py.

## From episode 2 on (the user's wishes after episode 1)
- Wide and medium shots with a moving camera; close-ups are rare. Characters and their surroundings must both be clear.
- `kit/people.js` draws people at 104x122 pixels (1.73 m), with back views, hands, faces and real knees. `walk(metres / STRIDE)` keeps feet from sliding. `p.phone` puts a phone in the near hand.
- `kit/world.js` has the wide places: `block()` (Mara's house you can look into, lawn, street; `outside(1)` puts the roof on), `metro()` (city, `ring(t, share, dead)`), `bridge()` (jammed bridge, use it again in episode 4), `car(colour, {on, door})`.
- Effects are 3.5% quieter: `FX` in `kit/sound_kit.py`.
- `guess.py` makes a stand-in timeline, so pictures can be built while the voices record. `PAGE=try.html` renders a test page; `kit/shot.cjs` takes a picture of one page.
- A line that breaks off mid-sentence: record the whole sentence and cut it, or the voice model babbles.

## Score the pictures before the final render (Episode 3 onwards)
1. `kit/review.sh epN` makes three sheets (two stills per shot). Look at them yourself first and fix blocked, cropped or repeated views.
2. Three fresh reviewers score them with `kit/REVIEW.md`; use the average. One reviewer alone varies by about 3 points either way: the same Episode 1 sheets got 45 to 50.
3. Target 54/60. Don't repeat a round without changing the pictures, and report the average as it is.

What reviewers kept asking for:
- Story order beats a scary picture: nothing may appear before the script brings it in.
- Second 1: a face that moves (turns, lunges), not one that only stares.
- Each window or room angle once. Swap repeats for a close-up, a view from outside or an over-shoulder shot.
- Faces behind glass need dark, clear glass (`win` in kit/world.js), not a pale tint.
- Keep people whole in the frame, crowds close enough to see faces, phones hand-sized.
