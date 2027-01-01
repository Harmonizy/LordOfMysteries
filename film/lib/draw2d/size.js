// Rule 15ค: real sizes. In every 2D drawing of people 1 unit = 1 millimetre (Hazel: 1830 units, 1.77 m with her bun; Gus: 1960 units, 2.0 m), so a thing is drawn at its size in millimetres and a close-up is at(g, x, y, 0, Z) round everything in it, hands included.
/** Width x height of the things of ep11, in mm. */
export const MM = { teacup: [90, 63], saucer: [138, 15], linen: [60, 70], salveJar: [60, 42], vial: [48, 74], crate: [520, 330] };
/** Height in metres of a 2D person, head to floor with hat or hair, as the 3D model of the same person has it. Joss has no 3D model: by the millimetre rule. */
export const TALL = { hazel: 1.767, gus: 2.02, joss: 1.97, eli: 1.837, nora: 1.808, pierce: 2.111, pip: 1.241 };
/** Metres per drawing unit when a 2D person stands in a 3D room as a picture. */
export const M_PER_UNIT = .001;
