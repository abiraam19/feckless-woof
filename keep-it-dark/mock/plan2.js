// MOTION TEST 2: the plan. Everything that happens on the map, before any camera. Times are story seconds, places are metres (road runs along z, houses stand at x = +-15).
// The lamp in the ochre house burns -> it stops there, takes the lamp through the window, walks out over the house, passes the car, leaves along the road.
export const CAR = { x: 5.2, z: -.9, ry: .2 }, HOUSE = { x: -15, z: -22 }, F1 = (x, z) => [x, z, -.35], F0 = (x, z) => [x, z, .35], F2 = (x, z) => [x, z, 0];
const st = (f, t, [x, z, yaw], o = {}) => ({ f, t, x, z, yaw, ...o }), H = -Math.PI / 2;
export const SMASH = 10.2, GRAB = 11.05, CRUSH = 14.6, start = [F0(4.2, -45.5), F1(-4.4, -45.5), F2(-.2, -57)];
export const steps = [
  st(0, .8, F0(4.2, -33.5)), st(1, 1.75, F1(-4.4, -33.5)), st(2, 2.7, F2(-.2, -45)),
  st(0, 4.4, F0(2.4, -21.5)), st(1, 5.35, [-4.1, -29.6, -1.2]), st(2, 6.3, F2(4.6, -31)),
  st(0, 7.25, [-4.4, -14.4, -1.2]), st(2, 8.2, [3.6, -22, H]),
  st(1, CRUSH, [-12.6, -21.6, -.2], { lift: 14, dur: 1.25, crush: 1 }), st(2, 15.6, F2(-.6, -23.5)),
  st(0, 17.0, F0(1.3, -6.6), { lift: 4.2 }), st(1, 18.0, F1(-4.8, -7.4), { lift: 9, dur: 1.0 }), st(2, 19.0, F2(-1.8, -14))];
export const body = [[-1, 0, 23.3, -51.5, 0, .1], [.9, 0, 23.3, -47, 0, .1], [2.8, -.1, 23.3, -39.5, 0, .1], [4.5, -.3, 23, -33, -.1, .12], [6.3, -1.2, 22, -26.5, -.7, .14], [8.3, -2.4, 19.5, -22, H, .16], [9.5, -4.5, 9.9, -22, H, .2], [11.5, -4.4, 10.1, -22, H, .2], [12.9, -2.4, 19, -22, -1.1, .12], [13.7, -3, 22.6, -21.5, -.4, .1], [14.8, -4.6, 22.4, -20, -.1, .1], [15.8, -4, 22.4, -18, 0, .12], [17.1, -2.6, 22.6, -13, 0, .12], [18.1, -2.2, 22.8, -10, 0, .1], [19.3, -2, 23.2, -4.5, 0, .1]];
for (let c = 1; c < 10; c++) { const t = 20.6 + 3.64 * (c - 1); steps.push(st(0, t, F0(1.5, -6.6 + 12.4 * c), { lift: 5 }), st(1, t + .95, F1(-4.8, -7.4 + 12.4 * c)), st(2, t + 1.9, F2(-1.8, -14 + 12.4 * c))); body.push([t + .1, -2, 23.2, -4.5 + 12.4 * (c - .66), 0, .1], [t + 2, -2, 23.2, -4.5 + 12.4 * c, 0, .1]); }
// where it walked before the film begins: the snow remembers that too
export const before = [...start.map(([x, z, yaw], f) => st(f, -9, [x, z, yaw])), st(0, -9, F0(4.2, -57.5)), st(1, -9, F1(-4.4, -57.5))];
export const SHOTS = [['street', 0, 6.0], ['room', 6.0, 11.7], ['house', 11.7, 16.2], ['car', 16.2, 20.2], ['after', 20.2, 25.6]], AFTER = 26;      // the last shot is 26 s later
export const story = (t) => t < 20.2 ? t : t + AFTER;
