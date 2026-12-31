# ตอนที่ 9: โอสถลำดับ 9 ผู้ฝึกหัด (ด้านมืด)

4:32, 35 shots, 12 pictures a second throughout. The same potion and the same boy as `../ep08-apprentice`. This time he uses the door to leave, and somebody else is always still in the room. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| A broken plate, an empty chair | what a person with a door does when he is blamed |
| Pie 8 pence, ginger beer 4 pence, one soli; the coachman pays | his door takes one person, so whoever stays pays |
| The sign, the letters, the manager | it becomes a habit |
| His door closes by itself, the lock he opened does not | weakness: what he opens stays open, for everyone |
| Elsie waits hours in the same cellar | the cost lands on whoever trusts him |
| "I'll get help" | a plan and an exit look the same |
| Ward goes down with one sandwich | courage needs no power |
| "Somebody left a door open" | mirrors "the door opened by itself" in the good side |
| A room with no door | nobody to run from, nobody to come home to |
| Knocking on Elsie's door | the one door he cannot open himself |

How to use it: if you open something, stay and close it. Rules of the power follow the novel's wiki (Door pathway). Invented for the film: all characters, the circus and the events. The Evil Dragon Bar is in the novel.

## How the pictures are made

Rules: `../DIRECTOR.md`. Built on `../ep08-apprentice/kit.js` and the helpers in its `shots.js`; `kit.js` here adds the wagon, the dining chair, the sandwich, Elsie's house, the room without a door and a paler lion for manga pages.

## Build

`audio/cuts.py`, `node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR SHOT...` (every shot without a page), `pages.sh DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py WHISPER.json OUT.srt`. Check frames with `node render.cjs stills DIR 1.5,30`.

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT). Effects: FSD50K / Freesound, CC0 only; the police whistle is synthesised in `mix.py`.
