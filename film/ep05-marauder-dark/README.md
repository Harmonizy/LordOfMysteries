# ตอนที่ 5: โอสถลำดับ 9 นักจารกรรม (ด้านมืด)

3:33, 26 shots. Follows episode 4: the gold tooth Mira does not remember taking. Text: `audio/script.json`.

## What the story has to prove

| Beat | Shows |
|---|---|
| Her shadow robs the shelf while she smiles | the habit works without her |
| The mask and the biting flask | a potion has a temper; act the part, never forget it is a part |
| Ring = 2 pounds = 40 soli = 8 weeks' rent | why anyone would go on |
| Three excuses; a street of price tags | the slide: gifts first, then people stop being people |
| The clockmaker's watch is in her own bag | she took what she values most |
| The pawnbroker is arrested | worst weakness: a thief nobody can catch gets somebody else caught |
| 23 things carried back; one ring lost | the hardest use of the power, and what cannot be undone |
| The watch under the pillow | a lie that works too well: Swindler, Sequence 8 |
| Bells on her wrists, gone by morning | it is not over |

Invented for the film: all characters and events, and the sleepwalking thefts. From the novel: acting out a potion's role to digest it, and losing control to it; quick hands, night vision, sensing valuables; Swindler as Sequence 8. Money follows `../money-th.md`.

## Hands

`../lib/figure/figure.js` now limits every wrist (about 43 degrees of fold, 17 of tilt, 89 of forearm roll) and every elbow, and swings the elbow round to help. Episode 4 was rendered before this, so a new render of it will differ slightly in the hands. `face.js` also drew one stray line beside open mouths and no outline round them; both are fixed.

## Build

As episode 4: `render.sh OUT_DIR`, `audio/score.py`, `audio/mix.py`, `assemble.py`; subtitles with `srt.py`. `cast.js` and `colour.js` build on episode 4's; s14 and s06 use its paper theatre.
