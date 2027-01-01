// Things only the dark-side film needs, on top of episode 2's cast.
import * as C from '../ep02-seer/cast.js'; export * from '../ep02-seer/cast.js';
import { person as fig } from '../lib/figure/figure.js'; export { palmUp, scarf } from '../lib/figure/figure.js'; export const person = (who, o) => (who === 'noah' || who === 'man' ? fig : C.person)(who, o);
const { THREE, add, box, cyl, lathe, M, V, RED, GLOW, tube, lerp, seg, ease } = C;
export const at = (f) => f - window.T0, duration = window.DURATION;
/** One gold bar, 2 long, lying along z. */
export function bar(p) { const s = new THREE.Shape(); s.moveTo(-.5, 0); s.lineTo(.5, 0); s.lineTo(.36, .5); s.lineTo(-.36, .5); const g = new THREE.ExtrudeGeometry(s, { depth: 2, bevelEnabled: true, bevelSize: .04, bevelThickness: .04, bevelSegments: 2 }); g.translate(0, 0, -1); return add(p, g, M(0xffffff)); }
export const PILE = [[0, 0], [1.2, 0], [2.4, 0], [.6, .55], [1.8, .55], [1.2, 1.1]];
/** The customer's real shape: arms and eyes, flat against a wall. grow 0..1, look(i) 0..1 for each eye. */
export function monster(p, x, y, z, c = 0x060606) {
  const sh = new THREE.Group(), sm = GLOW(c); p.add(sh); sh.position.set(x, y, z);
  const ten = [...Array(11)].map((_, i) => { const a = -1.75 + i * .35, L = 6.5 + (i * 5 % 4), o = new THREE.Mesh(tube([...Array(7)].map((_, j) => { const u = j / 6, q = a + Math.sin(u * 4 + i) * .42; return V(Math.sin(q) * L * u, Math.cos(q) * L * u, 0); }), (q) => 1.0 - .93 * q, 50, 8), sm); o.scale.z = .02; sh.add(o); return o; }); sh.add(new THREE.Mesh(new THREE.CircleGeometry(3.2, 50), sm));
  const eyes = [[-1.1, .9, .5], [1.0, 1.1, .5], [0, 2.1, .34], [-.4, -.2, .3], [1.6, -.1, .26]].map(([a, b, s]) => { const o = eye(sh, s); o.position.set(a, b, .06); return o; });
  sh.eyes = eyes; sh.show = (t, grow, look) => { sh.visible = grow > .01; sh.scale.set(grow || .001, grow || .001, 1); ten.forEach((o, i) => { o.rotation.z = .10 * Math.sin(t * 1.4 + i * 1.3); }); eyes.forEach((o, i) => o.open(typeof look === 'function' ? look(i) : look)); }; return sh;
}
export function eye(p, s = .5) { const q = new THREE.Shape(); q.moveTo(-1, 0); q.quadraticCurveTo(0, 1.0, 1, 0); q.quadraticCurveTo(0, -1.0, -1, 0); const o = new THREE.Group(); p.add(o); const m = new THREE.Mesh(new THREE.ShapeGeometry(q, 20), M(0xff1428, { emissive: 0xd01020, emissiveIntensity: 1 })); o.add(m); const pu = new THREE.Mesh(new THREE.CircleGeometry(.2, 20), GLOW(0)); pu.scale.set(.5, 1.6, 1); pu.position.z = .03; o.add(pu); o.open = (k) => { o.visible = k > .02; o.scale.set(s, s * k + .001, 1); }; o.open(0); return o; }
/** A wall with an oval looking-glass in it; whoever stands behind the hole is the reflection. */
export function glassWall(p, z, cx, cy, rx, ry) {
  const s = new THREE.Shape(); s.moveTo(-35, -20); s.lineTo(35, -20); s.lineTo(35, 26); s.lineTo(-35, 26); s.closePath(); const h = new THREE.Path(); h.absellipse(cx, cy, rx, ry, 0, 6.2832, true); s.holes.push(h);
  const w = add(p, new THREE.ShapeGeometry(s, 60), M(0x5c5c5c), 0, 0, z); w.castShadow = false; for (let i = 0; i < 30; i++) { const X = -29 + i * 2; if (Math.abs(X - cx) < rx + .2) { box(p, .06, 20 + cy - ry, .06, M(0x3a3a3a), X, (cy - ry - 20) / 2, z + .03); box(p, .06, 26 - cy - ry, .06, M(0x3a3a3a), X, (cy + ry + 26) / 2, z + .03); } else box(p, .06, 46, .06, M(0x3a3a3a), X, 3, z + .03); }
  for (const [r, w2, c] of [[1.07, .20, 0x2a2a2a], [1.0, .07, 0xe8e8e8]]) { const f = add(p, new THREE.TorusGeometry(1, w2 / rx, 14, 90), M(c), cx, cy, z + .1); f.scale.set(rx * r, ry * r, 1.6); }
  const b = add(p, new THREE.PlaneGeometry(60, 40), M(0x8c8c8c), cx, 2, z - 9); b.castShadow = false; box(p, rx * 2 + 1.6, .35, 2.6, M(0x4a4a4a), cx, cy - ry - .55, z + 1.3); return cy - ry - .37;
}
/** Pendulum hanging from hp() (world point). Its angle is the running sum of dir(t), so it can slow, stop and turn back. */
export function pendulum(p, dir, { s = 1, n = 26, end = 20, r0 = 1.05, trail = 46 } = {}) {
  const dt = 1 / 96, P = [1.2]; for (let i = 1; i < end * 96; i++) P.push(P[i - 1] + dir(i * dt) * 3.2 * dt); const ph = (t) => P[Math.max(0, Math.min(P.length - 1, Math.round(t * 96)))];
  const bob = new THREE.Group(); p.add(bob); lathe(bob, [[0, -.46 * s], [.20 * s, 0], [.15 * s, .2 * s], [0, .3 * s]], GLOW(), 6); const links = [...Array(n)].map(() => add(p, new THREE.TorusGeometry(.055 * s, .018 * s, 6, 12), M(0xf0f0f0))), tr = [...Array(trail)].map(() => { const o = add(p, new THREE.SphereGeometry(.06 * s, 8, 6), M(RED)); o.castShadow = false; return o; }), e = V();
  bob.step = (t, c, hp, drop = .4) => { const R = (q) => r0 * Math.min(1, Math.abs(dir(q))), a = ph(t), r = R(t); bob.position.set(c.x + Math.cos(a) * r + .05 * Math.sin(t * 1.9), c.y, c.z + Math.sin(a) * r * .8); bob.rotation.z = -.12 * Math.cos(a) * r; links.forEach((l, i) => { e.copy(bob.position).add(V(0, .3 * s, 0)).lerp(hp, i / n); l.position.copy(e); l.rotation.y = i % 2 * 1.571; }); tr.forEach((o, i) => { const q = t - i * .035, b = ph(q), z = R(q); o.visible = q > 0 && z > .12; o.position.set(c.x + Math.cos(b) * z, c.y - drop, c.z + Math.sin(b) * z * .8); o.scale.setScalar(1 - i / (trail + 4)); }); }; return bob;
}
/** A crack across one lens (his left, screen right); show(k). */
export function crack(m) { const g = new THREE.Group(); m.head.add(g); g.position.set(.355, .03, 1.06); const q = [[.0, .02, .30, .5], [-.02, .0, .26, 2.3], [.03, -.03, .24, 3.9], [.0, .03, .22, 5.2], [-.03, 0, .2, 1.4]].map(([x, y, l, a]) => { const b = box(g, l, .022, .02, GLOW(0), x + Math.cos(a) * l / 2, y + Math.sin(a) * l / 2, 0); b.rotation.z = a; b.castShadow = false; return b; }); return (k) => q.forEach((b, i) => { b.visible = k > i / 6; }); }
