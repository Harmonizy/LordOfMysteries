// Smoke and dust as one body of air: puffs that trail back to where they came from, melted together, then pushed in and out by noise that drifts through them.
// The noise is large and round while the smoke is young; as it ages, noise stretched along the flow eats it into streaks. Shading comes from the calm shape, the edge from the noisy one.
import { THREE, paint, add } from './look.js'; import { noise, limb, melt, skin, smax, rnd, ss, lerp, sin, cos, min, max, abs, exp, PI } from './sculpt.js';
/** Round heads with creases between them: |noise|, one size and a smaller one riding on it. */
const billow = (x, y, z) => min(.5, abs(noise(x, y, z))) * 2 + min(.5, abs(noise(x * 1.9 + 7, y * 1.9, z * 1.9))) * .7;
/** Dust thrown up by a blow. u seconds since, n puffs, v speed, r size, up height; disp 0 leaves the noise out. */
export function dust(u, { n = 24, v = 2.0, r = .165, up = .85, col = '#f1e7d2', seed = 0, disp = 1, cell = .022 } = {}) {
  const g = new THREE.Group(); if (u <= 0 || u > 2.5) return g; const P = [], old = ss(.55, 2.3, u), go = (k, i) => { const a = i * 2.4 + .8 * rnd(i + seed), q = Math.sqrt((i + .5) / n), s = v * q * (.75 + .35 * rnd(i + 6 + seed)) * (1 - exp(-k * 2.6)) / 2.2, hi = (1 - q * .75) * up * (.6 + .6 * rnd(i * 1.7 + 3 + seed)) * (1 - exp(-k * 3)); return [cos(a) * s, .07 + hi * .75 + .06 * k * (1 - q), sin(a) * s * .7]; };
  for (let i = 0; i < n; i++) { const q = r * (.6 + .75 * rnd(i * 2.3 + 8 + seed)) * min(1, .35 + u * 5) * (1 + u * .30) * (1 - .35 * old), a = go(u, i), b = [a[0] * .45, a[1] * .5, a[2] * .45]; P.push([limb(a, b, q, q * .4 * (1 - old)), .06]); }
  const f0 = melt(P), f = (x, y, z) => smax(f0(x, y, z), -y, .05), A = .07 * min(1, .3 + u * 3), dr = u * .35, bump = (x, y, z) => A * (1 - .5 * old) * (billow(x * 3.1, y * 3.1 - dr, z * 3.1) - .62), F = (x, y, z) => { const d = f(x, y, z); if (d > .2) return d; const w = .10 * noise(x * 2.2, y * 2.2, z * 2.2 + 5); return smax(d - bump(x, y, z) + (old ? .30 * old * (.18 + max(0, noise(x * 1.5 + 4 - u * .3, (y + w) * 8.5, z * 1.5) + .25) * 1.15) : 0), -y, .02); };
  const m = add(g, skin(disp ? F : f, [-1.4, -.06, -1.1], [1.4, 1.3, 1.1], cell, { slack: 2.2, nf: disp ? (x, y, z) => f(x, y, z) - .6 * bump(x, y, z) : undefined }), paint(col)); m.receiveShadow = false; m.castShadow = old < .35; return g;
}
/** Rising smoke from a chimney, a candle or a pipe, t seconds in: two strands that wind round each other and open out. */
export function plume(t, { h = 1.75, r0 = .022, r1 = .15, col = '#d9d4cc', seed = 0, cell = .02 } = {}) {
  const g = new THREE.Group(), P = [], n = 26, at = (u, k) => { const w = u ** 1.1, a = u * 7.5 - t * 2.1 + k * PI + seed, sway = .20 * w * sin(u * 3.4 - t * 1.1 + seed); return [sway + .15 * w * cos(a) + .16 * u * u, u * h, .13 * w * sin(a)]; }, rad = (u, k) => lerp(r0, r1, u ** 1.2) * (.72 + .5 * sin(u * 9 - t * 2.6 + k * 2.2)) * (k ? .72 : 1) * (1 - .9 * ss(.72, 1, u - .04 * k));
  for (let k = 0; k < 2; k++) for (let i = 0; i < n; i++) P.push([limb(at(i / n, k), at((i + 1) / n, k), max(.004, rad(i / n, k)), max(.004, rad((i + 1) / n, k))), .05]); const f = melt(P), F = (x, y, z) => { const d = f(x, y, z), u = y / h; if (d > .15) return d; return d - .06 * min(1, u * 1.2) * (billow(x * 3, y * 2.0 - t * .9, z * 3) - .6) + .10 * ss(.5, 1, u) * max(0, noise(x * 6, y * 1.6 - t * .9, z * 6) + .2); };
  add(g, skin(F, [-.7, 0, -.45], [.9, h + .2, .45], cell, { slack: 2.2, nf: f }), paint(col)).receiveShadow = false; return g;
}
