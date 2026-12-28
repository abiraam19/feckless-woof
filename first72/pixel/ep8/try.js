import * as THREE from 'three';
import * as CN from '../kit/station.js';
import { film } from '../kit/film.js';
const cn = CN.station(), S = [], T = [
 [[-6, 4, 0, 90, 6, 30], { night: 0, hour: 15.23 }], [[-6, 4, 0, 20, 8, 30], { night: 0 }], [[-13, 8.5, 0, 90, 0, 9], { night: 1, hour: 26.217 }], [[-4, 2, 5, 180, 8, 26], { night: 1, hatch: 1, doors: 1 }], [[-6, 2, -10, 60, 25, 22], { night: 1, doors: 1 }], [[0, 1.2, 10, 160, 5, 18], { night: 1, train: 4, spin: 1 }], [[-1, 1.5, 0, 15, 8, 14], { night: 1, train: -6 }],
 [[1.9, 1.2, 14, 180, 3, 8], { night: 1, go: 3, train: 0, warm: [1.9, 1.9, 14, 9] }], [[1.9, 1.2, 1.6, 0, 6, 3.6], { go: 5, train: 0, warm: [1.9, 1.9, 3, 4] }], [[2.7, 1.2, 6, 270, 10, 3.6], { go: 5, train: 0, cut: 'w', red: [2.4, 1.9, 6, 7], warm: [2, 1.9, 6.5, 3] }], [[2.89, .9, 6.38, 270, 66, .9], { go: 5, train: 0, cut: 'wr', page: [0, 1], warm: [2.2, 1.9, 6.4, 3] }], [[2.89, .9, 6.38, 270, 66, .9], { go: 5, train: 0, cut: 'wr', page: [3, 4], warm: [2.2, 1.9, 6.4, 3] }], [[1.9, 2, 10, 60, 10, 30], { go: 9, train: 0, key: [-4, 6, 6, 20] }], [[1.9, 1.1, 20.7, 90, 3, 6], { night: 1, train: -20, cut: 'e', warm: [2, 1.9, .7, 8] }]];
T.forEach(([k, o], i) => S.push({ id: 's' + i, set: 'cn', a: i, b: i + 1, k: [[0, ...k]], tilt: [.5, .46, 2], aper: .6, bloom: .32, vig: .36, exp: 1.45, con: .15, act: (t, lt, cam) => cn.light(t, cam, { at: k.slice(0, 3), ...o }) }));
film({ sets: { cn }, shots: S, dur: T.length, scale: +(new URLSearchParams(location.search).get('scale') || 1), overlay() { } });
