// People for the series: small full-body sprites (any pose, drawn on demand) and close-up portraits. A look is data, a pose is numbers, poses blend.
import * as THREE from 'three';
import { PX, ramp, hex, h2, fbm, texOf, billboard, blob } from './px.js';
const R = (...c) => ramp(c, .22), S = 1 / 30, INK = hex('#170d16'), L = (a, b, k) => a + (b - a) * k;
export const PAL = { teal: R('#123a40', '#1f5a60', '#2f7f84', '#4fa5a4'), red: R('#7a0f12', '#b81c1c', '#e8352b', '#ff6a50'), hair: R('#1b1014', '#33201f', '#52342c', '#74503f'), black: R('#0e0c14', '#1c1a26', '#302e3e', '#4a4860'), blond: R('#5a3c1c', '#8e6630', '#c09650', '#e6c680'), skin: R('#a86a52', '#d4957a', '#f0c2a0', '#ffe0c6'), brown: R('#5a3426', '#82503a', '#aa7050', '#cc9470'), dead: R('#36443f', '#5c6e64', '#849684', '#aebca4'), grey: R('#5c5a60', '#8d8a90', '#b9b6bb', '#dedce0'), gown: R('#5d7886', '#86a5b2', '#b0cbd4', '#dcecef'), pj: R('#34436a', '#5067a0', '#7c95cc', '#b4c6ea'), shoe: R('#5a5450', '#a49c94', '#e8e2d8'), slip: R('#3a1c18', '#6a342a', '#8f4c3c'), olive: R('#2a3020', '#454e32', '#666f48', '#8c9466'), jean: R('#1c2438', '#2c3a58', '#42557c', '#6078a4'), rust: R('#4a2014', '#74341e', '#a0522c', '#c87840') };
export const LOOK = {
  mara: { top: 'teal', pants: 'teal', hair: 'hair', scarf: 1, tail: 1, v: 1 }, hale: { top: 'pj', pants: 'pj', stripe: 1, hair: 'grey', dead: 1, shoe: 'slip' }, bed6: { top: 'gown', pants: 'gown', hair: 'hair', dead: 1 },
  z1: { top: 'olive', pants: 'jean', hair: 'black', dead: 1 }, z2: { top: 'rust', pants: 'olive', hair: 'blond', dead: 1, tail: 1 }, z3: { top: 'grey', pants: 'jean', hair: 'hair', dead: 1 }, z4: { top: 'gown', pants: 'jean', hair: 'black', dead: 1 }
};
// pose numbers: near arm [elbow x,y, hand x,y] from the shoulder, far arm the same, feet x and lift, lean, bob, head x,y, open mouth, blink
export const POSE = {
  stand: { n: [1, 6, 2, 12], f: [-1, 6, -1, 12], l: [0, 0, 0, 0], lean: 0, bob: 0, hx: 0, hy: 0 }, fear: { n: [4, 4, 7, -1], f: [5, 5, 9, 1], l: [-2, 0, 2, 0], lean: -1, bob: 0, hx: -1, hy: 0, gape: 1 },
  reach: { n: [5, 4, 11, 5], f: [5, 5, 10, 7], l: [-1, 0, 2, 0], lean: 2, bob: 1, hx: 2, hy: 1 }, bend: { n: [6, 6, 11, 12], f: [6, 7, 10, 13], l: [-3, 0, 2, 0], lean: 5, bob: 3, hx: 4, hy: 3 },
  limp: { n: [1, 6, 1, 13], f: [-1, 6, -2, 13], l: [0, 0, 1, 0], lean: 2, bob: 1, hx: 2, hy: 2, gape: 1 }, grab: { n: [6, 3, 12, 3], f: [6, 4, 11, 1], l: [-2, 0, 3, 0], lean: 2, bob: 0, hx: 2, hy: 1, gape: 1 }, sit: { n: [5, 3, 11, 4], f: [4, 5, 9, 7], l: [0, 0, 0, 0], lean: 1, bob: 0, hx: 1, hy: 0, gape: 1 }
};
export const mixP = (a, b, k) => { const o = {}; for (const q in { ...a, ...b }) { const x = a[q] ?? 0, y = b[q] ?? 0; o[q] = Array.isArray(x) ? x.map((v, i) => L(v, y[i], k)) : L(x, y, k); } return o; };
export const walk = (ph, base = POSE.stand, amp = 1) => { const s = Math.sin(ph * 6.283), c = Math.cos(ph * 6.283); return { ...base, l: [-5 * s * amp, Math.max(0, c) * 2.4 * amp, 5 * s * amp, Math.max(0, -c) * 2.4 * amp], bob: base.bob - Math.abs(c) * 1.1 * amp + .5, n: base.n.map((v, i) => i % 2 ? v : v + s * (i ? 4 : 2) * amp), f: base.f.map((v, i) => i % 2 ? v : v - s * (i ? 4 : 2) * amp) }; };
const FW = 48, FH = 58;
function draw(P, o, p) {
  const b = Math.round((p.bob || 0) + (o.sit ? 0 : 0)), le = Math.round(p.lean || 0), sk = PAL[o.dead ? 'dead' : o.skin || 'skin'], top = PAL[o.top], pn = PAL[o.pants], hx = 22 + le + Math.round(p.hx || 0), hy = 15 + b + Math.round(p.hy || 0), ty = 23 + b, bot = 39 + Math.min(1, b);
  const limb = (x0, y0, a, k) => { const pts = [[x0, y0], [x0 + a[0], y0 + a[1]], [x0 + a[2], y0 + a[3]]].map((q) => q.map(Math.round)); for (let i = 0; i < 2; i++) for (const [dx, dy] of [[0, 0], [1, 0], [2, 0], [0, 1], [1, 1], [2, 1]]) P.line(pts[i][0] + dx, pts[i][1] + dy, pts[i + 1][0] + dx, pts[i + 1][1] + dy, top(k - dx * .1, 0, 0)); P.rect(pts[2][0], pts[2][1], 3, 3, sk(k > .6 ? .7 : .4, 0, 0)); };
  limb(20 + le, ty + 2, p.f, .4);
  if (!o.sit) for (const [i, k] of [[1, .35], [0, .75]]) { const fx = 18 + i * 3 + (p.l[i * 2] || 0), lf = p.l[i * 2 + 1] || 0, h = 18 + i * 3 + le * .3; for (let y = bot - 2; y < 53 - lf; y++) { const u = (y - bot + 2) / (55 - bot), x = Math.round(L(h, fx, u) + Math.sin(u * 3.14) * (lf * .9 + .4)); for (let q = 0; q < 4; q++) P.set(x + q, y, pn((q === 0 ? .85 : .5) * k + .14 - (o.stripe && q === 2 ? .22 : 0), x + q, y)); } P.rect(Math.round(fx), Math.round(53 - lf), 6, 2, PAL[o.shoe || 'shoe'](k, 0, 0)); }
  P.poly([[16 + le, ty], [27 + le, ty], [28 + le * .3, bot], [16 + le * .3, bot]], (x, y) => top(.78 - (x - 16 - le * .6) / 13 * .45 - (y - ty) * .008 - (o.stripe && x % 3 === 0 ? .28 : 0) + (h2(x, y >> 2, 4) - .5) * .12, x, y));
  if (o.v) for (let i = 0; i < 4; i++) P.rect(23 + le, ty + i, 4 - i, 1, sk(.55, 0, 0));
  if (o.tail) { const sw = Math.round((p.l?.[0] || 0) * .3); P.poly([[hx - 7, hy - 4], [hx - 4, hy - 4], [hx - 6 - sw, hy + 11], [hx - 10 - sw, hy + 9]], (x, y) => PAL[o.hair](.5 - (y - hy) * .02 + (x % 2) * .12, x, y)); }
  P.ellipse(hx - .5, hy - 1, 7, 7.2, (x, y, dx, dy) => PAL[o.hair](.65 - dx * .3 - dy * .3 + (h2(x - hx, (y - hy) >> 1, 9) - .5) * .2, x, y));
  P.ellipse(hx + 2, hy + 1.4, 5, 5.6, (x, y, dx, dy) => sk(.72 - dx * .12 - dy * .28 + (dx > .6 ? -.18 : 0), x, y));
  for (let x = hx - 3; x <= hx + 6; x++) for (let y = hy - 5; y < hy - 2 + (o.tail && x < hx + 1 ? 1 : 0); y++) P.set(x, y, PAL[o.hair](.55 + (x - hx) * .04, x, y));
  P.rect(hx - 4, hy - 2, 2, 5, PAL[o.hair](.35, 0, 0)); P.rect(hx - 2, hy + 1, 2, 2, sk(.4, 0, 0)); const ey = hy + 1;
  if (o.dead) for (const x of [hx + 1, hx + 5]) { P.rect(x - 1, ey - 1, 3, 3, hex('#39343f')); if (!p.shut) P.rect(x, ey, 1, 1, hex('#f4fbff')); } else for (const x of [hx + 1, hx + 5]) { P.rect(x, p.blink ? ey + 1 : ey - 1, 1, p.blink ? 1 : 3, INK); P.rect(x - 1, ey - 3, 2, 1, PAL.hair(.2, 0, 0)); }
  P.rect(hx + 2, hy + 5, 3, p.gape > .5 ? 2 : 1, hex(o.dead ? '#2a1418' : '#8a3a34')); P.set(hx + 7, hy + 2, sk(.8, 0, 0)); P.rect(hx - 1, hy + 6, 5, 2, sk(.35, 0, 0));
  if (o.scarf) { P.rect(hx - 5, ty - 2, 11, 3, PAL.red(.55, 0, 0)); P.rect(hx - 5, ty - 2, 11, 1, PAL.red(.9, 0, 0)); P.poly([[hx + 1, ty], [hx + 5, ty], [hx + 5, ty + 11], [hx + 2, ty + 11]], (x, y) => PAL.red(.75 - (x - hx) * .08, x, y)); }
  limb(22 + le, ty + 2, p.n, .82); P.outline(.28);
}
const canvasTex = (w, h) => { const P = new PX(w, h), t = texOf(P.c); return { P, t }; };
// actor.at(x, y, z, facing [dx, dz], pose, camera): call once per frame
export function actor(look, o = {}) {
  const { P, t } = canvasTex(FW, FH), K = { ...LOOK[look], ...o }, m = billboard(t, FW * S, FH * S, { ay: 2.5 / FH, em: t, emI: o.em ?? .1 }), g = new THREE.Group(), sh = blob(.45, .6); sh.position.y = .02; g.add(m); if (!K.sit) g.add(sh); let key = '';
  return { g, m, at(x, y, z, dir, p, cam, tilt = 0) { g.visible = true; g.position.set(x, y, z); const a = Math.atan2(cam.position.x - x, cam.position.z - z); g.rotation.y = a; const fl = dir[0] * Math.cos(a) - dir[1] * Math.sin(a) < 0; m.scale.x = fl ? -1 : 1; m.rotation.z = tilt; const k = JSON.stringify(p, (q, v) => typeof v === 'number' ? Math.round(v * 2) / 2 : v); if (k !== key) { key = k; P.d.data.fill(0); draw(P, K, p); P.done(); t.needsUpdate = true; } }, hide() { g.visible = false; } };
}
// close-up portrait, 88 x 92 pixels. p: open mouth 0..1, eye 0 shut..1 open..1.4 wide, lx/ly look, br breathing, wet
export function portrait(look, o = {}) {
  const W = 88, H = o.short ? 92 : 150, { P, t } = canvasTex(W, H), K = { ...LOOK[look], ...o }, s = o.s ?? .0125, m = billboard(t, W * s, H * s, { em: t, emI: o.em ?? .16, shadow: false, ay: (H - 92) / H }), g = new THREE.Group(); g.add(m); let key = '';
  const paint = (p) => {
    const sk = PAL[K.dead ? 'dead' : K.skin || 'skin'], hr = PAL[K.hair], tp = PAL[K.top], cx = 44 + (p.hx || 0), cy = 38 + (p.br || 0) + (p.hy || 0), by = Math.round(p.br || 0), lx = p.lx || 0;
    if (K.tail) { P.ellipse(cx - 17, cy + 14, 9, 22, (x, y, a, b) => hr(.45 - a * .2 + (x % 3 === 0 ? -.15 : .05) - b * .1, x, y)); }
    P.ellipse(cx, cy - 4, 22, 24, (x, y, a, b) => hr(.6 - a * .25 - b * .3 + (fbm(x * .5, y * .12, 3) - .5) * .5, x, y));
    P.poly([[36, 56 + by], [52, 56 + by], [54, 70 + by], [34, 70 + by]], (x, y) => sk(.34 - (x - 44) * .01, x, y));
    P.poly([[30, 66 + by], [58, 66 + by], [80, 74 + by], [87, 92], [87, H], [1, H], [1, 92], [8, 74 + by]], (x, y) => tp(.66 - (x - 8) / 80 * .4 - (y - 66) * .006 - (K.stripe && x % 6 < 2 ? .25 : 0) + (fbm(x * .15, y * .1, 8) - .5) * .4, x, y));
    P.ellipse(cx + 1.5, cy + 2, 17, 21, (x, y, a, b) => { let v = .74 - a * .2 - b * .16 - (Math.hypot(a, b) > .86 ? .2 : 0); if (K.dead) { v += (fbm(x * .22, y * .22, 5) - .5) * .5; if (Math.abs(b - .25) < .16 && Math.abs(a) > .35) v -= .16; } return sk(v, x, y); });
    const ey = Math.round(cy + 1), op = p.eye ?? 1; for (const q of [-1, 1]) {
      const ex = Math.round(cx + 2.5 + q * 8), h = Math.max(0, Math.round(3 * op)); if (K.dead) P.ellipse(ex + .5, ey, 6, 5.4, (x, y, a, b) => sk(.16 + Math.hypot(a, b) * .3, x, y)); else P.ellipse(ex + .5, ey + 1, 5, 3.6, (x, y) => sk(.55, x, y));
      if (h) { P.ellipse(ex + .5, ey, 4.4, h + .4, () => hex(K.dead ? '#dfe6e2' : '#f6f0ea')); const ix = Math.round(ex + lx), iy = Math.round(ey + (p.ly || 0)); if (K.dead) { P.rect(ix, iy - 1, 2, 2, hex('#aebab8')); P.set(ix - 3, iy, hex('#b86a5a')); P.set(ix + 4, iy + 1, hex('#b86a5a')); } else { P.rect(ix - 1, iy - Math.min(2, h), 3, Math.min(4, h + 1), hex('#4a2c22')); P.rect(ix, iy - 1, 1, 2, INK); P.set(ix + 1, iy - 1, hex('#ffffff')); } }
      P.rect(ex - 4, ey - h - 1, 9, 1, K.dead ? sk(0, 0, 0) : INK); if (!h) P.rect(ex - 4, ey + 1, 9, 1, sk(.1, 0, 0));
      const w = p.worry || 0; for (let i = 0; i < 9; i++) P.rect(ex - 4 + i, Math.round(ey - 7 - (op > 1.1 ? 2 : 0) + (q < 0 ? (4 - i) : (i - 4)) * .35 * w), 1, 2, hr(.2, 0, 0));
    }
    P.rect(cx + 3, ey + 4, 2, 5, sk(.9, 0, 0)); P.rect(cx + 5, ey + 5, 1, 4, sk(.4, 0, 0)); P.rect(cx + 1, ey + 9, 5, 1, sk(.3, 0, 0));
    const my = Math.round(cy + 15), mo = p.open || 0; if (mo > .15) { P.ellipse(cx + 3, my, 5 + mo, 1 + mo * 4.5, () => hex('#2c0f14')); if (K.dead) for (let i = -3; i < 5; i += 2) P.set(cx + 2 + i, my - Math.round(mo * 3), hex('#cfc8a8')); } else P.rect(cx - 2, my, 10, 1, K.dead ? hex('#2a1418') : hex('#8a3a34')); if (!K.dead) P.rect(cx - 1, my + 2 + Math.round(mo * 4), 8, 1, sk(.45, 0, 0));
    if (look === 'hale') { for (let x = -16; x < 19; x++) for (let y = -22; y < -13 + (Math.abs(x) > 12 ? 9 : 0); y++) if (Math.hypot(x / 19, y / 22) < 1.05 && h2(x, y >> 2, 4) > .25) P.set(cx + x, cy + y, hr(.6 + (h2(x, 1, 2) - .5) * .6, x, y)); } else P.poly([[cx - 18, cy + 4], [cx - 19, cy - 14], [cx - 6, cy - 25], [cx + 14, cy - 22], [cx + 20, cy - 8], [cx + 18, cy + 2], [cx + 14, cy - 11], [cx - 2, cy - 14], [cx - 12, cy - 8], [cx - 15, cy + 4]], (x, y) => hr(.52 - (x - cx) * .008 + (fbm(x * .4, y * .1, 6) - .5) * .7, x, y));
    if (K.tail) { P.rect(cx + 17, cy - 4, 2, 20, hr(.4, 0, 0)); P.rect(cx + 19, cy - 2, 1, 12, hr(.25, 0, 0)); }
    if (K.scarf) { P.poly([[25, 64 + by], [62, 63 + by], [66, 74 + by], [22, 76 + by]], (x, y) => PAL.red(.8 - (y - 63 - by) * .045 - (Math.sin(x * .3 + y * .6) > .6 ? .25 : 0), x, y)); P.poly([[48, 72 + by], [60, 72 + by], [63, Math.min(H, 112)], [51, Math.min(H, 112)]], (x, y) => PAL.red(.62 - (x - 48) * .03, x, y)); }
    if (p.wet) for (let i = 0; i < 9; i++) { const x = cx - 14 + i * 4, y = cy - 12 + ((p.wet * 22 + h2(i, 3, 1) * 40) % 40); P.rect(x, y, 1, 3, hex('#cfe6f4')); }
    P.outline(.25);
  };
  return { g, m, at(x, y, z, p, cam, fl = 1) { g.visible = true; g.position.set(x, y, z); g.rotation.y = Math.atan2(cam.position.x - x, cam.position.z - z); m.scale.x = fl; const q = { ...p }; for (const n of ['hx', 'hy', 'br', 'lx', 'ly', 'wet']) if (q[n]) q[n] = n === 'wet' ? Math.round(q[n] * 12) / 12 : Math.round(q[n]); if (q.open) q.open = Math.round(q.open * 6) / 6; if (q.eye != null) q.eye = Math.round(q.eye * 3) / 3; const k = JSON.stringify(q); if (k !== key) { key = k; P.d.data.fill(0); paint(q); P.done(); t.needsUpdate = true; } }, hide() { g.visible = false; } };
}
