# ตอนที่ 6: โอสถลำดับ 9 สัตว์ประหลาด (ด้านดี)

4:13, 54 shots, 12 pictures a second throughout. Nyx works in the Tingen telegraph office and sees 8.17 before it happens. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| Thanks, dodges and pities people too early | what the power looks like from outside |
| A vision with no name and no address | weakness: never the whole picture |
| "Has it got a stamp?" | weakness: nobody believes it |
| Ask where the things are, not what will happen | how to use it |
| Ducks a ladder, stops for a carriage, eyes shut | strength: the body knows first |
| Looks deeper, and something looks back | weakness: the more you look, the worse it gets |
| A telegram promising 1 gold pound each | people believe paper |
| Left is cold, right is not | fear used as a compass |
| The vision's frame, then what stood outside it | seeing the future is not seeing all of it |
| Liquid grey, almost solid | Robot, Sequence 8 |

Invented for the film: all characters and events. From the novel: the potion's look and ingredients, heightened spirituality, visions and danger sense, the danger of seeing what should not be seen, and the next two names. Money follows `../money-th.md`.

## Print styles, by function

Engraving = the story. News collage = clues. Manga = jokes and dodges. Gold card = potion and sequence. Paper theatre = sums and comparisons. Fog = visions. Each is its own way of drawing the same 3D scene (`../lib/anime/look.js`), not a filter over one picture.

## Build

`node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py`. `shots.js` is the direction: camera, light, staging and style for each shot; `world.js` holds sets, props and poses. `node render.cjs stills DIR 1.5,30` checks frames. `look.cjs` tests a set.
