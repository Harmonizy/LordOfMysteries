# Figures

Rigged people for the films, used through `person(who, options)` in `figure.js`.

- Body, hands, suit and skeleton: MakeHuman data, CC0 (`LICENSE-makehuman.txt`), read from the npm package `ara3d-data`. `build.py` turns it into `dbl.bin` (Noah), `eleg.bin` (the customer) and `mira.bin` (Mira, built with `FIG=f`).
- Face: one per person. `face.js` reshapes the skull, jaw, nose and ears and paints eyes, brows, nose and mouth from the numbers in `FACES`; every new character needs an entry there. Test: they must be told apart with hair, hat and beard removed. Noah keeps the first painted face (`style-tests/lib/man3d.js`) for continuity. Hair, scarf, spectacles and hat are built in `figure.js`.
- `L.to(x, y, z, elbow, { f, p, tip })` places a wrist (or the index fingertip), with the fingers along `f` and the palm toward `p`. `curl(k)` and `point(k)` shape the hand.
