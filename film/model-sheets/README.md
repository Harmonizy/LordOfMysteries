# Model sheets

What a new model looks like before it may be used in a film (`../DIRECTOR.md`, rule 40). **Approved:** the lion, dust and rising smoke (the director: "ผ่านทั้งสองแบบ"). No film uses them yet. Still to be designed before a script may ask for them: the lion running and leaping, and both models in the paper and fog styles.

- `lion-compare.jpg`, `lion-sheet.jpg`, `smoke-compare.jpg`: the sheets. `old.js` holds the models of ep08 and ep09, only for comparing.
- Models: `../lib/anime/lion.js`, `../lib/anime/smoke.js`, sculpted with `../lib/anime/sculpt.js` (distance fields, noise displacement, surface nets).
- Draw them again: `node render.cjs OUTDIR compare design smoke`, and `motion:0` … `motion:59` for the 12 fps test.

**Approved:** the terraced houses of Tingen (rule 42, P6; the director: "บ้านแถวผ่าน"). No film uses them yet. Still to be designed before a script may ask for them: the backs and the insides of the houses, and the houses in the paper and fog styles.

- `terrace.jpg` (six houses), `terrace-steps.jpg` (mass, split, parts, wear), `terrace-outline.jpg` (silhouettes), `terrace-street.jpg` (day, night, manga, and a street grown from one number).
- Rules: `../lib/anime/terrace.js`. `house(spec)` in metres, `street(n, seed)`, `road(len)`; the same spec always gives the same house. Important places still need a landmark feature of their own (P5).
- Draw them again: `node render.cjs OUTDIR terrace steps outline street:day street:night street:manga street:seed`.

