# ตอนที่ 10: โอสถลำดับ 9 นักปรุงยา (ด้านดี) "ห้องที่สวยที่สุดในบ้าน"

5:04, 36 shots, 12 pictures a second throughout. Hazel can see that people are ill and can make most medicines, and she is the one person in the room the poison does not touch. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| A queue that knows it will be scolded | strength: her medicine works |
| Seven colours, and "this recipe needs fixing" | the potion itself, as the novel describes it |
| Gus, herself, the geranium | strengths: general health, plants, poison resistance |
| Cured at night, ill in the morning, twice | she treats the boy, not the cause |
| Eli on Thursdays | weakness: a last-stage illness can only be eased |
| A chair, a plant, one night | how to use it: watch before adding a dose |
| She is the only one still bright | the strength that hides the danger |
| She carries him out, then tears the paper down | what she learned |

Every line about the power points at a row of `../plans/moon-powers.md`, with its source (rule 49). Victorian green paper and arsenic: the narration says historians still argue about how ill it made people. Invented for the film: the characters, the shop, the house and the events.

## How the pictures are made

Rules: `../DIRECTOR.md`. Everything on screen is in `models.json` and has an approved card in `../cards.json`. `kit.js` works in metres: the room (`../lib/anime/pipsroom.js`), the shop (`shop.js`), bottles and potions (`remedy.js`), the geranium (`potplant.js`), auras (`aura.js`). Hazel, Pip, Mrs Harrow, Dr Pierce, Hattie and Gus are 3D; dragging the chair, carrying Pip and tearing paper are 2D (`../lib/draw2d/hazelmove.js`). `FIT` in `kit.js` keeps arms clear of wider clothes: three moments of every shot were measured with `../lib/anime/clash.js`, and nothing passed through or bent the wrong way (rules 15ก, 15ข).

## Build

`audio/cuts.py`, `node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR`, `pages.sh DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py WHISPER.json OUT.srt`. Check frames with `node render.cjs stills DIR 1.5,30`.

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT). Effects: FSD50K / Freesound, CC0 only.
