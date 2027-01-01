// Hands. Local space: the wrist at (0, 0), fingers towards +y, thumb on -x; about 165 long beside a head of 330. m = -1 mirrors.
import { ink, fill, tube, at, spline, trace, sin, cos, PI } from './pen.js';
const LEN = [66, 76, 70, 54], WID = [20, 21, 20, 17], X = [-26, -8, 10, 27], BY = [78, 82, 79, 71];
/** p: relax | open | point | fist | pinch. */
export function hand(g, x, y, ang, m, p, { skin, sh }, s = 1) { at(g, x, y, ang, [m * s, s], () => {
  const chain = (i, spread, bend, len = 1, w = WID[i]) => { let a = spread, q = [[X[i], BY[i] - 16], [X[i] + sin(a) * 4, BY[i]]], c = q[1]; for (const f of [.42, .33, .25]) { c = [c[0] + sin(a) * LEN[i] * f * len, c[1] + cos(a) * LEN[i] * f * len]; q.push(c); a += bend; } return tube(g, q, [w * 1.04, w, w * .95, w * .80], skin, sh, { lw: 3.2, cap: 1, side: -1, k: -.2 }); };
  const palm = [[-22, -10], [-33, 26], [-38, 56], [-37, 82], [-14, 90], [12, 88], [36, 78], [38, 50], [29, 18], [22, -10]];
  const base = () => { fill(g, palm, skin); g.save(); trace(g, spline(palm, true)); g.clip(); fill(g, [[14, -14], [18, 30], [14, 62], [24, 96], [60, 90], [50, -14]], sh); g.restore(); ink(g, palm.slice(6), 3.6); ink(g, [[-22, -10], [-32, 22]], 3.6); };
  const thumb = (a, b, w = 22) => tube(g, [[-22, 24], [-36, 46], a, b], [30, 26, w, w * .74], skin, sh, { lw: 3.4, cap: 1, k: -.3 });
  if (p === 'fist' || p === 'point') { base(); if (p === 'point') chain(0, -.03, 0, 1.06); for (let i = p === 'point' ? 1 : 0; i < 4; i++) tube(g, [[X[i], 58], [X[i], 76], [X[i] * .96, 96 - (i === 3 ? 6 : 0)]], [18, 20, 19], skin, sh, { lw: 3.2, cap: 1, k: -.3 }); for (let i = p === 'point' ? 1 : 0; i < 4; i++) ink(g, [[X[i] - 7, 70], [X[i] + 6, 70]], 1.8, '#8a5f60'); tube(g, [[-34, 36], [-40, 54], [-22, 64], [2, 66]], [26, 25, 22, 18], skin, sh, { lw: 3.4, cap: 1, k: -.3 }); }
  else if (p === 'pinch') { for (const i of [3, 2, 1]) chain(i, -.05 - .05 * (3 - i), -.42, .82); base(); chain(0, -.12, -.36, .92); thumb([-47, 78], [-46, 104]); }
  else if (p === 'open') { for (const i of [3, 2, 1, 0]) chain(i, [-.20, -.05, .09, .27][i], .02); base(); thumb([-62, 62], [-82, 82]); ink(g, [[-20, 40], [-4, 60], [0, 78]], 2, '#a5757000'.slice(0, 7)); }
  else { for (const i of [3, 2, 1, 0]) chain(i, [-.06, -.03, .01, .06][i], [-.16, -.18, -.20, -.22][i], .94); base(); thumb([-44, 70], [-40, 98]); }
}); }
