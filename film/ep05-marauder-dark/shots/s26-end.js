// End card: which pathway next?
import * as C from '../cast.js';
const { THREE, engrave, M, add, box, cyl, lathe, ease, seg, lerp, rng, noise, clamp01, tube, canvasTex, V, RED, GLOW, bump, blinks, plaque, candle, table, room, at, duration, BLUE, BL, HOT, label, fig, broker, clockmaker, watch, chain, revolver, bullet, soli, tag, treasure, shop, rings, eyesInDark, handAt, spark, chair, reach, bubble } = C;
const cap = (h, c) => { const d = document.createElement('div'); d.className = 'cap'; d.style.cssText = 'left:0;right:0;text-align:center;color:#2a1c14;opacity:0;' + c; d.innerHTML = h; document.body.append(d); return d.style; };
const P = cap('&nbsp;', 'left:14%;right:14%;top:57vh;height:35vh;background:#cdc0a0;filter:blur(3.2vh);'), a = cap('ราชันเร้นลับ', 'top:58vh;font:400 11.5vh/1.4 Chonburi'), b = cap('LORD OF MYSTERIES', 'top:74.5vh;font:600 3.5vh/1.4 Trirong;letter-spacing:.42em;text-indent:.42em'), c = cap('ลำดับ 9 คนต่อไป… อยากดูสายไหน?', 'top:81.5vh;font:600 5vh/1.5 Trirong;color:#173f86');
await engrave({ duration, fov: 26, moon: { p: [0, 3.2, -30], r: 7.4 }, cloud: .25, keyI: 2.8, etch: 1.2, revealFrom: .12 }, async ({ scene, camera }) => {
  const w = watch(), G = new THREE.Group(), ch = chain(G, 30, 1.1); scene.add(G); G.position.y = 7; G.add(w); w.scale.setScalar(1.15); w.position.y = -4.7; ch.step(V(0, -3.05, 0), V(0, 1, 0), 0);
  return (t) => { G.rotation.z = .20 * Math.exp(-t * .18) * Math.sin(t * 1.7); w.rotation.y = .5 * Math.sin(t * .9); w.tell(11.9 + t / 60); P.opacity = .93 * seg(t, .7, .6); a.opacity = seg(t, .9, .5); b.opacity = seg(t, 1.4, .5); c.opacity = seg(t, 1.9, .5); camera.position.set(0, 1.0, lerp(13, 12, ease.inOutSine(t / duration))); camera.lookAt(0, 1.1, 0); };
});
