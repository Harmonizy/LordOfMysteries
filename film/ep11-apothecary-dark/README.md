# ตอนที่ 11: โอสถลำดับ 9 นักปรุงยา (ด้านมืด) "ขวดที่ไม่มีฉลาก"

5:16, 40 shots, 12 pictures a second throughout. Hazel can ease almost anything and can see that it is not enough. She never tells a lie; she only stops telling. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| Gus's tea, Joss's bandage | strengths: strength for a while, stopping blood; used without asking |
| Eli, last stage | weakness: a Nine can only ease it or slow it |
| The loudest scolding of her life | her own rule ("if she scolds, you will be fine") becomes the lie |
| Twelve recipes, twelve empty boxes | the medicine works, his light still fades: easing hides the truth |
| The letter; "get well first" | what the silence costs |
| A tick in a shop without a clock | hearing things: the first warning of losing control, tied to the drinker's mind |
| Dr Pierce: "does he know?" | she has argued all her life and has no argument |
| She runs, and is too late | no bottle helps with this |
| The label; the chair | how to use it: say first what it cannot do |
| Nora opens the lid | what the watch was for |

Every line about the power points at a row of `../plans/moon-powers.md`, with its source (rule 49); H1 and H2 there are the real history (medical ethics before and after 1847). Invented for the film: the characters, the shop, the houses and the events. The boat and where it goes have no name, because no source was found for one from Tingen.

## How the pictures are made

Rules: `../DIRECTOR.md`. Everything on screen is in `models.json` and has an approved card in `../cards.json`. `kit.js` starts from ep10's and works in metres: Hazel's shop, Eli's room, the pier and the boat, the watch, the book and the letter. Running, Joss and Gus are 2D (`../lib/draw2d`). `../check-body.cjs` measures three moments of every shot.

## Build

`audio/cuts.py`, `node render.cjs plan > DIR/plan.json`, `node render.cjs film DIR`, `pages.sh DIR`, `audio/score.py STEMS`, `audio/mix.py VOICE STEMS FX OUT.wav`, `assemble.py DIR OUT.wav OUT.mp4`, `srt.py WHISPER.json OUT.srt`. Check frames with `node render.cjs stills DIR 1.5,30`.

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT). Effects: FSD50K / Freesound, CC0 only.
