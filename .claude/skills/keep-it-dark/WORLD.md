# The rules of the world (checked by the computer before every render)
1. **Map first.** Every scene starts as a plan file (`mock/plan2.js`): houses, porches, fence, poles, wires, trees, cars, people, the machine's path and every single footstep, in metres. `window.map()` draws it.
2. **Size.** The Lamplighter is 27 m tall. A foot is about 7 m across, a step up to 13 m, the road 16 m wide. It fits in the road; it does not fit between houses.
3. **It cannot pass through anything.** What it touches must either stop it or break: 
   - fence, bushes, porch: trodden flat. Window: glass, frame and the wall around it break. Wooden house: collapses under one step. Car: flattened. Wires: snap. Pole or tree: breaks off.
   - Rock, the dam wall, the ground: stop it. Thin ice: breaks under it.
4. **What breaks stays broken**, in every later shot, scene and episode. Debris stays where it fell.
5. **Every step leaves a print** 0.4 m deep, at the spot where the foot landed, and it stays. Only new snowfall in the story may soften it. People leave prints too.
6. **People and things keep their place** between shots. Nobody jumps to a new spot without walking there.
7. **Sound comes from the same map**: loudness, dullness, echo and side of every thud and of the hum follow the real distance to the camera.
8. **The check** (`window.check()`) tests every bone of the machine in every frame against everything solid. The film is only rendered when it says CLEAN.
