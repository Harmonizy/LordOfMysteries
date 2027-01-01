// Lamps that throw shadows (DIRECTOR.md, rule 44), and the hand lantern. Metres; u = units per metre (films: 9.1).
// Draw with { fit: 1, sunk: .1 }: fit sets the shadow offset from the size of the shadow frame (S5), sunk dims the sky light so the lamp leads (S1).
// Keep focus and reach the same for the whole shot (S4).
import { THREE, V, paint, add, cyl, lathe } from './look.js'; import { stuff } from './stuff.js';
/** Light at a point, all around. full: metres at which it is as bright as the sun; it fades slowly behind that. */
export const glow = ({ power = 1, full = 3, fade = .8, size = 1024, u = 1 } = {}) => { const l = new THREE.PointLight(0xffffff, 1, 0, fade); l.castShadow = true; l.shadow.mapSize.set(size, size); l.shadow.camera.near = .12 * u; l.shadow.camera.far = 30 * u; l.shadow.normalBias = .012 * u; l.shadow.bias = -.002; l.power_ = (k = 1) => { l.intensity = Math.PI * power * k * Math.pow(full * u, fade); return l; }; return l.power_(); };
/** A flame breathes, it does not blink: three slow waves, never more than a tenth. */
export const flicker = (t, seed = 0) => 1 + .045 * Math.sin(t * 5.1 + seed) + .035 * Math.sin(t * 8.3 + seed * 2.1) + .02 * Math.sin(t * 13.7 + seed * .7);
/** Brass hand lantern, 30 cm with its ring. Origin: where the ring hangs. lit 0..1. G.light is the lamp. */
export function lantern({ lit = 1, power = 1, full = 3 } = {}) { const G = new THREE.Group(), b = stuff('brass', { side: THREE.DoubleSide }), y = -.315, L = (p) => lathe(G, p.map(([r, h]) => [r, h + y]), b, 40);
  L([[0, 0], [.075, 0], [.078, .012], [.07, .022], [.066, .05], [.056, .06], [0, .06]]); L([[.064, .205], [.07, .212], [.062, .222], [.034, .25], [.03, .266], [.036, .272], [.02, .285], [0, .287]]); // oil font, chimney cap
  for (let i = 0; i < 4; i++) { const a = Math.PI / 4 + i * Math.PI / 2; cyl(G, .0035, .0035, .15, b, Math.cos(a) * .06, y + .132, Math.sin(a) * .06, 8); } const ring = add(G, new THREE.TorusGeometry(.028, .0035, 8, 28), b, 0, -.01, 0); void ring;
  const gl = lathe(G, [[.044, .06], [.05, .085], [.052, .115], [.051, .15], [.046, .18], [.04, .205]].map(([r, h]) => [r, h + y]), stuff('glass'), 32); gl.renderOrder = 3; cyl(G, .012, .014, .02, b, 0, y + .07, 0, 12);
  if (lit) { for (const [k, c, o] of [[1, '#f0a24a', 0], [.58, '#ffe3a0', .006]]) { const f = lathe(G, [[0, 0], [.009, .004], [.0135, .014], [.012, .026], [.006, .044], [0, .062]].map(([r, h]) => [r * k, h * k]), paint(c, { glow: 1, noline: 1 }), 20); f.position.set(0, y + .078, o); f.scale.setScalar(.7 + .3 * lit); } } G.traverse((o) => { if (o.isMesh) o.castShadow = false; }); G.light = glow({ power: power * lit, full, size: 1024 }); G.light.position.set(0, y + .115, 0); if (lit) G.add(G.light); return G; }
