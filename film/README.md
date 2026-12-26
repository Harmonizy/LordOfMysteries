# ราชันเร้นลับ: คลิปเต็ม (2:31, 1920×1080, 24 fps)

One narrator, one palette (paper, ink, crimson, old brass), seven drawing styles. The steel engraving carries the story; every other style appears only where it says something the engraving cannot.

| Time | Shot | Style | What it stands for |
|---|---|---|---|
| 0:00 | `01-moon` | 18 steel engraving | a red moon: this is not our world |
| 0:07 | `02-mirror` | 18 | the reflection has someone else's face |
| 0:15 | `03-coat` | 18 | an empty suit: a life waiting for a new owner |
| 0:23 | `04-city` | 18 | Tingen: chimneys, clock, airship |
| 0:30 | `05-news` | 10 news collage | what is printed, and what is cut out |
| 0:45 | `06-stairs` | 18 | Sequence 9 to 0, and the thing at the top |
| 1:00 | `07-monster` | 8 manga | losing control: the only horror scene |
| 1:10 | `08-scales` | 18 | power against humanity |
| 1:20 | `09-theatre` | 3 paper theatre | the acting method; Seer, then Clown |
| 1:37 | `10-clown` | 11 semi-real portrait | the one full close-up: smile and tear |
| 1:43 | `11-table` | 1 fog 3D | above the grey fog |
| 1:50 | `12-card` | 6 gold tarot | The Fool, and the man on the other side |
| 2:00 | `13-backlund` | 10 | a new city |
| 2:03 | `14-masks` | 18 | Faceless |
| 2:10 | `15-mirror` | 18 | which face was the first? |
| 2:23 | `16-title` | 18 | title |

## Build

```bash
./render.sh OUT/shots
python3 audio/score.py OUT/stems
python3 audio/mix.py VOICE.mp3 OUT/stems FX_DIR OUT/mix.wav
python3 assemble.py OUT/shots OUT/mix.wav OUT/film.mp4
```

`FX_DIR` holds the FSD50K clips named in `audio/mix.py` (`<id>.wav`). The voice take comes from `audio/voice.py`; every new take is slightly different, so the cut points in `mix.py` belong to the take used for this film.

## Sound credits

- Narration: AI voice, Fish Audio S3 Pro.
- Music: written for this film (`audio/score.py`), played on the sampled instruments of MuseScore_General (MIT licence).
- Effects: recordings from FSD50K / Freesound; only clips marked CC0 are used.

Story and character names belong to the novel *Lord of Mysteries* by Cuttlefish That Loves Diving. All drawings here are original.
