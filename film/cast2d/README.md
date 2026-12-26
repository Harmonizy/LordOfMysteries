# Main cast in 2D

`sheets.sh OUT_DIR [who...]` draws the character sheets; `sheets/` holds the current ones. Text: `info.js`. Figures: `../lib/draw2d/cast22.js`.

`../lib/draw2d/`: `pen.js` (ink lines), `hand.js` (five hand poses), `people.js` (`person(g, who, pose, t)`: head, neck, two-bone arms with limited wrists, front and back), `wardrobe.js` (clothes, hair, hats as parts), `props.js`. A pose is a pure function of its arguments, so a film draws at any rate; films use 12 drawings a second.

`../supporting-cast/`: five supporting characters drawn before the scope was narrowed to potion drinkers. Kept for later stories.
