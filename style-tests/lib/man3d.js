// The gentleman as a 3D bust: sculpted head and hair (models/*.bin), plus hat, lids, brows, collar and coat built here.
import * as THREE from 'three';
import { mergeVertices } from 'three/addons/utils/BufferGeometryUtils.js';
export async function mesh(name) {
  const b = await (await fetch(`models/${name}.bin`)).arrayBuffer(), h = new Uint32Array(b, 0, 2), q = new Int16Array(b, 8, h[0] * 3), off = 8 + Math.ceil(q.byteLength / 4) * 4, I = h[0] > 65535 ? new Uint32Array(b, off, h[1]) : new Uint16Array(b, off, h[1]);
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(Float32Array.from(q, (v) => v / 32767 * 4), 3)); g.setIndex(new THREE.BufferAttribute(I, 1)); g.computeVertexNormals(); const P = g.attributes.position, u = new Float32Array(P.count * 2); for (let i = 0; i < P.count; i++) { u[i * 2] = (P.getX(i) + P.getZ(i) * .5) * .5; u[i * 2 + 1] = P.getY(i) * .5; } g.setAttribute('uv', new THREE.BufferAttribute(u, 2)); return g;
}
export const canvasTex = (w, h, f, srgb = true) => { const c = document.createElement('canvas'); c.width = w; c.height = h; f(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 8; if (srgb) t.colorSpace = THREE.SRGBColorSpace; return t; };
/** Paint skin, blush and lips as vertex colours. */
export function paintHead(g, { skin, lip, blush, blushAmt = .5, lipY = -.57 }) {
  const p = g.attributes.position, c = new Float32Array(p.count * 3), S = new THREE.Color(skin), L = new THREE.Color(lip), B = new THREE.Color(blush), o = new THREE.Color();
  for (let i = 0; i < p.count; i++) { const x = Math.abs(p.getX(i)), y = p.getY(i), z = p.getZ(i); o.copy(S); const ch = Math.exp(-((x - .46) ** 2 + (y + .16) ** 2) / .035) + .7 * Math.exp(-(x * x + (y + .22) ** 2) / .012); if (z > .3) o.lerp(B, Math.min(1, ch * blushAmt)); const m = z > .7 ? THREE.MathUtils.smoothstep(1 - Math.hypot(x / .235, (y - lipY) / .085), 0, .35) : 0; o.lerp(L, m); c.set([o.r, o.g, o.b], i * 3); }
  g.setAttribute('color', new THREE.BufferAttribute(c, 3)); return g;
}
export const irisTex = ({ white = '#efe9e2', iris = '#4a2c1a', edge = '#1c0f08', light = '#a0683a', size = .30, pupil = .42 } = {}) => canvasTex(1024, 512, (g, w, h) => { // equirect: u=.25 faces +z
  g.fillStyle = white; g.fillRect(0, 0, w, h); const cx = w * .25, cy = h / 2, R = h * size * .5; g.fillStyle = edge; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill(); const G = g.createRadialGradient(cx, cy + R * .3, R * .1, cx, cy, R); G.addColorStop(0, light); G.addColorStop(.8, iris); G.addColorStop(1, edge); g.fillStyle = G; g.beginPath(); g.arc(cx, cy, R * .9, 0, 7); g.fill(); g.strokeStyle = 'rgba(255,220,170,.18)'; for (let i = 0; i < 40; i++) { const a = i / 40 * 6.283; g.beginPath(); g.moveTo(cx + Math.cos(a) * R * .4, cy + Math.sin(a) * R * .4); g.lineTo(cx + Math.cos(a) * R * .85, cy + Math.sin(a) * R * .85); g.stroke(); } g.fillStyle = '#050304'; g.beginPath(); g.arc(cx, cy, R * pupil, 0, 7); g.fill(); g.fillStyle = '#fff'; g.beginPath(); g.arc(cx - R * .34, cy - R * (pupil < .4 ? .18 : .38), R * (pupil < .4 ? .26 : .2), 0, 7); g.fill(); });
export const EYE = { hero: { x: .31, r: .22, w: .185, h: .085 }, anime: { x: .35, r: .30, w: .235, h: .165 }, clay: { x: .33, r: .27, w: .20, h: .17 } };
const V = (...a) => new THREE.Vector3(...a);
export function tube(pts, r, seg = 40, rad = 10) { // r: number or function of 0..1
  const c = new THREE.CatmullRomCurve3(pts), g = new THREE.TubeGeometry(c, seg, 1, rad), P = g.attributes.position, f = typeof r === 'function' ? r : () => r; for (let i = 0; i <= seg; i++) { const o = c.getPointAt(i / seg), k = f(i / seg); for (let j = 0; j <= rad; j++) { const n = i * (rad + 1) + j; P.setXYZ(n, o.x + (P.getX(n) - o.x) * k, o.y + (P.getY(n) - o.y) * k, o.z + (P.getZ(n) - o.z) * k); } } g.computeVertexNormals(); return g;
}
/** mats: skin, hair, eye, hat, band, coat, lapel, shirt, tie, brow. Returns a group with .set({blink, gazeX, gazeY, brow}). */
export async function gentleman(kind, M, { hat = true, body = true, low = false } = {}) {
  const G = new THREE.Group(), H = new THREE.Group(); G.add(H); G.head = H; const E = EYE[kind], add = (g, m, p = H) => { const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; p.add(o); return o; };
  const hg = await mesh(low ? 'head-low' : `head-${kind}`); if (M.paint) paintHead(hg, M.paint); G.face = add(hg, M.skin); if (M.hair) G.hair = add(await mesh(low ? 'hair-low' : `hair-${kind}`), M.hair);
  const eyes = [], lids = [], brows = []; if (!low) for (const s of [-1, 1]) {
    const e = add(new THREE.SphereGeometry(E.r, 48, 32), M.eye); e.position.set(s * E.x, .10, .84 - E.r); e.castShadow = false; eyes.push(e);
    if (M.lid !== null) { const l = add(new THREE.SphereGeometry(E.r + .012, 40, 20, 0, Math.PI, 0, Math.PI / 2), M.lid || M.skin); l.position.copy(e.position); l.castShadow = false; lids.push(l); if (M.lash) { const a = new THREE.Mesh(new THREE.TorusGeometry(E.r + .014, .021, 8, 40, Math.PI), M.lash); a.rotation.x = Math.PI / 2; l.add(a); } }
    if (M.brow) { const b = add(tube([V(-.24, -.03, -.05), V(-.08, .035, .035), V(.10, .03, .05), V(.21, -.02, .05)].map((v) => V(s * -v.x, v.y, v.z)), (u) => .012 + .034 * Math.sin(Math.PI * Math.min(1, .12 + u * .8))), M.brow); b.position.set(s * E.x, .36 + (E.h - .085) * .9, .80); brows.push(b); } }
  if (hat) { const h = new THREE.Group(); H.add(h); G.hat = h; const L = (p, m, seg = low ? 8 : 72) => add(new THREE.LatheGeometry(p.map((q) => new THREE.Vector2(...q)), seg), m, h);
    L([[0, .02], [.93, .0], [1.30, .035], [1.50, .10], [1.52, .135], [1.49, .145], [1.28, .085], [.90, .07]], M.hat); L([[.90, .05], [.875, .4], [.90, .95], [1.0, 1.42], [1.0, 1.47], [.96, 1.50], [0, 1.515]], M.hat); L([[.905, .06], [.93, .08], [.905, .34], [.88, .36]], M.band);
    h.position.set(0, .745, -.12); h.rotation.x = -.10; h.scale.set(1, 1, 1.04); }
  if (body) { const B = new THREE.Group(); G.add(B); G.body = B; const n = low ? 10 : 80, co = new THREE.LatheGeometry([[.50, -1.18], [.70, -1.36], [1.10, -1.52], [1.62, -1.72], [1.92, -2.05], [2.05, -2.6], [2.02, -4.4]].map((q) => new THREE.Vector2(...q)), n); const c = add(co, M.coat, B); c.scale.z = .55; c.position.z = -.22;
    const col = (inn, m, r, y0, y1, open, fl) => { const g = new THREE.CylinderGeometry(r + fl, r, y1 - y0, low ? 9 : 64, low ? 1 : 6, true, open, Math.PI * 2 - open * 2); const o = add(g, m, B); o.position.set(0, (y0 + y1) / 2, -.22); return o; };
    M.shirt.side = M.coat.side = M.lapel.side = THREE.DoubleSide; col(0, M.shirt, .47, -1.42, -.98, .22, .03); const k = col(0, M.coat, .60, -1.62, -.82, .62, .16); k.scale.z = .95;
    const flat = (pts, m, z) => { const s = new THREE.Shape(pts.map((p) => new THREE.Vector2(...p))), g = new THREE.ExtrudeGeometry(s, { depth: .05, bevelEnabled: !low, bevelSize: .015, bevelThickness: .015, bevelSegments: 2 }); const P = g.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i), x = P.getX(i), t = Math.min(1, Math.max(0, (-1.2 - y) / .9)); P.setZ(i, P.getZ(i) + .30 + t * .72 - x * x * .22); } g.computeVertexNormals(); const o = add(g, m, B); o.position.z = z; return o; };
    const dense = (a) => { const o = []; a.forEach((p, i) => { const q = a[(i + 1) % a.length]; for (let j = 0; j < (low ? 1 : 10); j++) o.push([p[0] + (q[0] - p[0]) * j / 10, p[1] + (q[1] - p[1]) * j / 10]); }); return low ? a : o; };
    flat(dense([[-.42, -1.25], [.42, -1.25], [.16, -2.7], [-.16, -2.7]]), M.shirt, .0);
    for (const s of [-1, 1]) flat(dense([[s * .36, -1.18], [s * .78, -1.42], [s * .74, -1.86], [s * .58, -1.84], [s * .60, -1.98], [s * .05, -3.0], [s * .02, -2.75]]), M.lapel, .10);
    flat(dense([[-.09, -1.40], [.09, -1.40], [.06, -1.56], [.15, -2.5], [-.15, -2.5], [-.06, -1.56]]), M.tie, .075); add(new THREE.SphereGeometry(.115, low ? 6 : 24, low ? 4 : 16), M.tie, B).position.set(0, -1.38, .40); }
  G.set = ({ blink = 0, gazeX = 0, gazeY = 0, brow = 0 } = {}) => { eyes.forEach((e) => e.rotation.set(gazeY, gazeX, 0)); lids.forEach((l) => { l.rotation.x = THREE.MathUtils.lerp(-Math.asin(Math.min(.98, E.h / E.r)) * .82, Math.asin(Math.min(.98, E.h / E.r)) + .12, blink); }); brows.forEach((b, i) => { b.position.y = .36 + (E.h - .085) * .9 + brow * .05; b.rotation.z = (i ? 1 : -1) * brow * -.18; }); }; G.set(); return G;
}

