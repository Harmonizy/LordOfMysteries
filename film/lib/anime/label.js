// Hazel's flask with a label pasted on its belly, and the same flask without one (ep11). The flask itself is medicine() of remedy.js, unchanged.
// A label says two things: what the medicine does (green, tick) and what it cannot do (red, cross). The first halves follow plans/moon-powers.md (A1, A2, A7).
import { THREE, paint, sheet } from './look.js'; import { medicine } from './remedy.js';
const { sin, cos, max, min, ceil } = Math, W = 740, H = 440, INK = { yes: '#2f6a49', no: '#9c3a34' };
export const WORDS = { eli: ['บรรเทาได้', 'รักษาไม่ได้'], blood: ['ห้ามเลือด', 'ไม่ห้ามซน'], strong: ['มีแรงชั่วครู่', 'ไม่แทนการนอน'], cough: ['แก้ไอ', 'ไม่แก้ผนังเขียว'] };
/** label: 'none' = bare, with the pale mark of old glue where a label belongs; 'blank' = paper, nothing written; or a key of WORDS.
 *  G.write(k): 0..1 how much of it has been written. Other options as in medicine(). */
export function labelled({ label = 'none', written = 1, turn = 0, ...o } = {}) {
  const G = medicine({ ...o, tag: false }), P = G.outline, words = WORDS[label], bare = label === 'none';
  const R = (y) => { let k = P.findIndex((q) => q[1] >= y); k = max(1, k); const [a, b] = [P[k - 1], P[k]]; return a[0] + (b[0] - a[0]) * (b[1] > a[1] ? (y - a[1]) / (b[1] - a[1]) : 1); };
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d'), map = new THREE.CanvasTexture(c); map.anisotropy = 8; map.colorSpace = THREE.SRGBColorSpace;
  const mark = (x, y, yes) => { g.lineWidth = 15; g.lineCap = g.lineJoin = 'round'; g.beginPath(); if (yes) { g.moveTo(x - 24, y); g.lineTo(x - 6, y + 20); g.lineTo(x + 26, y - 26); } else { g.moveTo(x - 21, y - 21); g.lineTo(x + 21, y + 21); g.moveTo(x + 21, y - 21); g.lineTo(x - 21, y + 21); } g.stroke(); };
  G.write = (k = 1) => { g.clearRect(0, 0, W, H); g.fillStyle = '#efe6cf'; g.fillRect(0, 0, W, H); g.strokeStyle = '#8a6c48'; g.lineWidth = 10; g.strokeRect(18, 18, W - 36, H - 36); g.lineWidth = 3; g.strokeRect(32, 32, W - 64, H - 64); g.beginPath(); g.moveTo(60, H / 2); g.lineTo(W - 60, H / 2); g.stroke();
    if (words) words.forEach((w, i) => { const q = max(0, min(1, k * 2 - i)), y = H * (i ? .735 : .285); if (!q) return; g.save(); g.beginPath(); g.rect(0, 0, 50 + (W - 90) * q, H); g.clip(); g.strokeStyle = g.fillStyle = i ? INK.no : INK.yes; mark(96, y, !i); let p = 92; g.font = `700 ${p}px Mali`; p *= min(1, (W - 196) / g.measureText(w).width); g.font = `700 ${p}px Mali`; g.textAlign = 'left'; g.fillText(w, 146, y + p * .30); g.restore(); }); map.needsUpdate = true; return G; };
  const y0 = .15, y1 = .65, a = .80, skin = (m, e, n = 24) => sheet(G, n, 10, (u, v) => { const y = y0 + (y1 - y0) * v, r = R(y) + e, t = turn + (u - .5) * 2 * a * .47 / max(.40, R(y)); return [sin(t) * r, y, cos(t) * r]; }, m);
  if (bare) { const m = paint('#8fb898', { noline: 1 }); G.glue = []; const bar = (ua, ub, va, vb) => { const q = sheet(G, ceil((ub - ua) * 24) + 1, 8, (u, v) => { const y = y0 + (y1 - y0) * (va + (vb - va) * v), r = R(y) + .030, t = turn + (ua + (ub - ua) * u - .5) * 2 * a * .47 / max(.40, R(y)); return [sin(t) * r, y, cos(t) * r]; }, m); q.castShadow = false; G.glue.push(q); }; bar(0, .035, 0, 1); bar(.965, 1, 0, .62); bar(.035, .965, 0, .05); bar(.035, .70, .95, 1); }
  else { G.paper = skin(paint(0xffffff, { map }), .034); G.write(written); }
  // the light spot sits on the shoulder, clear of the label
  const t = turn + .62, y = .78; G.shine.position.set(sin(t) * (R(y) - .012), y, cos(t) * (R(y) - .012)); G.shine.scale.multiplyScalar(.72); G.shine.rotation.set(-.55, t, .2); return G; }
