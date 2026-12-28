---
name: keep-it-dark
description: Makes fully animated, inked storybook survival films (9:16, 1080x1920) in the look of the KEEP IT DARK series - thick wobbly ink lines, painted snow nights, white round-headed people, cold blue against lamp orange, and one giant rusty three-legged machine with a lamp for an eye. Everything is a real 3D scene drawn as an ink-and-wash picture, so the machine, the people and the places stay identical in every shot while the camera moves freely. Use when the user runs /keep-it-dark, asks for a KEEP IT DARK episode, or wants an illustrated storybook survival, giant machine or snow-night horror animation.
---

# /keep-it-dark

Stories told like a painted picture book, but moving. The scene is 3D (three.js); a drawing step turns it into ink and paint. One model per person, machine and place: never build a second version.

## First use
`KIT` is this skill's folder. Needs Node with Playwright and Chromium, ffmpeg, and Python with numpy, scipy and soundfile.
```bash
KIT="<this skill's folder>"; mkdir -p my-film/kit my-film/ep1 && cp -r "$KIT"/kit/. my-film/kit/ && cp "$KIT"/example/{index.html,motion.html,motion2.html,mock.js,motion.js,motion2.js,plan2.js,sound.py,sound2.py,script.py} my-film/ep1/
cd my-film && npm install three@0.180 && export THREE_DIR="$PWD/node_modules/three"
PAGE=index.html SCALE=.5 node kit/render.cjs ep1 ep1/out/look "0-6"                  # six example pictures
PAGE=motion.html SCALE=.4 node kit/render.cjs ep1 ep1/out/look "1,6.3,9.6,11"       # moments of the example film, in seconds
PAGE=motion.html node kit/render.cjs ep1 ep1/out/f 0-152 &                          # the full film: three parts side by side
PAGE=motion.html node kit/render.cjs ep1 ep1/out/f 152-304 & PAGE=motion.html node kit/render.cjs ep1 ep1/out/f 304-456 & wait
python3 ep1/sound.py                                                                  # writes ep1/out/mix.wav
ffmpeg -framerate 30 -i ep1/out/f/%05d.jpg -i ep1/out/mix.wav -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart ep1/out/film.mp4
```
A complete two-minute episode is in `episode/` ("One Lamp", 32 shots). Copy it next to `kit` as its own folder and look at it with `bash sheet.sh` (two pictures of every shot) or `bash sheet.sh open light fold` (only these shots); `film.sh` renders everything in chunks, `sound.py` mixes it (needs the recorded lines in `dub/<id>.wav` with word times in `dub/<id>.json`), `python3 join.py out/film.mp4` puts picture and sound together, and `patch.sh open light` renders only those shots again. Start a new episode from a copy of this folder.

The small example's `sound.py` places two voice lines, `dub/a.wav` and `dub/b.wav` (texts in `script.py`). Record your own or delete the two `voice(...)` lines. Without a graphics card a 1080p frame takes one to three seconds.

## The parts
| File | What it gives |
|---|---|
| `kit/ink.js` | `stage(canvas, scale).draw(scene, {t, ex, vig, bloom, hat, fade, sat, dark})`: the ink-and-paint picture. Painted textures `T.metal/siding/wood/snow/paper/brick/cloth/knit`, `sky`, `snowfall`, `beam`, `glow` |
| `kit/machine.js` | The Lamplighter. `machine().pose({at, yaw, pitch, roll, feet, look, open, on, warm, lure, arms, snow, beam})`, `.stand(x, z, yaw)`, `.gait(t, {period, stride, yaw, at})`, `.eyeAt` |
| `kit/people.js` | `person('nell' \| 'pip')`, `.pose({at, yaw, hip, spine, head, hands, feet, face, blink, look})`, `.walk(phase, run)`, `.hand(i)`; designs in `CAST`; `torch()` |
| `kit/world.js` | `ruin` (a house of loose pieces with an upstairs bedroom and a kitchen below, `.room(a, b, e)` and `.low(a, b, e)` give places in them: `.hand()` breaks the window and wall, `.foot()` crushes it), `fenceRun`, `snowRoad` (keeps every footprint), `walker` (planned footsteps), `clouds`, `solids` + `audit` (the collision check) |
| `kit/town.js` | `house`, `pine`, `car`, `truck` (high enough to lie under), `ground`, `fence`, `pole`, `wire`, `bedroom` (always the same room), `street` (always the same street, plan in `STREET`) |
| `kit/sound.py` | Steps, groans, servos, wind, heart, drone, riser, horn, bells, voice, true silences and the final loudness (-14 LUFS) |

