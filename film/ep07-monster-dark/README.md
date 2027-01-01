# ตอนที่ 7: โอสถลำดับ 9 สัตว์ประหลาด (ด้านมืด)

4:09, 38 shots, 12 pictures a second throughout. The power works as well as it did in `../ep06-monster`; what fails is how Nyx uses it. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| Dice in the Evil Dragon Bar: she skips the dangerous throw | strength, turned to money |
| The whisper on the way home is her own mouth | cost of using it |
| A vision that comes is a warning; one that is forced has a price | the rule of use (the bleeding eyes are from the novel) |
| "Beware of stairs", so Gus takes the ladder | weakness: accurate, never complete |
| Twenty looks a day; what has happened and what has not get mixed | weakness: overuse |
| Three days, three excuses | the real fault |
| She stands exactly where the vision put her | it never said she could not help, only that she did not |
| Every direction is cold | a warning is no use to someone who is late |
| Pip gives back five pence | what a warning is worth |
| Liquid grey, ice-cold | Robot, Sequence 8: she drinks to stop feeling |

Invented for the film: all characters, the house and the fire. Money follows `../money-th.md` (1 gold pound = 20 soli = 240 pence).

## How the pictures are made

Rules: `../DIRECTOR.md`. Standing and talking are 3D. Running, falling and crowds are 2D figures (`kit.js`: `doll`, `runner`) standing on alpha-tested planes inside the 3D sets, so one print shader finishes both. Extras have no faces. `pages/` holds the tarot cards, the bottles and the end card, made with the same code as Noah's and Mira's films.

## Build

`node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR SHOT...` (every shot without a page), `pages.sh DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py WHISPER.json OUT.srt`. Check frames with `node render.cjs stills DIR 1.5,30`.

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT). Effects: FSD50K / Freesound, CC0 only.