**Study (led to rule 43):** physically based materials in our print styles. `pbr-study.jpg` (today's paint, plain PBR, PBR reduced to print tones) and `pbr-turn.jpg` (highlights while the camera moves). Code: `pbr.js`; films use the library below instead. Draw again: `node render.cjs OUTDIR pbr pbrturn`.

**Approved:** the material library (rule 43, M6; the director: "คลังวัสดุผ่าน"). No film uses it yet. Every prop made of these materials still needs its own sheet (rule 40).

- `stuff-sheet.jpg` (ten materials, six looks) and `stuff-turn.mp4` (camera swinging round, 12 fps, four seconds played twice).
- Code: `../lib/anime/stuff.js`. `stuff('brass')` gives the material; `scene.environment = room(renderer, lights)` gives it the shot's own windows and lamps to reflect.
- `pbr.js` and the `pbr-*` pictures are the earlier study, only for comparing. Still to be designed: wet stone and puddles, silk.
- Draw again: `node render.cjs OUTDIR stuff`, and `stuffturn:0` … `stuffturn:47`.

**Study (led to rule 44):** shadow mapping in our print styles. `shadow-study.jpg`: size of the shadow frame, bias, edge, and lamps that throw shadows. Code: `shadow.js`; films use `lamp.js` below instead. Moving the middle of the shadow frame during a shot changes 0.10 to 0.20 % of the pixels per frame with nothing else moving (`shadowslide:0` … `:5`); snapping it to whole texels still left jumps, a frame locked for the whole shot has none. Draw again: `node render.cjs OUTDIR shadow`.

**Approved:** the hand lantern and lamps that throw shadows (rule 44; the director: "ตะเกียงและเงาผ่าน"). No film uses them yet. Still to be tested before a script may ask for it: a figure carrying the lantern in the hand.

- `lantern-sheet.jpg` (sides, out, looks, next to Finn) and `lamp-move.mp4` (12 fps, 5 s: swinging, breathing flame, the shadow that comes before the boy, the swing in manga).
- Code: `../lib/anime/lamp.js`. `lantern()`, `glow()` for any other lamp, `flicker(t)`. Draw with `{ fit: 1, sunk: .1 }`; both default to what the old films used.
- Heads threw no shadow in ep06 to ep09 (switched off in `cast.js`, so that hair would not shade the face). New films call `figure.headShadow()` once: the head shades walls and floors, never the face.
- Draw again: `node render.cjs OUTDIR lantern`, and `lampmove:0` … `lampmove:59`.

**Study (led to rule 45):** water. `water-study.jpg` adds one layer at a time to a flood and to puddles after rain. Draw again: `node render.cjs OUTDIR water`.

**Approved:** the water library (rule 45; the director: "น้ำผ่าน"). No film uses it yet.

- `water-move.mp4` (12 fps, 5 s): camera moving past puddles, a boy seen only in the mirror, wading in engraving and in manga.
- Code: `../lib/anime/water.js`. `pool()` makes the water, `wet()` draws a scene with it (`only`: seen in the mirror alone). `u` is scene units per metre, for films.
- In fog, draw with `warm: 1` (`look.js`): lamp light keeps its colour instead of turning yellow-green. Off by default, so ep06 to ep09 draw the same.
- Draw again: `watermove:0` … `watermove:59`, or one panel with `watermove:30,1`.

**Study (led to rule 46):** things that glow (emissive). `emissive-study.jpg` adds one layer at a time: paint, glow, halo, light on what is around. Draw again: `node render.cjs OUTDIR emissive`.

- `look.js`: `halo` (pixels, 0 = off) spreads light around glowing things and point lights in every style; `hue: 1` lets a lamp colour what it lights. Both are off by default, so ep06 to ep09 draw the same.
- `lamp.js`: `glow({ tint, halo, fade })`. `fade: 2` keeps a small lamp's light close to it.
- `cast.js`: the neck was always lit and shone in the dark; `headShadow()` now lets it go dark too.

**Approved:** the colours of light and the small lights (rule 46; the director: "แสงผ่าน"). No film uses them yet.

- `light-colours.jpg`: six colours, each with one meaning (`TINT` in `../lib/anime/lamp.js`), in three styles. fire, moon and door are as in ep06 to ep09; spirit, sun and dream are our own choice, not taken from the novel.
- `glow-move.mp4` (12 fps, 5 s): a spirit passes the face, a lantern is lit, the street lights come on, fire gives way to the door.
- Code: `spark(name)` in `lamp.js`. Draw again: `tints`, and `glowmove:0` … `glowmove:59`, or one panel with `glowmove:30,1`.

**Study (led to rule 47):** small flying things (particles). `bits-study.jpg` adds one step at a time (loose random, a life, forces, placed for the picture) to embers, dust in lamp light, rain and spirit lights; `bits-study.mp4` (12 fps, 4 s) shows them moving. Draw again: `bits`.

**Approved:** the particle library, `../lib/anime/bits.js` (rule 47; the director: "อนุภาคผ่าน"). No film uses it yet: `embers`, `motes` (dust), `rain`, `gather` (spirit lights), and `keepClear` which thins them out in front of a face or a sign. `bits-move.mp4` (12 fps, 5 s) shows all four; `bits-study.jpg` and `bits-study.mp4` are the earlier study, before the fixes. Draw again: `bitsmove:0` … `bitsmove:59`.

**Study (led to rule 48):** bloom and colour grading. `grade-study.jpg`: bloom on everything against bloom only from lamps (`only: 1`), then one main grade and three moods (gloom, solemn, dread) in three styles. Code: `../lib/anime/grade.js` and the `grade` option in `look.js`, off by default. Draw again: `grade`.

**Approved:** the grade, `../lib/anime/grade.js` (rule 48; the director: "โทนสีผ่าน"). No film uses it yet: `GRADE` (base, gloom, solemn, dread), `mood(from, to, u)` for a change along with an event, and `hold: [figure]` in `draw()` so a person keeps their own colours. `grade-moods.jpg` is the study sheet after the fixes (`grade-study.jpg` is before); `grade-move.mp4` (12 fps, 5 s) shows windows going dark (gloom), a holy light (solemn), a cut (dread) and a lantern that sinks and comes back. Draw again: `grade`, and `grademove:0` … `grademove:59`.

**Approved ("ผ่านทั้งหมด"):** Hazel in 3D, redrawn as a beautiful character (rule 13ก), `hazel-3d.jpg` (card 1 of the Hazel film). `person('hazel')` in `../lib/anime/cast.js`; poses `G.hold()` (flask in her left hand), `G.sip()` (tasting), `G.sit()` (seat height `G.seat`), `G.sit(false)` or `walk()` after it to stand. Walking is not on the sheet: moving shots are 2D (rule 36). Draw again: `hazel`.

**Approved ("ผ่านทั้งหมด"):** Pip ill in bed, `pip-ill.jpg` (card 3 of the Hazel film), and his room with the green paper, `pips-room.jpg` (cards 6 and 7). Code: `../lib/anime/pipsroom.js` (`pipsRoom({ torn, damp, night, hide, front })`, `tuckIn(pip, k, { turn, hand })`, `powder(t)`), and `bare()` and `pale()` on `person('pip')`, off by default. Under the lantern his blue cup prints grey: light it for the shots where its colour matters. `watch(hazel)`, `SEAT()` and `seatOn()` sit her on the chair; after `tuckIn` call `room.bed.hollow(parts(pip).head)` so the pillow gives under his head. Draw again: `pipill`, `room`. Clipping (rule 15ก): `../lib/anime/clash.js`; sheet `clash` tests every pose and prints what cuts what (only the vial necks on her belt may show), sheet `clashlook` shows close-ups.

**Approved ("ท่าเฮเซลผ่าน"):** Hazel's moving poses in 2D, `hazel-move.jpg` (card 2 of the Hazel film). `dragChair`, `carryPip`, `tearPaper` in `../lib/draw2d/hazel.js`.

**Elbows (rule 15ข):** `node cast2d/elbows.cjs` checks everybody's standing pose in 2D, `node cast2d/motion.cjs OUTDIR` every drawing of Hazel's moving poses, and the `clash` sheet the 3D poses. In 2D give an arm `nat: 1`, not `down: 1`, which turns the elbow in towards the body.

**Approved ("หมอเพียร์ซผ่าน"):** Dr Pierce in 3D with his bag, `pierce-3d.jpg` (card 4 of the Hazel film). `person('pierce')` and `medbag()` in `../lib/anime/cast.js`; `G.carry()`, `G.carry(false)`, `G.think()`. Walking and sitting are not on the sheet.

**Approved ("ร้านเฮเซลผ่าน"):** Hazel's shop on Vlad Street, `hazel-shop.jpg` (card 5 of the Hazel film). `../lib/anime/shop.js`: `shopFront()` stands in the terrace, `shop()` is the room behind it, `SHOP.stand` is where she serves. Eight bottle shapes, six herbs. The sign, the prices and the rules on the boards are made up. Paper and fog looks are not on the sheet.

**Approved ("ขวดยาและโอสถผ่าน"):** medicine flask, spoon and the seven-colour potion, `hazel-remedy.jpg` (card 8 of the Hazel film). `../lib/anime/remedy.js`: `medicine()`, `potion()`, `spoon()`, `hung()`; `inHand()` and `dose()` put them in Hazel's hands. Call `settle()` after tipping a vessel: the level stays flat. Feeding Pip, the Sequence 8 potion and the potion's ingredients are not on the sheet.

**Approved ("ต้นไม้ผ่าน"):** the geranium by Pip's bed, alive and dead, `hazel-plant.jpg` (card 9 of the Hazel film). `../lib/anime/potplant.js`: `geranium({ die })` is one continuous death from 0 to 1; `carryPot()` is a new pose of Hazel. By the bed use `POT`, `area: TABLE` and `spread: .12`. The label "ห้ามตาย" is made up.

**Approved ("ทำเลย"):** Spirit Vision and the two Moon tarot pictures (`hazel-sight.jpg`, `hazel-sight.mp4`). `lib/anime/aura.js`: `auras(studio.r).draw(scene, cam, [{ who, h, skip }], t, on)` after `studio.draw`, and `sight(k)` for the look of the world; put the heads or people in `hold`, never a box that reaches the wall. `lib/tarot-moon.js`: `apothecary`, `tamer`. Missing: engraved, manga and paper looks of the light.

**Approved ("การ์ดลุงอีไลผ่าน"):** Eli the clockmaker in 3D, `eli-3d.jpg` (card 1 of Hazel's dark side). `person('eli')`: `rest()`, `mend(k)`, `give(k)`, `loupe(k)`, `pale(k)`. Missing: walking (2D) and lying down.

**Approved ("ร้านลุงอีไลผ่าน"):** Eli's shop and twelve clocks, `eli-shop.jpg` (card 2 of Hazel's dark side). `../lib/anime/elishop.js` and `../lib/anime/clocks.js`. Every clock shows the same time; a clock whose `tick` is not called has stopped. The small round table is the one from Pip's approved room.

**Approved ("นอร่า 3D ผ่าน"):** Nora, Eli's daughter, in 3D, `nora-3d.jpg` (card 3 of Hazel's dark side; the 2D sheet passed: "นอร่าผ่าน"). `person('nora')`: `carry()`, `rest()`, `open(k)`, `sit(false)`; `valise()`. She sits .02 m in front of the middle of a chair, not .15 like the others. Missing: walking (2D), hat off, manga, paper and fog looks. The watch in her hands is the next card.

