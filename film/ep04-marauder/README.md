# ตอนที่ 4 — โอสถลำดับ 9 นักจารกรรม (ด้านดี) — แผน

Not rendered yet. Text: `audio/script.json`. Character sheet: `mira-sheet.jpg`.

## Mira

`person('mira')` in `../lib/figure`. Outline: oversized cap worn askew, hooked side tail, cape long and pointed on one side, hoop of lock picks at the hip. Colour: sapphire blue, from the sapphire in the potion. In this film blue belongs to her and to the potion only; red is kept for danger. No monocle: that belongs to Amon.

## What the story has to prove

| Beat | Shows |
|---|---|
| Three locks open at once | strength: hands |
| The bell thread in the dark | strength: night vision |
| Value sense, about 10 m | strength; and its limit: that something is there, not where |
| Gold tooth, silent watch | weakness: it knows price, not worth |
| The pawnbroker has a gun | weakness: nothing to win a direct fight with |
| Three nights of watching | how to use it: study habits before hands |
| The six rounds are already in her hand | how to win: steal what the opponent fights with |
| Pawn scales | summary; at this Sequence only objects can be stolen, not powers |

Shot starts are in `shots.json`, narration cuts in `audio/cuts.json`. Faces of the cast: `faces.jpg`.

## What is from the novel and what is not

- From the wiki: the supplementary ingredients, the colour and bitter taste, quick hands, night vision, sensing valuables within about ten metres without the exact place, Swindler as Sequence 8.
- Invented: Mira, the clockmaker, the pawnbroker, the manicure joke, that the watch is too cheap to be sensed, the gun and the stolen rounds, "weak in a direct fight" (our reading: the pages list no attack power), and the unnoticed theft that leads to the next film.
- Money follows `../money-th.md`.
- Sources: [Abilities](https://lordofmysteries.wiki.gg/wiki/Error_Pathway/Abilities), [Advancement](https://lordofmysteries.wiki.gg/wiki/Error_Pathway/Advancement).

## Build

```bash
bash film/ep04-marauder/render.sh OUT_DIR          # 33 shots, about 1 frame per second on 4 cores
python3 film/ep04-marauder/audio/score.py STEMS
python3 film/ep04-marauder/audio/mix.py VOICE.wav STEMS FX_DIR MIX.wav
python3 film/ep04-marauder/assemble.py OUT_DIR MIX.wav FILM.mp4
```

`cast.js` holds the 3D cast and props, `paper.js` the paper theatre (s07, s10), `colour.js` the semi-real colour look (s05, s26, s27). Sound effects are CC0 clips from FSD50K; the numbers in `mix.py` are Freesound ids.
