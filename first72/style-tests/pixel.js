// THE FIRST 72 in 2.5D pixel art: two sets. Own people, own places; pixel tools in lib/
import * as THREE from 'three';
import { PX, ramp, hex, h2, fbm, texOf, billboard, blob, glow, ground, cobbles } from './lib/px.js';
import { mat, mesh, box, mats, house } from './lib/kit.js';
import { rain } from './lib/fx.js';
import { makePost } from './lib/post_ts.js';
const W = 1080, H = 1920, S = 1 / 30, R = (...c) => ramp(c, .22);
const PAL = { teal: R('#123a40', '#1f5a60', '#2f7f84', '#4fa5a4'), red: R('#7a0f12', '#b81c1c', '#e8352b', '#ff6a50'), hair: R('#1b1014', '#33201f', '#52342c', '#74503f'), skin: R('#a86a52', '#d4957a', '#f0c2a0', '#ffe0c6'), dead: R('#43583f', '#67835a', '#8ca878', '#b7cc9c'), grey: R('#5c5a60', '#8d8a90', '#b9b6bb', '#dedce0'), gown: R('#5d7886', '#86a5b2', '#b0cbd4', '#dcecef'), pj: R('#34436a', '#5067a0', '#7c95cc', '#b4c6ea'), shoe: R('#5a5450', '#a49c94', '#e8e2d8'), slip: R('#3a1c18', '#6a342a', '#8f4c3c') };
const INK = hex('#170d16');
// a person, 3/4 view facing right, 34x52 pixels
function person(o) {
  const P = new PX(40, 54), b = o.sit ? 13 : 0, sk = o.dead ? PAL.dead : PAL.skin, top = PAL[o.top], hx = 18 + (o.lean || 0), hy = 12 + b, ty = 20 + b, bot = 36 + b;
  if (!o.sit) for (const [lx, k] of o.legs || [[14, .35], [19, .75]]) { for (let y = 35; y < 50; y++) for (let x = lx; x < lx + 4; x++) P.set(x, y, PAL[o.pants || o.top]((x === lx ? .85 : .45) * k + .12 - (o.stripe && x % 3 === 0 ? .25 : 0), x, y)); P.rect(lx, 50, 6, 2, PAL[o.shoe || 'shoe'](k, 0, 0)); }
  P.poly([[12 + (o.lean || 0) * .6, ty], [23 + (o.lean || 0) * .6, ty], [24, bot], [12, bot]], (x, y) => top(.78 - (x - 12) / 13 * .45 - (y - ty) * .008 - (o.stripe && x % 3 === 0 ? .3 : 0) + (h2(x, y >> 2, 4) - .5) * .12, x, y));
  if (o.v) for (let i = 0; i < 4; i++) P.rect(19, ty + i, 4 - i, 1, sk(.55, 0, 0));
  if (o.tail) P.poly([[hx - 7, hy - 4], [hx - 4, hy - 4], [hx - 6, hy + 11], [hx - 10, hy + 9]], (x, y) => PAL.hair(.5 - (y - hy) * .02 + (x % 2) * .12, x, y));
  P.ellipse(hx - .5, hy - 1, 7, 7.2, (x, y, dx, dy) => PAL[o.hair](.65 - dx * .3 - dy * .3 + (h2(x, y >> 1, 9) - .5) * .2, x, y));
  P.ellipse(hx + 2, hy + 1.4, 5, 5.6, (x, y, dx, dy) => sk(.72 - dx * .12 - dy * .28 + (dx > .6 ? -.18 : 0), x, y));
  for (let x = hx - 3; x <= hx + 6; x++) for (let y = hy - 5; y < hy - 2 + (o.tail && x < hx + 1 ? 1 : 0); y++) P.set(x, y, PAL[o.hair](.55 + (x - hx) * .04, x, y));
  P.rect(hx - 4, hy - 2, 2, 5, PAL[o.hair](.35, 0, 0)); P.rect(hx - 2, hy + 1, 2, 2, sk(.4, 0, 0));
  const ey = hy + 1;
  if (o.dead) { for (const x of [hx + 1, hx + 5]) { P.rect(x - 1, ey - 1, 3, 3, hex('#39343f')); P.rect(x, ey, 1, 1, hex('#f4fbff')); } P.rect(hx + 1, hy + 5, 4, o.gape ? 2 : 1, hex('#2a1418')); }
  else { for (const x of [hx + 1, hx + 5]) { P.rect(x, ey - 1, 1, 3, INK); P.rect(x - 1, ey - 3, 2, 1, PAL.hair(.2, 0, 0)); } P.rect(hx + 3, hy + 5, 2, o.gape ? 2 : 1, hex('#8a3a34')); }
  P.set(hx + 7, hy + 2, sk(.8, 0, 0)); P.rect(hx - 1, hy + 6, 5, 2, sk(.35, 0, 0));
  if (o.scarf) { P.rect(hx - 5, ty - 2, 11, 3, PAL.red(.55, 0, 0)); P.rect(hx - 5, ty - 2, 11, 1, PAL.red(.9, 0, 0)); P.poly([[hx + 1, ty], [hx + 5, ty], [hx + 5, ty + 11], [hx + 2, ty + 11]], (x, y) => PAL.red(.75 - (x - hx) * .08, x, y)); }
  const limb = (pts, k) => { for (let i = 0; i + 1 < pts.length; i++) for (const [dx, dy] of [[0, 0], [1, 0], [0, 1], [1, 1], [2, 1]]) P.line(pts[i][0] + dx, pts[i][1] + dy, pts[i + 1][0] + dx, pts[i + 1][1] + dy, top(k - dy * .2, 0, 0)); const e = pts[pts.length - 1]; P.rect(e[0], e[1], 3, 3, sk(.65, 0, 0)); };
  for (const [p, k] of o.arms) limb(p.map(([x, y]) => [x, y + b]), k);
  P.outline(.28); return P.done();
}
const sprite = (o, x, y, z, flip) => { const g = new THREE.Group(), m = billboard(texOf(person(o)), 40 * S, 54 * S, { ay: 2 / 54 }); m.scale.x = flip ? -1 : 1; g.add(m); g.position.set(x, y, z); if (!o.sit) { const s = blob(.45, .6); s.position.y = .015; g.add(s); } return g; };
const plain = (cols, seed, sc = .12, f) => { const P = new PX(96, 96), r = ramp(cols); P.fill((x, y) => r(f ? f(x, y) : .3 + fbm(x * sc, y * sc, seed) * .45, x, y)); return mat(P.done()); };
const lampAt = (sc, x, y, z, col, i, d, sh) => { const l = new THREE.PointLight(col, i, d, 1.6); l.position.set(x, y, z); if (sh) { l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.004; } sc.add(l); return l; };
const spotAt = (sc, p, q, col, i, a = .5) => { const l = new THREE.SpotLight(col, i, 24, a, .7, 1.2); l.position.set(...p); l.target.position.set(...q); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.003; sc.add(l, l.target); return l; };
const put = (s, m, x, y, z) => { m.position.set(x, y, z); s.add(m); return m; };
const flat = (P, w, h, em) => { const t = texOf(P.done()); return new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: t, color: new THREE.Color(em, em, em) })); };
const cone = (sc, x, y, z, r0, r1, h, col, a) => { const c = document.createElement('canvas'); c.width = c.height = 128; const g = c.getContext('2d'), d = g.createImageData(128, 128); for (let j = 0; j < 128; j++) for (let i = 0; i < 128; i++) { const v = j / 127, hw = (r0 + (r1 - r0) * v) / r1 * .5, u = Math.abs(i / 127 - .5) / hw, k = Math.max(0, 1 - u) ** 1.2 * (1 - v) ** .8; const q = (j * 128 + i) * 4; d.data[q] = d.data[q + 1] = d.data[q + 2] = 255; d.data[q + 3] = k * 255; } g.putImageData(d, 0, 0); const m = new THREE.Mesh(new THREE.PlaneGeometry(r1 * 2, h), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(c), color: col, transparent: true, opacity: a, blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); put(sc, m, x, y - h / 2, z); return m; };

