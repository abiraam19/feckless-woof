# The First 72 Hours: series guide
Read this page first in every new episode. It is enough to build one; open kit files only to add something.

## Fixed decisions
- 2.5D pixel art, 1080 x 1920, 30 fps, about 70 s, 25 to 32 shots. Voice 2 narrates, voice 5 is the radio (filtered in timeline.py).
- Serious and plain. Gore stays off screen. Mara always wears the red scarf, the one bright colour. Cold blue outside, warm lamps inside.
- Real silences around the big moments. Music never stops by accident: it rings out at the end.
- Every episode ends on the clock (72:00:00 counting down), one question for the comments and "NEXT: ...".
- Text stays inside x 100-980, y 220-1520.

- HARD RULE from the user: continuity. A place, object, person or story fact that was shown before looks and is the same in every later episode; only time of day, weather and damage change. Before drawing it, look at the earlier frames (`node kit/render.cjs ep2 out 14,20`) and reuse the kit object.

## Continuity facts
- The bridge (Eli's call, ep 2): red towers, cables and railings, four lanes, hundreds of dead, damaged cars, the dead standing between them. Never empty. It is at the end of Mara's street, x = -74 in `block()` (`farBridge`), full size in `bridge()`; both take `weather('sunset' | 'night' | ...)`.
- The street runs along x: bridge at -x, jam from x = -20 on, Mara's house at 0 (front to -z), the MARKET at x = +45. The bridge and the market are never in the same view.
- Mara has not been to the bridge before episode 4. From episode 3 on she is barefoot (her shoes stand by her door), red scarf, one can of peaches. Mr. Hale: striped blue pyjamas, white hair.
- Mara's block has few parked cars; hour 14 is sunset, hour 15 is night.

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
2. One reviewer scores them with `kit/REVIEW.md` (the user's wish from episode 3 on: one only). One reviewer alone varies by about 3 points either way: the same Episode 1 sheets got 45 to 50.
3. Target 54/60. Don't repeat a round without changing the pictures, and report the average as it is.

## New in episode 3
- `kit/look.sh ep3 .75` (or seconds `"1.5,3"`): quick stills of every shot in about 15 s. Check .15, .5 and .9 before the review.
- `block().weather('rain'|'fog'|'sunset'|'night', {t, d, at, lamp})`, `store()`, `jam(scene, list)` (hundreds of wrecks in few draw calls), actor option `fine: 2..3` for close-ups with the whole body in frame.
- Final render on the user's cloud machine: `ep3/build.sh`; GitHub machines were slower.

What reviewers kept asking for:
- Story order beats a scary picture: nothing may appear before the script brings it in.
- Second 1: a face that moves (turns, lunges), not one that only stares.
- Each window or room angle once. Swap repeats for a close-up, a view from outside or an over-shoulder shot.
- Faces behind glass need dark, clear glass (`win` in kit/world.js), not a pale tint.
- Keep people whole in the frame, crowds close enough to see faces, phones hand-sized.

## Episode 4 additions (kit)
- `bridge().weather('storm'|'night', {t, d, at, rain:0..1.6, fl:lightning, city:0..1 (block by block), radio:(i,z)=>0..1 (car radios), pack:[x,y,z], lit:[x,y,z], lk (phone light), hide:(x,z)=>bool, nodoor})`; `block().weather('storm')` is the rainy night street.
- In `ep4/film.js`: `clear(shot)` removes the cars between camera and people; `crowd(turn)` heads snap round; `chase()` climbs over cars, over the rail and down with splashes.
- Work with stand-in timing (`ep4/guess.py`) while the voices record; `ep4/go.sh` waits for the last voice and renders.
### Continuity facts after Episode 4
Hour 24, clock 48:00:00, 2:14 AM, rain has stopped. Mara is halfway over the bridge, barefoot, still has the can of peaches. Eli's phone is in the river; his orange backpack lies on the bridge beside her. He led the dead onto the bridge; where he is now is unknown. The bridge's dead went over the rail; the wrecks stay. Mr. Hale does not follow sound: he looks at her, and took one step. The whole city across the river is dark.

## Season 1, current plan (replaces older notes about Episodes 5 to 8)
The dead are healing, one ability at a time: eyes (Ep 5), hands (Ep 6), legs (Ep 7), mind (Ep 8). Each new ability gets a logical reason in the narration.
- Ep 5 Lights Out: hour 24 to 36. Ep 6 The Safe Zone: hour 36 to 48. Ep 7 Eli: hour 48 to 60, flooded tunnel, Eli locks the gate from the wrong side, his voice stops, then three soft knocks. Ep 8 The Last Train: hour 60 to 72, the station, Mr. Hale's bite hits the can of peaches, the train at 00:00:00, the notebook in Mara's own handwriting, something lands on the roof.
- The radio voice is Mara's own. It stays unexplained until season 2 (a train that never stops).

## Episode 5 and 6 additions (kit)
- `world.js` `avenue()`: bridge end (z 0) to the stadium (z -146). `ROOF` = Mara's roof, `STAD` = the stadium and Eli's place on its rim.
- `stadium.js` `stadium()`: origin is the centre spot, +z south. South gate with one door and one lever, three rules on the wall, sleepers (`asleep(0..1)`), pile of shoes, walkie-talkie, north tunnel. `weather('day'|'night', {out: 1})` hides the stands for cameras outside the gate.
- `stadium.js` `under()`: tunnel, concourse, square stairwell (`stairAt(flight)` gives place, height and direction), EXIT door with feet, corridor, shutter, subway hall. One coordinate system with the field.
- `people.js`: poses `prone`, `squat`, `up`, `hug`; options `clear` (healed eyes), `band` (Eli's bandaged bite). `eye.js`: the giant pixel eye.
- `ep6/MAP.md` is the model for the floor plan to write before building.
- Memory: the voice model and four render browsers do not fit together. Record first, then render.

### Continuity facts after Episode 6
- Mara: red scarf, orange pack with the can of peaches, badge, barefoot since episode 3. Eli: olive hoodie, jeans, barefoot, the flashlight, a bite on his LEFT forearm under a torn sleeve and bandage, one day old when the clock says 24:00:00.
- Signal from their childhood: three flashes, three knocks = "I'm here".
- Mr. Hale: white hair, blue striped pajamas, brown slippers. He is always the first through a door and can now turn handles.
- They are in the subway hall under the stadium, 14.4 m down. The shutter to the corridor is closed, the dead are behind it and its handle is moving.

## Episode 7 kit and continuity (for Episode 8, "The Last Train")
- `kit/subway.js`: one straight line north from the STADIUM platform (z -96) to the pump room (z -484). `sb.light(t, cam, {...})` takes `torch/aim/ti/ng, key, red, tube, dr [0 shut..1 open], gate, wheel, bolt, day, phone, rings, cut 'e'|1, murk, norib, noflo, slip`. `fy(z)` = height of the track bed, `CAR(i)` = ends of train car i. Side cameras stand east (azimuth 90): north is screen right.
- The dead now RUN: `sprint(d)` in ep7/film.js (2.2 m per stride). Before 1:10 PM they drag: `drag(d)`.
- After Episode 7 (hour 60, 2:14 PM): Mara is ALONE in the pump room north of the flood gate, barefoot, red scarf, badge, orange pack with the peaches still CLOSED, and she has the FLASHLIGHT. A ladder with grey daylight leads up. "Central" is the last station.
- Eli is behind the locked gate (wheel on the SOUTH side, his side). At 2:14 PM he stopped answering and his eyes opened grey. Then three knocks, the "I'm here" signal. Nothing explains them yet: the mind heals last (Episode 8).
- Mr. Hale lost ONE slipper in the second car of the dead train. From now on: one slipper, one bare foot. He is on Eli's side of the gate.
- The emergency phone lit up green though it is dead. The voice cried. Mara still does not know whose voice it is.
- Pauses matter: 4 s of silence at 1:10 PM and about 3 s before the knocks.
- Sound check: the "voice minus bed" number of a line counts its pauses too. Check a low number word by word before turning effects down.

## Episode 8 kit and continuity (end of season 1, for season 2)
- kit/station.js: Central Station (hall, gallery, stairs, clock, tunnel) and the train. `station().light(t, cam, {train: noseZ})` shows the train in the station, `{go: metres}` hides the station and shows the red-smoke city rolling past. Cut a wall away with `cut: 'e' | 'w' | 'r'`.
- Train number 72, green with a brass stripe, amber lamps. From the nose: cab (levers, empty seat), radio room (old radio, microphone, notebook, red ON AIR lamp), then three cars with red seats. It drives north, which is screen right seen from the east. Never put a camera west of a runner.
- people.js items: 'can' (closed), 'bit' (open can with tooth marks), 'case', 'watch'. Notebook font: Caveat 700.
- After Episode 8 (hour 72): Mara is alone inside the train, barefoot, red scarf, orange pack, the dented peach can opened and eaten. The notebook holds every line the radio voice ever said, in her own handwriting, signed Mara; the last page reads "He's on the roof."
- Mr. Hale (blue striped pyjamas, one slipper) spoke one word, "Mara", then fell off on the west side of the track. He is still on his feet.
- Eli, half healed, grey eyes, bandaged arm, olive hoodie, knocked three times on the station pillar and crouches on the train roof. "Is it still Eli?" stays open. Why the voice is Mara's stays unexplained until season 2.
- The countdown reached 00:00:00 and now counts UP.
