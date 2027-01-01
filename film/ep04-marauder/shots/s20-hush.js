// She stops listening to the power
import * as C from '../cast.js';
const { THREE, engrave, M, add, box, cyl, lathe, ease, seg, lerp, rng, noise, clamp01, tube, canvasTex, V, RED, GLOW, bump, blinks, plaque, candle, table, room, at, duration, BLUE, BL, HOT, label, fig, broker, clockmaker, watch, chain, revolver, bullet, soli, tag, treasure, shop, rings, eyesInDark, handAt, spark, chair, reach, bubble } = C;
const A = plaque('ใช้สิ่งที่เฝ้าดูมา 3 คืน', 'left:50%;bottom:10vh;transform:translateX(-50%);white-space:nowrap;font:400 6vh/1.4 Chonburi;');
await engrave({ duration, fov: 22, dark: .4, keyI: 2.3, key: [-5, 7, 9], amb: .30, sh: 10, etch: .3, revealFrom: .5 }, async ({ scene, camera }) => {
  shop(scene, { z: -9, tags: false }); const m = await fig('mira'); scene.add(m); const r = rings(scene, 5, 7, false, .014); r.position.set(0, -.8, -1.5);
  return (t) => { const c = seg(t, .55, .35), o = seg(t, at(135.3), .16), k = 1 - seg(t, .5, 1.1, ease.inOutCubic); r.step(t, k, .7); m.set({ blink: Math.max(0, c - o), brow: lerp(-.4, .9, o), smile: lerp(-.8, 1.5, seg(t, at(135.6), .5)), gazeX: lerp(0, .16, seg(t, at(136.2), .25)) }); m.head.rotation.set(lerp(.02, .14, c) - .12 * o, .08 * o, 0); m.R.to(-2.2, -4.8, 1.2); m.L.to(2.2, -4.8, 1.2); A.show(seg(t, at(135.4), .35)); camera.position.set(.2, -.3, lerp(13.5, 11, ease.inOutSine(t / duration))); camera.lookAt(0, -.75, 0); };
});
