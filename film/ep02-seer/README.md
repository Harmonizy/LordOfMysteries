# ตอนที่ 2 — โอสถลำดับ 9 นักทำนาย (ด้านดี)

Noah, three days into the Seer potion, finds a lost girl in Tingen with a pendulum, a cane, a dream and a penny. 3:47, 1080p, 24 fps, 26 shots. Next film: the same power, badly used (`../ep03-seer-dark/audio/script.json`, draft).

## Files

- `shots.json`: start of every shot in seconds. `shots/*.js`: one scene each. `cast.js`: people, props and sets, shared with the next film. `card.js`: the gold cards.
- `pages.py` writes one HTML page per shot (generated, not committed); `render.sh OUT_DIR [shot ...]` renders them.
- `audio/script.json` narration text, `audio/voice.py` takes, `audio/cuts.json` which part of the take plays where, `audio/score.py` score, `audio/mix.py` mix.
- `assemble.py SHOTS_DIR MIX.wav OUT.mp4` grades and joins. `srt.py WHISPER.json OUT.srt` writes `seer-good-th.srt`.

## What is from the novel and what is not

- From the wiki: the two main ingredients and the supplementary ones, Spirit Vision, pendulum/cane/dream divination, danger intuition, weak combat, acting to digest the potion, Clown as Sequence 8.
- Invented for this film: Noah, Elsie, her mother, the stranger, the bell tower and the taste of the potion. The coin follows the novel's yes/no idea; the exact wording of the question is ours.
- Sources: [Advancement](https://lordofthemysteries.fandom.com/wiki/Fool_Pathway/Advancement), [Abilities](https://lordofthemysteries.fandom.com/wiki/Fool_Pathway/Abilities).

## Sound credits

Narration: AI voice, Fish Audio S3 Pro. Music: written for this film, played on MuseScore_General (MIT licence). Effects: FSD50K / Freesound, only clips marked CC0.
