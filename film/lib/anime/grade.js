// The colour grade (rule 48): one main grade for every film and three moods that leave it. Give one to draw() as `grade`, and the people on screen as `hold`, so they keep their own colours (G5).
// sh is added to the dark parts, hi multiplies the bright ones, sat = colour strength, con = contrast, gain = brightness, keep 1 = lamps, powers and the light round them keep the colour that carries their meaning.
export const GRADE = {
  base: { sh: [.004, .012, .040], hi: [1.03, 1, .94], sat: .94, con: 1.05, gain: 1, keep: 1 },
  gloom: { sh: [.020, .032, .050], hi: [.95, .99, 1], sat: .48, con: .90, gain: .86, keep: 1 },
  solemn: { sh: [.020, .006, .085], hi: [1.07, 1, .80], sat: .92, con: 1.18, gain: .96, keep: 1 },
  dread: { sh: [.012, .046, .034], hi: [1, 1.02, .80], sat: .50, con: 1.20, gain: .78, keep: 1 } };
/** From one grade to another, u = 0..1. Only on a cut (0 or 1) or along with something that happens in the picture (G6). */
export const mood = (a, b, u) => { const A = GRADE[a], B = GRADE[b], k = Math.max(0, Math.min(1, u)), m = (p, q) => p + (q - p) * k; return Object.fromEntries(Object.keys(A).map((n) => [n, Array.isArray(A[n]) ? A[n].map((p, i) => m(p, B[n][i])) : m(A[n], B[n])])); };
