# Model sheets

What a new model looks like before it may be used in a film (`../DIRECTOR.md`, rule 40). **Waiting for approval:** the lion, dust and rising smoke. No film uses them yet.

- `lion-compare.jpg`, `lion-sheet.jpg`, `smoke-compare.jpg`: the sheets. `old.js` holds the models of ep08 and ep09, only for comparing.
- Models: `../lib/anime/lion.js`, `../lib/anime/smoke.js`, sculpted with `../lib/anime/sculpt.js` (distance fields, noise displacement, surface nets).
- Draw them again: `node render.cjs OUTDIR compare design smoke`, and `motion:0` … `motion:59` for the 12 fps test.
