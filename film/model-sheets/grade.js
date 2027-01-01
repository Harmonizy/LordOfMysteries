// Study only, no film uses it: one grade for the whole story and three moods that leave it. sh is added to the dark parts, hi multiplies the bright ones,
// sat colour strength, con contrast, gain brightness, keep 1 = lamps and powers keep the colour that carries their meaning (rule 46, E3).
export const GRADE = {
  base: { sh: [.004, .012, .040], hi: [1.03, 1, .94], sat: .94, con: 1.05, gain: 1 },
  gloom: { sh: [.020, .032, .050], hi: [.95, .99, 1], sat: .48, con: .86, gain: .88 },
  solemn: { sh: [.020, .006, .085], hi: [1.07, 1, .80], sat: .92, con: 1.18, gain: .94 },
  dread: { sh: [.004, .034, .020], hi: [1, 1.02, .78], sat: .50, con: 1.34, gain: .76 } };
