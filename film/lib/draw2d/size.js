// Rule 15ค: real sizes. In every 2D drawing of people 1 unit = 1 millimetre, so a thing is drawn at its size in millimetres, and a close-up is at(g, x, y, 0, Z) round everything in it, hands included.
/** Width x height of the things of ep11, in mm. */
export const MM = { teacup: [90, 63], saucer: [138, 15], linen: [60, 70], salveJar: [60, 42], vial: [48, 74], crate: [520, 330], watch: [58, 74] };
/** Metres per unit of a 3D person (who is modelled at 118 drawing units to one). Hazel: 1.68 m to the crown, 1.81 m with her bun. The old films used .1384, which makes everyone 17% too large for the rooms and for what they hold; films from ep11 on use this. */
export const PERSON = .118;
/** Metres per drawing unit when a 2D person stands in a 3D room as a picture. */
export const M_PER_UNIT = .001;
