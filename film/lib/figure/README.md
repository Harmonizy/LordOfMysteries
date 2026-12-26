# Figures

Rigged people for the films, used through `person(who, options)` in `figure.js`.

- Body, hands, suit and skeleton: MakeHuman data, CC0 (`LICENSE-makehuman.txt`), read from the npm package `ara3d-data`. `build.py` turns it into `dbl.bin` (Noah), `eleg.bin` (the customer) and `mira.bin` (Mira, built with `FIG=f`).
- Face: the painted semi-real face from `style-tests/lib/man3d.js`. Hair, scarf, spectacles and hat are built in `figure.js`.
- `L.to(x, y, z, elbow, { f, p, tip })` places a wrist (or the index fingertip), with the fingers along `f` and the palm toward `p`. `curl(k)` and `point(k)` shape the hand.