**Approved ("นาฬิกาผ่าน"):** the watch of Eli's wife, `wife-watch.jpg` (card 4 of Hazel's dark side), the one of ep04 made finer. `../lib/anime/wifewatch.js`: `wifeWatch()`, `watchChain()`, `inPalm(person, watch)` after the person is posed. `tick(s)` moves the red seconds hand; leave it alone and the watch has stopped. Nora's `open(k)` was turned a little so that her palm faces her; her card shows it as it was before.

**Approved ("ขวดผ่าน"):** the flask without a label and the flasks with one, `hazel-label.jpg` (card 5 of Hazel's dark side). `../lib/anime/label.js`: `labelled({ label })`, where `none` leaves only the mark of old glue, `blank` is paper, or a key of `WORDS`; `write(k)` writes it bit by bit. The flask is `medicine()` of `remedy.js`, which looks as before.

**Approved ("สมุดและจดหมายผ่าน"):** Eli's page of twelve recipes and the two letters, `hazel-record.jpg` (card 6 of Hazel's dark side). `../lib/anime/record.js`: `patientBook({ rows, told })`, `bookShut()`, `letter('nora' | 'hazel')`, `envelope(who, { back })`. In her shop: `R.ledger.clear(); R.ledger.add(patientBook())`.

**Approved:** Joss and Gus helped behind their backs, `hazel-secret.jpg` (card 7 of Hazel's dark side), all in 2D. `../lib/draw2d/secretdose.js`: poses `jossHides(g, k)`, `jossHealed`, `gusTired`, `gusDrinks`, `gusLifts`; close-ups `secretDrop(g, k)`, `secretSalve(g, k)`; things `teacup`, `linen`, `salveJar`, `crate`.

**Approved:** Hazel scolds and hides the flask, writes a label, pours the flask away, runs, `hazel-acts.jpg` (card 8 of her dark side). 3D `../lib/anime/hazelacts.js`: `scold(z, flask)`, `writeLabel(z, flask, pen, { top, k })`, `pourOut(z, flask, { tip, top })`, `dipPen`, `inkwell`, `basin`. 2D `../lib/draw2d/hazelrun.js`: `runHazel(g, k)`, `runBehind`, `tooLate`, `watch2d`.

**Approved:** the river harbour in the morning and the paddle steamer, `harbour.jpg` (card 9). `../lib/anime/harbour.js`: `harbour({ gone })`, `leaving(u)` (the steamer with its wake, 0 at the pier, 1 at the bend), `steamer({ turn, t })`, `town()`, `farBank()`; water is `pool(400, 160, RIVER)`. The steamer has the sizes of the [Kingswear Castle](https://paddlesteamers.org/psps-ships/kingswear-castle/technical/): 34.7 m long, 8.5 over the [paddle boxes](https://www.dartmouthrailriver.co.uk/paddle-steamer), wheels 3.0. White of the water must carry the water's mark (`froth`), or an ink line is drawn round it.

**Approved:** the reversed card, the end card and the paper theatre of Hazel's dark side, `dark-card.jpg` (card 10, drawn by `dark-card.sh SCRATCH_DIR`). Card and end card are pages (`dark-card.html`, `dark-end.html`); the film's pages start from them. `../lib/anime/darkpaper.js`: `darkPaper(studio, { hazel, eli, nora }, env)` gives the pieces, `set(g, piece, x, y, scale)` puts one down at its real size: `PEOPLE` (400 pixels a metre) or `THINGS` (2300). Never mix the two scales on one stage.

## Sizes (rule 15ค)

Print them from the models with `WORKERS=1 node render.cjs OUTDIR measure`. 2D: 1 unit = 1 mm. 3D people: `PERSON` = .118 metres per unit, both in `../lib/draw2d/size.js`. Every film from ep11 on uses these. Up to ep10 the scale was .1384, taken from the height of the middle of the head by mistake, so people were 17% too large for the rooms and for what they held; the cards of ep11 drawn before card 8 (eli-shop, label, record) still show that in their room cells, the scenes must not.

| cm | |
|---|---|
| top of hair or hat: Hazel 182 (crown 168), Eli 176, Nora 174, Gus 196, Dr Pierce 199, Finn 164, Pip 131, Hattie 173, Elsie 125 | people |
| flask 12 x 20 with cork, the same in the hand (`flaskIn`), teacup 9, linen roll 6 x 7, salve jar 6, belt vial 5 x 7, crate 52 x 33, basin 32 x 11, inkwell 5, pen 16 | things |
| book open 36 x 25, letter 12.5 x 16, envelope 14 x 9, spoon 19, the wife's watch 5.4, counter 92 high | things |
| `RM.chair(RM.SEAT(z, k))` follows the sitter: its seat is only about 28 high | low; fits her skirt and feet |
