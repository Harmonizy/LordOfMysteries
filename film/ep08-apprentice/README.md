# ตอนที่ 8: โอสถลำดับ 9 ผู้ฝึกหัด (ด้านดี)

4:39, 36 shots, 12 pictures a second throughout. Finn can leave any room in the world; the film is about the one he does not leave. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| A knock on a wall, a head coming out of it | what the power looks like |
| Costume trunk, lion cage, the manager's bath | strength: any ordinary lock |
| Rubble does not open, a wall does | weakness: it must still be something people call a wall |
| Round by the bakery cellar | how to use it: go round, not at it |
| Straight through five houses | strength: the shortest way |
| Her hand stays on the other side | weakness: one person only |
| Elsie in the trunk, and the wall is not that stupid | the loophole does not work |
| Tapping for a hollow brick, an iron door | he uses what he knows about doors, not the power |
| He counts to a hundred instead of promising | what he learned |

Rules of the power follow the novel's wiki (Door pathway). Invented for the film: all characters, the circus, both shops and the events.

## How the pictures are made

Rules: `../DIRECTOR.md`. Built on `../ep07-monster-dark/kit.js`; `kit.js` here adds the door of light (`gate`), the circus, two cellars with one wall between them (`twin`), houses cut open (`row`) and the props. Finn and Elsie are 3D (`../lib/anime/cast.js`) when they stand and talk, 2D figures when they run or fall.

Faceless extras come from `../lib/draw2d/crowd.js`: sixty people written out by hand. `folk(n)` stops the render if the same person, or two who look alike, are in one scene, or if someone from one scene turns up in another. See them all: `../supporting-cast/crowd.html`.

## Build

`audio/cuts.py`, `node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR SHOT...` (every shot without a page), `pages.sh DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py WHISPER.json OUT.srt`. Check frames with `node render.cjs stills DIR 1.5,30`.

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT). Effects: FSD50K / Freesound, CC0 only.