const SETS = {
  ward() {
    const sc = new THREE.Scene(); sc.background = new THREE.Color('#05070d'); sc.fog = new THREE.FogExp2('#0d1a24', .012);
    const P = new PX(96, 96), a = ramp(['#1d3038', '#34525a', '#507276', '#78989a']); P.fill((x, y) => { const t = ((x / 16 | 0) + (y / 16 | 0)) % 2; return a((x % 16 === 0 || y % 16 === 0) ? .08 : .42 + t * .22 + (fbm(x * .2, y * .2, 3) - .5) * .3, x, y); }); const tile = mat(P.done());
    const wall = plain(['#16262c', '#2c4a50', '#4a6e70', '#7c9c98'], 5, .1, (x, y) => y > 62 && y < 66 ? .12 : (y < 62 ? .4 : .62) + (fbm(x * .12, y * .12, 5) - .5) * .35), white = plain(['#50666e', '#88a0a6', '#bccdd0', '#eaf4f4'], 7), metal = plain(['#28323a', '#4c5a64', '#7c8c96', '#b4c4cc'], 8), blank = plain(['#2c5058', '#447680', '#66a0a8', '#98ccd0'], 11, .2);
    put(sc, box(7.2, .3, 20, tile), 0, -.3, -2); put(sc, box(7.2, 3.6, .3, wall), 0, 0, -8.6); for (const s of [-1, 1]) put(sc, box(.3, 3.6, 20, wall), s * 3.35, 0, -2);
    // the double doors at the far end
    for (const s of [-1, 1]) { put(sc, box(.98, 2.5, .12, metal), s * .52, 0, -8.4); const w = new THREE.Mesh(new THREE.PlaneGeometry(.4, .7), new THREE.MeshBasicMaterial({ color: '#4f8494' })); put(sc, w, s * .52, 1.75, -8.32); }
    const ex = new PX(26, 10); ex.rect(0, 0, 26, 10, '#5a0a0a'); [[2, 'E'], [8, 'X'], [14, 'I'], [19, 'T']].forEach(([x, c]) => { const F = { E: ['1111', '1000', '1110', '1000', '1111'], X: ['1001', '0110', '0110', '0110', '1001'], I: ['0110', '0110', '0110', '0110', '0110'], T: ['1111', '0110', '0110', '0110', '0110'] }[c]; F.forEach((r, j) => [...r].forEach((q, i) => q === '1' && ex.set(x + i, 2 + j, '#ff8a70'))); }); put(sc, flat(ex, 1.1, .42, 2.2), 0, 2.95, -8.4); const eg = glow('#ff3020', 2.6, .7); put(sc, eg, 0, 2.95, -8.2); lampAt(sc, 0, 2.6, -7.6, '#ff4030', 5, 5);
    const bed = (x, z, s, full) => { const g = new THREE.Group(); put(g, box(2, .16, 1, metal), 0, .42, 0); put(g, box(1.96, .2, .94, white), 0, .56, 0); for (const i of [-1, 1]) for (const j of [-1, 1]) put(g, box(.07, .45, .07, metal), i * .92, 0, j * .44); put(g, box(.08, 1.15, 1, metal), s * 1, 0, 0); put(g, box(.08, .8, 1, metal), -s * 1, 0, 0); put(g, box(.42, .14, .7, white), s * .7, .76, 0); if (full) { put(g, box(1.15, .2, 1.0, blank), -s * .32, .66, 0); put(g, box(.95, .16, .42, blank), -s * .2, .84, 0); } g.position.set(x, 0, z); sc.add(g); return g; };
    const mon = (x, z, dead) => { put(sc, box(.07, 1.2, .07, metal), x, 0, z); put(sc, box(.66, .5, .2, metal), x, 1.15, z); const m = new PX(24, 16); m.rect(0, 0, 24, 16, '#04140e'); const c = dead ? '#ff4a38' : '#58ff9a'; for (let i = 1; i < 23; i++) m.set(i, dead ? 8 : [8, 8, 8, 3, 12, 8, 8, 8][i % 8], c); put(sc, flat(m, .54, .36, 2), x, 1.41, z + .11); const g = glow(c, 1.1, .5); put(sc, g, x, 1.4, z + .2); };
    const face = (x, z, s) => { const h = new PX(12, 10); h.ellipse(6, 5, 5, 4.4, (a, b, dx, dy) => (dx * s > .15 ? PAL.hair : PAL.skin)(.6 - dy * .3, a, b)); h.outline(); const m = new THREE.Mesh(new THREE.PlaneGeometry(.4, .33), new THREE.MeshLambertMaterial({ map: texOf(h.done()), alphaTest: .5 })); m.rotation.x = -.6; put(sc, m, x, 1.03, z + .06); };
    for (const z of [-6.4, -3.4, -.3, 2.9, 6]) for (const s of [-1, 1]) { const six = s === 1 && z === -.3; bed(s * 2.12, z, s, !six); if (!six) face(s * 2.78, z, s); mon(s * 2.8, z - .95, six); if (!six) { put(sc, box(.04, 1.7, .9, blank), s * 1.0, 9, z); } }
    put(sc, box(.8, .2, 1.02, blank), 1.5, .66, -.3); put(sc, box(.75, .14, .5, blank), 1.45, .82, -.3);
    // the man in bed six
    sc.add(sprite({ top: 'gown', hair: 'hair', dead: 1, sit: 1, gape: 1, lean: 1, arms: [[[[21, 23], [27, 26], [32, 27]], .75]] }, 1.62, .62, .02, true));
    sc.add(sprite({ top: 'teal', hair: 'hair', scarf: 1, tail: 1, v: 1, gape: 1, lean: -1, legs: [[11, .4], [20, .8]], arms: [[[[21, 23], [25, 26], [28, 21]], .85]] }, -.45, 0, .9));
    put(sc, box(.5, .06, .36, metal), -.75, .02, 1.75).rotation.y = .5; for (let i = 0; i < 5; i++) put(sc, box(.2, .02, .26, white), -.4 + i * .23, .01, 1.7 + (i % 3) * .28).rotation.y = i;
    sc.add(new THREE.HemisphereLight('#6f9cc0', '#101820', .95)); const k = new THREE.DirectionalLight('#7fa8d8', .55); k.position.set(-4, 9, 8); sc.add(k);
    spotAt(sc, [1.7, 5.2, .9], [1.75, 0, -.3], '#d4f2ff', 30, .36); const cn = cone(sc, 1.7, 4.4, .3, .25, 1.25, 3.9, '#a8e0ff', .32); const g = glow('#d8f4ff', 1.6, .9); put(sc, g, 1.7, 4.3, .5); put(sc, box(.9, .1, .4, metal), 1.7, 4.35, .2);
    lampAt(sc, -.5, 1.9, 3, '#ffd2a0', 5.5, 5); for (const z of [-5, 5]) lampAt(sc, 0, 3, z, '#6aa8d0', 7, 7);
    return { sc, tg: [.35, 1.05, -.6], dir: [.1, .6, 1], d: 17, f: [0, 1, .3], tilt: [.5, .17], bloom: .55 };
  },
  lawn(t = 3) {
    const sc = new THREE.Scene(); sc.background = new THREE.Color('#0b1428'); sc.fog = new THREE.FogExp2('#142444', .022);
    const grass = mat(ground(192, 192, { seed: 4, grass: ['#0e2026', '#183438', '#24504a', '#38705a', '#588c68'] })), MM = mats(), asph = mat(cobbles(96, 96, { cell: 5, cols: ['#12141e', '#1e222e', '#2a303e', '#384052'] })), pave = mat(cobbles(96, 96, { cell: 12, cols: ['#20242e', '#3c424e', '#5a626e', '#7a848e'] })), wht = plain(['#5a6878', '#8c9cac', '#bccad6', '#e6eef6'], 3), metal = plain(['#181c26', '#2a303c', '#444c5a', '#667082'], 8), car = plain(['#2c0e14', '#4c1a22', '#742a32', '#a04248'], 9);
    put(sc, box(40, .3, 40, grass), 0, -.3, -8); put(sc, box(40, .06, 1.6, pave), 0, 0, 4.6); put(sc, box(40, .04, 7, asph), 0, 0, 9); put(sc, box(1.3, .05, 6.4, pave), .5, 0, .9); for (let i = -4; i < 5; i++) put(sc, box(1.1, .02, .14, wht), i * 2.4, .04, 8);
    const H1 = house({ x: -.6, z: -4.4, w: 5.6, d: 4.4, h: 3.1, wall: 'wall2', roof: 'roof2', door: 1.1, windows: [[-1.6, 1.75], [2.3, 1.75]], upper: [[-.2, 9]] }); sc.add(H1); for (const [x, z, r] of [[-8.2, -7, 'roof'], [7, -8.4, 'roof3'], [.5, -15, 'roof2'], [-8, -17, 'roof'], [9, -18, 'roof2'], [0, -24, 'roof3']]) { const h = house({ x, z, w: 5.4, d: 4.4, h: 3.2, wall: 'wall3', roof: r, door: 1 }); h.userData.windows.forEach((w) => { w.material = new THREE.MeshStandardMaterial({ color: '#0c1220', roughness: .4 }); }); sc.add(h); }
    // Mara, watching through the window
    const mw = sprite({ top: 'teal', hair: 'hair', scarf: 1, tail: 1, v: 1, arms: [[[[21, 23], [25, 25], [27, 20]], .8]] }, -2.22, .42, -2.13); mw.children[0].material.emissive = new THREE.Color('#ffffff'); mw.children[0].material.emissiveMap = mw.children[0].material.map; mw.children[0].material.emissiveIntensity = .12; mw.children[0].material.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, 1, 0), -1.22)]; sc.add(mw);
    put(sc, glow('#ffa040', 3.6, .3), -2.2, 1.8, -2.6); put(sc, glow('#ffa040', 3, .4), 1.7, 1.8, -1.9); lampAt(sc, -2.2, 1.7, -.9, '#ff9a3c', 8, 7, 1); lampAt(sc, 1.7, 1.7, -.9, '#ff9a3c', 9, 6);
    const fence = (x) => { put(sc, box(.13, .85, .06, wht), x, 0, 3.5); }; for (let x = -9; x < 9; x += .27) if (x < -.35 || x > 1.35) fence(x); for (const y of [.25, .6]) { put(sc, box(8.6, .07, .05, wht), -4.65, y, 3.45); put(sc, box(8, .07, .05, wht), 5.4, y, 3.45); }
    // the street lamp and Mr. Hale under it
    put(sc, box(.12, 4.9, .12, metal), 3.0, 0, 2.6); put(sc, box(1.3, .1, .12, metal), 2.4, 4.85, 2.6); put(sc, box(.42, .14, .26, metal), 1.85, 4.74, 2.6); put(sc, glow('#cfe4ff', 2.2, 1), 1.85, 4.65, 2.7); spotAt(sc, [1.85, 4.7, 2.6], [1.35, 0, 1.6], '#c8deff', 34, .6); cone(sc, 1.7, 4.65, 2.3, .2, 1.7, 4.65, '#a8c8ff', .3);
    sc.add(sprite({ top: 'pj', stripe: 1, hair: 'grey', dead: 1, gape: 1, lean: 2, shoe: 'slip', arms: [[[[21, 23], [22, 28], [22, 34]], .8], [[[12, 23], [11, 28], [11, 34]], .5]] }, 1.3, 0, 1.7, true)); lampAt(sc, 1.2, 1.7, 4, '#a8c4f4', 1.6, 4.5);
    // a car left with its door open
    const cg = new THREE.Group(); put(cg, box(3.6, .62, 1.6, car), 0, .3, 0); put(cg, box(1.9, .56, 1.4, metal), -.1, .9, 0); for (const x of [-1.15, 1.15]) put(cg, box(.6, .56, 1.7, metal), x, .02, 0); for (const z of [-.5, .5]) { const l = new THREE.Mesh(new THREE.PlaneGeometry(.3, .18), new THREE.MeshBasicMaterial({ color: '#ff5038' })); l.rotation.y = Math.PI / 2; put(cg, l, 1.82, .66, z); } put(cg, glow('#ff4028', 1.3, .7), 1.95, .66, .3); cg.position.set(-2.3, 0, 6.9); cg.rotation.y = .12; sc.add(cg);
    const leaf = (sd) => { const P = new PX(64, 84), r = ramp(['#0a1a22', '#14303a', '#224a4c', '#386a5c'], .4), b = PAL.hair; for (let y = 50; y < 84; y++) P.rect(30, y, 5, 1, b(.5, 0, y)); for (let i = 0; i < 26; i++) { const a = h2(i, 1, sd) * 6.28, q = Math.sqrt(h2(i, 2, sd)) * 20; P.ellipse(32 + Math.cos(a) * q * 1.1, 30 + Math.sin(a) * q, 8, 7, (x, y, dx, dy) => r(.5 - dx * .2 - dy * .35 + (h2(x, y, sd) - .5) * .4, x, y)); } P.outline(.2); return texOf(P.done()); }, L1 = [leaf(1), leaf(2)];
    [[-4.6, .4, 1.1], [4.6, -1.8, 1.25], [-5.2, -9, 1.4], [3.8, -10.5, 1.3], [-3.6, -12, 1.2], [4.4, -15, 1.4], [-2.8, -20, 1.4], [4, -21, 1.3], [-6, -14, 1.5]].forEach(([x, z, s], i) => put(sc, billboard(L1[i % 2], 3.6 * s, 4.7 * s), x, 0, z));
    const bush = (x, z) => put(sc, billboard(L1[0], 1.6, 2.1, { ay: .42 }), x, 0, z); [-3.1, -2.4, -1.3].forEach((x) => bush(x, -1.75)); bush(2.9, -1.7);
    sc.add(new THREE.HemisphereLight('#5878b8', '#0c1420', 1.15)); const k = new THREE.DirectionalLight('#86a8f0', .9); k.position.set(-9, 14, 6); k.castShadow = true; k.shadow.mapSize.set(2048, 2048); Object.assign(k.shadow.camera, { left: -12, right: 12, top: 14, bottom: -14 }); k.shadow.bias = -.002; sc.add(k);
    const r = rain(420, [-7, 0, -10, 7, 10, 9], { opacity: .28 }); r.position.set(0, 0, 0); sc.add(r); r.userData.update(t, [-1.2, 0]);
    return { sc, tg: [.1, .8, -1], dir: [.2, .43, 1], d: 24, f: [1.3, 1, 1.7], tilt: [.47, .2], bloom: .6 };
  }
};
export function start(shot, ui) {
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); r.setSize(W, H, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.localClippingEnabled = true; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.45; document.getElementById('stage').append(r.domElement);
  const s = SETS[shot](), cam = new THREE.PerspectiveCamera(32, W / H, .5, 200), v = new THREE.Vector3(...s.dir).normalize().multiplyScalar(s.d); cam.position.set(...s.tg).add(v); cam.lookAt(...s.tg); cam.updateMatrixWorld();
  s.sc.traverse((o) => { if (o.material && o.material.isMeshLambertMaterial && o.geometry.type === 'PlaneGeometry' && !o.rotation.x) o.rotation.y = Math.atan2(v.x, v.z); });
  const p = makePost(r, s.sc, cam, W, H, {}); p.dof.focus = cam.position.distanceTo(new THREE.Vector3(...s.f)); p.dof.aper = 60; p.dof.maxCoc = 12; p.dof.tiltAmt = 11; p.dof.tiltC = s.tilt[0]; p.dof.tiltW = s.tilt[1]; p.dof.tiltF = .4; p.bloom.strength = s.bloom; p.bloom.threshold = .85; p.vig.uniforms.amt.value = .55; p.vig.uniforms.sat.value = 1.1;
  const draw = () => p.composer.render(); draw(); return { draw, r };
}
