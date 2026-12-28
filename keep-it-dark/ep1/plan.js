// EPISODE 1: THE MAP. Metres; the road runs along z, houses stand at x = +-15. Everything that moves is planned here before any camera.
// Every night it uses its own old footprints. Tonight a lamp burns in the ochre house, so it leaves its path for the first time.
import { lp, ss, V } from '../kit/ink.js';
export const RUIN_AT = { x: -15, z: -22 }, GATE = -23.6, TR = { x: 6.7, z: -12 }, MAN = { x: 6.9, z: -18.6 }, NEW = { x: 11, z: -13, floor: 3.3 }, H = Math.PI / 2, PER = 3.64;
const st = (f, t, x, z, yaw, o = {}) => ({ f, t, x, z, yaw, ...o }), FX = [2.4, -4.9, -1.2], FZ = [-45.5, -45.5, -57], FY = [.35, -.35, 0], FT = [.8, 1.75, 2.7];
// the nightly walk: cycle n moves every foot 12 m along the road
export const nightly = (n0, n1, dt = 0) => { const S = []; for (let n = n0; n < n1; n++) for (const f of [0, 1, 2]) S.push(st(f, FT[f] + n * PER + dt, FX[f], FZ[f] + 12 * (n + 1), FY[f])); return S; };
export const nbody = (n0, n1, dt = 0) => { const B = []; for (let n = n0; n < n1; n++) B.push([.9 + n * PER + dt, -1.2, 23.3, -47 + 12 * n, 0, .1], [2.8 + n * PER + dt, -1.2, 23.3, -39.5 + 12 * n, 0, .1]); return B; };
export const NIGHT = { start: [0, 1, 2].map((f) => [FX[f], FZ[f] - 48, FY[f]]), steps: nightly(-4, 9), body: nbody(-4, 9) };
export const OLD = nightly(-5, 5, -9000);      // sixty nights of the same steps: always in the snow
// night 61, seconds from 12:14 am
export const SMASH = 10.2, GRAB = 11.05, CRUSH = 14.6, TOUCH = 21.6, LIFT = 26.4;
export const EVENT = { start: [0, 1, 2].map((f) => [FX[f], FZ[f] - 48, FY[f]]), steps: [...nightly(-4, 1), st(0, 4.4, 2.4, -21.5, .35), st(1, 5.35, -4.1, -29.6, -1.2), st(2, 6.3, 4.6, -31, 0), st(0, 7.25, -4.4, -14.4, -1.2), st(2, 8.2, 3.6, -22, -H),
  st(1, CRUSH, -12.6, -21.6, -.2, { lift: 14, dur: 1.25, crush: 1 }), st(2, 15.6, -.6, -23.5, 0), st(0, 17.0, 1.7, -8.8, .3, { lift: 4.2 }), st(1, 18.0, -4.0, -13.2, -.35, { lift: 9, dur: 1 }),
  st(2, 28.4, -1.4, -12.5, 0), st(0, 29.35, 2.4, 2.5, .35), st(1, 30.3, -4.9, 2.5, -.35), st(2, 31.25, -1.2, 3, 0), ...nightly(5, 12, 13.84)],
  body: [...nbody(-4, 1), [4.5, -1.2, 23, -33, -.1, .12], [6.3, -1.4, 22, -26.5, -.7, .14], [8.3, -2.4, 19.5, -22, -H, .16], [9.5, -4.5, 9.9, -22, -H, .2], [11.5, -4.4, 10.1, -22, -H, .2], [12.9, -2.4, 19, -22, -1.1, .12], [13.7, -3, 22.6, -21.5, -.4, .1], [14.8, -4.6, 22.4, -20, -.1, .1], [15.8, -4, 22.4, -18.6, 0, .12], [17.1, -2.6, 22.4, -17.5, .1, .12], [18.3, -1.6, 22, -16.6, .3, .14], [20.6, -1, 10.4, -17, .75, .22], [26.6, -1, 10.6, -17, .75, .2], [27.4, -1, 16, -16.2, .7, .16], [28.3, -.9, 22.4, -13.6, .45, .12], [29.4, -1.3, 23, -8, 0, .1], [30.8, -1.2, 23.3, -2, 0, .1], ...nbody(5, 12, 13.84).slice(0)] };
// night 62: it straddles the ruin and folds down where the house stood
export const FOLD = { feet: [[-4.1, -29.6, 0, 2.4], [-4.4, -14.4, 0, .75], [-21.9, -30, 0, -H]], hi: [-11, 16.5, -22], lo: [-12.0, 8.1, -22], T: 3.6 };
// Nell and Pip: their run from the door, through the gate, to the truck (story seconds). [t, x, z]
export const RUN = [[-7.6, -10.4, -23.6], [-6.8, -8.2, -23.6], [-3.7, 4.7, -12.9]];