/** Ink outline: a slightly swollen back-facing copy of every mesh in the group. */
export function outline(group, w = .02, color = 0x0b0710) {
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide }); m.onBeforeCompile = (s) => { s.vertexShader = s.vertexShader.replace('#include <begin_vertex>', `vec3 transformed = position + normalize(normal) * ${w.toFixed(4)};`); };
  const L = []; group.traverse((o) => { if (o.isMesh) L.push(o); }); L.forEach((o) => { const c = new THREE.Mesh(o.geometry, m); c.renderOrder = -1; o.add(c); }); return m;
}
export const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: .7, ...o });
/** Soft round sprite. */
export const softDot = (inner = 'rgba(255,255,255,1)', stop = 0) => canvasTex(128, 128, (g) => { const G = g.createRadialGradient(64, 64, 0, 64, 64, 64); G.addColorStop(0, inner); if (stop) G.addColorStop(stop, inner); G.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = G; g.fillRect(0, 0, 128, 128); });
export function gear(R, n, th, hole, m, spokes = 5) {
  const s = new THREE.Shape(), T = Math.PI * 2, d = R * .13; for (let i = 0; i < n; i++) for (const [a, r] of [[0, R - d], [.22, R - d], [.34, R], [.62, R], [.74, R - d]]) { const q = (i + a) / n * T; s[i || a ? 'lineTo' : 'moveTo'](Math.cos(q) * r, Math.sin(q) * r); } s.closePath();
  const c = new THREE.Path(); c.absarc(0, 0, hole, 0, T, true); s.holes.push(c); if (spokes) for (let i = 0; i < spokes; i++) { const h = new THREE.Path(), a0 = i / spokes * T + .16, a1 = (i + 1) / spokes * T - .16, r1 = R * .74, r0 = R * .32; h.absarc(0, 0, r1, a0, a1, false); h.absarc(0, 0, r0, a1, a0, true); h.closePath(); s.holes.push(h); }
  const g = new THREE.ExtrudeGeometry(s, { depth: th, bevelEnabled: true, bevelSize: R * .012, bevelThickness: R * .012, bevelSegments: 2, curveSegments: 20 }); g.translate(0, 0, -th / 2); const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o;
}
