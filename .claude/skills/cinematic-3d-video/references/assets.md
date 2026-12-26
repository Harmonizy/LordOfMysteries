# The user's own logo, screenshots and photos

Ask for the files when the brief names a real app, shop or person, and copy them into the scene folder: only that folder
is served to the page. Use them as they are. Do not redraw a logo from memory, and do not invent numbers or screens for a
real product; if a file is missing, say so and use a neutral placeholder.

| What | How | Why |
|---|---|---|
| Logo on an end card or in a corner | HTML: `<img src="./logo.svg">`, animated in `update(t)` | exact brand colours, sharp at any size |
| Screenshot, photo or logo inside the 3D scene | `await loadPicture('./screenshot.png', { height: 3.6, radius: 0.03 })` from `lib/stage.js` | keeps its colours and stays readable |

`loadPicture()` returns a flat mesh; move, turn and fade it like any other (`mesh.material.opacity`):

```js
const screen = await loadPicture('./screenshot.png', { height: 3.6, radius: 0.03 }); // before installTimeline()
scene.add(screen);
trackText(screen, 'app screen', camera, { panel: true }); // --qa then reports objects in front of it
```

- **Do not put a screenshot on a plain textured material.** Tone mapping washes it out, and a white page is above the bloom
  threshold: the screen turns into a glowing white card. `loadPicture` undoes both. White comes out as a light grey
  (`white: 0.7`), which still reads as white in a dark scene; with bloom off it can go up to 1.
- **Dark logo, dark scene:** check the contrast first. Ask for the light version, or put the logo on a light card or an end
  card with a light background. Do not recolour it without asking.
- **Make the screen readable:** one screen large in the frame beats three small ones. Turn it 10-20 degrees at most, push in
  on the part the story is about, and hold it for at least 2 s. A phone screenshot is tall: give `height`, and leave the
  space beside it for the title.
- **Small pictures look soft.** A picture should have at least as many pixels as it covers in the video. An SVG is drawn
  2048 px on its long side (`pixels` changes it).