Units are metres, y is up, people and machine look towards +z. Everything depends on `t` only, so any frame can be drawn alone.

## The look
- **Ink:** every outline is drawn, thick and slightly uneven, and boils at 8 drawings a second. Never leave it out; thin far lines are handled by `fade`.
- **Colour:** night is blue (`#0a1630` to `#34486a`), snow is light blue and never pure white. Orange means fire, lamps, home. The machine's light is **orange-yellow (`#ffb648`), never white**, and it never washes a picture out: a red coat stays red and a blue truck stays blue in the beam. The drawing step keeps the hue of bright colours; if something still turns pale or yellow, lower the light (`beam.i`, or the point light near the people), not the colour of the thing. Coats are the only strong colours: red for Nell, teal for Pip.
- **Faces:** round white head, two black ovals, two brows, one mouth. No nose, no shine in the eyes. Fear is brows up in the middle plus an open mouth.
- **Light tells the story:** one strong source per shot (beam, torch, candle), soft blue fill, dark edges. Keep `ex` near 1.25; if the machine turns grey, lower `halo`.
- **Tall pictures:** put the machine in the top half and people in the lower third above y 1500. Show whole bodies. A frame 1080 wide sees very little sideways: move the camera back before you widen the lens.

## The machine never changes
About 27 m tall, three legs, each with thigh, shin and four-toed foot; a shell of riveted plates with one plate missing on its left; one round lens; two dead small eyes; two thin arms with five fingers; seven stolen lamps on wires under its belly. Change its pose, never its parts.
- Walk: three steps, then a pause. Each landing shakes the camera, throws snow and has its own boom.
- Curious: slow lens, slightly tilted head. Found you: head turns in 0.4 s, overshoots, the iris closes to a star and opens.
- The lure: folded in the trees, snow on its back, lens warm yellow, its lamps lit like windows.

## The machine's sound comes from the picture
Never place a footstep by ear. The page reports every landing with its real distance and side (`window.CUE.STEPS`, `BODY`), the renderer saves them in `out/shots-<page>.json`, and `sound.py` reads that file.
- `step(m, t, d, pan)`: a 21 to 37 Hz boom through the ground at once, the crunch through the air a little later. Far away: quieter, duller, more echo. Under 46 m plates ring, snow rains down and glass shivers.
- `joints()` whine before a foot lands, `motor()` is the hum (one steady 55 Hz tone with overtones at 110, 164.5, 220, 440.5 and 882.5 Hz) following the distance of the body, `crash()` breaks a window, a wall or a whole house, `call()` is its voice (138, 184 and 275 Hz over a growl), with `drop` for another machine answering.
- Rhythm: three beats 0.95 s apart, then a pause of 1.7 s. When it runs, a beat every 0.46 s (`run=1`).
- When the camera cuts, the distance is measured from the new camera, so the sound always fits the shot.

## Map first, always
Read `WORLD.md` (the rules of the world) before planning any scene. Then:
1. Write the plan file (`example/plan2.js`): every footstep, the body path, what breaks and when, in metres on the street plan. The machine only does what stands in the plan.
2. Draw the map and run the check: `PAGE=motion2.html SCALE=.3 EVAL=check,map node kit/render.cjs ep1 ep1/out/map`. It prints every spot where a part of the machine is inside something solid, with time and place.
3. Correct the plan until it says `CLEAN`. Never render a film before that, and never widen a tolerance to get there: move the foot, or let the thing break.
4. Damage and footprints depend on story time only, so every later shot, and every later episode that loads the same plan, shows them.

## People are the story
- Half of an episode is life without the machine: food, games, a joke, a question nobody answers, whispers in the dark. The fear grows because the machine comes at the same minute every night (12:14 AM) and people count its beats.
- People who hide must be truly hidden: flat under the truck, inside a cellar, behind a wall. The machine sees everything that is only beside something.
- People leave footprints too (`prints`), and they stay.

## Making an episode
1. Script first. Two minutes is about 270 words. One rule, one mistake, one consequence, one open question. Get it approved.
2. Draw a plan of the place: where the camera, people and machine stand and move. Write it down and keep to it.
3. Draw one test picture per shot at half size and look at every one. Check: whole bodies, faces readable, no cut objects, same props as the shot before, light from the right side.
4. Animate. Give every shot a cause: people react before or after a sound, never by chance. Hands must touch what they hold: take the target from `.hand(i)`.
5. Sound: leave real silence before the biggest moment. Voice always clear on top.
6. Watch the finished film as frames twice: once for story, once for continuity.
