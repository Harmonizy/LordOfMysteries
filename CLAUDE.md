# ราชันเร้นลับ: read this first, every session

Films about *Lord of Mysteries* for YouTube. The user is the director. Their decisions are in `film/DIRECTOR.md`, loaded here in full:

@film/DIRECTOR.md

## The rule above all others

**Never make anything new that goes on screen before its card (or character sheet) exists and the director has said it passes.** People, animals, props, places, effects, colours, new poses of old models, and new drawings on tarot cards, in 3D, 2D and paper.

1. Go through the script and list everything it shows. Look each one up in `film/cards.json`.
2. Not there, `no-card`, or the pose is not under `ready`: stop. Draw the card (rule 40 says what it holds), add it as `waiting`, send the picture, ask, and end the turn.
3. Only when the director says in their own words that it passes: set `approved` and put those words in `said`. Silence, "continue", or an automatic message is not a pass.
4. Then build the scene. Put what each shot shows in the film's `models.json`. `render.cjs` of every new film starts with `require('../check-cards.cjs').check(__dirname);`
5. Run `node film/check-cards.cjs` before every render and every commit. It stops on anything without an approved card. Never weaken it, never add a film to its exceptions, and never list a model under `tools` to get past it.

It cannot see everything: 2D drawings made inside a shot, and whether `models.json` is honest. Those are on you.

## When the director gives an order

- Write it into `film/DIRECTOR.md` in the same turn, in their words, and commit. An order that lives only in the chat is lost.
- If it clashes with an older rule, say which one, and move the old one to "เลิกใช้แล้ว". Never drop a rule silently. Only the director adds, changes or removes rules.
- Before handing over a film, go through `DIRECTOR.md` rule by rule and say which ones it does not meet.

## Talking to the director

- In Thai, step by step, so that they can follow; English technical terms are fine.
- Send the pictures and films themselves, not only paths. End with one clear question when a decision is theirs.

## Where things are

- `film/STORY.md`: everything that has happened in the films, where every person, place and object stands now, and the open threads. Read it before outlining a film, update it before handing one over (rule 51). Lines marked [เสนอ] are not approved: never script them.
- `film/STATUS.md`: what is published, what comes next, how to publish. Update it when that changes.
- `film/ep10-apothecary/`: the model for every new film. Follow rule 50 step by step and start from its `kit.js`. `film/check-body.cjs` measures arms and elbows, `film/sheet.sh` shows the motion.
- `film/cards.json`: the register of cards. `film/model-sheets/README.md`: notes on each approved library and what is still missing.
- `film/cast2d/`: the 22 leads. `film/supporting-cast/`: the supporting cast.
- `film/pathways-th.md` (official Thai names) and `film/money-th.md` (money): check every script against both.
- `film/lib/anime/look.js`, `cast.js`: shared by published films. New options are off by default; after a change compare stills of ep06, ep07 and ep09 with the old ones, rendering the same list of times.
