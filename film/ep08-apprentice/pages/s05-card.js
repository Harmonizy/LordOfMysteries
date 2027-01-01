// The Apprentice: a door standing in a wall that has none. The same gold card as Noah's, Mira's and Nyx's
import { makeCard, backCard, rays, play, fonts, seg, ease, lerp, TAU } from '../../ep02-seer/card.js'; import { plaque } from '../../ep02-seer/cast.js';
const arch = (a, w, y0, y1) => { a.beginPath(); a.moveTo(-w, y1); a.lineTo(-w, y0); a.arc(0, y0, w, Math.PI, 0); a.lineTo(w, y1); a.closePath(); };
const art = (a) => { a.strokeStyle = '#0c0c0c'; a.lineJoin = 'round'; a.lineWidth = 6; const W = 62, H = 40;
  for (let j = 0; j < 28; j++) for (let i = -8; i < 8; i++) { const x = i * W + (j % 2) * W / 2, y = -620 + j * H, k = Math.abs(Math.sin(i * 12.9 + j * 78.2) * 43758.5) % 1; a.fillStyle = ['#4c4c4c', '#5a5a5a', '#424242'][Math.floor(k * 3)]; a.fillRect(x, y, W, H); a.strokeRect(x, y, W, H); }
  // light from a door that is not there
  a.save(); arch(a, 196, -150, 372); a.fillStyle = '#0c0c0c'; a.fill(); a.clip(); a.translate(0, 60); for (let i = 0; i < 56; i++) { a.rotate(TAU / 56); a.fillStyle = i % 2 ? '#f4f4f4' : '#8a8a8a'; a.beginPath(); a.moveTo(0, 0); a.lineTo(-28, -640); a.lineTo(28, -640); a.fill(); } a.restore(); arch(a, 196, -150, 372); a.lineWidth = 34; a.strokeStyle = '#0c0c0c'; a.stroke(); a.lineWidth = 18; a.strokeStyle = '#f4f4f4'; a.stroke();
  // the leaf, half open
  a.lineWidth = 9; a.strokeStyle = '#0c0c0c'; a.fillStyle = '#b4b4b4'; a.beginPath(); a.moveTo(-186, 372); a.lineTo(-186, -160); a.quadraticCurveTo(-150, -318, -26, -300); a.lineTo(-26, 428); a.closePath(); a.fill(); a.stroke(); a.fillStyle = '#7c7c7c'; for (const [y0, y1] of [[-210, 20], [70, 340]]) { a.beginPath(); a.moveTo(-158, y0 + 26); a.lineTo(-54, y0); a.lineTo(-54, y1 + 22); a.lineTo(-158, y1); a.closePath(); a.fill(); a.stroke(); }
  // a keyhole for a sun
  a.fillStyle = '#0c0c0c'; a.beginPath(); a.arc(74, 10, 62, 0, TAU); a.fill(); a.beginPath(); a.moveTo(74, 10); a.lineTo(124, 214); a.lineTo(24, 214); a.closePath(); a.fill(); a.fillStyle = '#fff'; a.beginPath(); a.arc(74, 10, 22, 0, TAU); a.fill();
  a.fillStyle = '#d8d8d8'; for (const [w, y] of [[230, 372], [276, 414]]) { a.fillRect(-w, y, w * 2, 44); a.strokeRect(-w, y, w * 2, 44); }
  // two keys, crossed over the arch
  for (const s of [-1, 1]) { a.save(); a.translate(0, -428); a.rotate(s * 1.08); for (const [w, c] of [[30, '#0c0c0c'], [14, '#f0f0f0']]) { a.strokeStyle = c; a.lineWidth = w; a.lineCap = 'round'; a.beginPath(); a.arc(0, -128, 34, 0, TAU); a.moveTo(0, -94); a.lineTo(0, 118); a.moveTo(0, 104); a.lineTo(s * 40, 104); a.moveTo(0, 62); a.lineTo(s * 30, 62); a.stroke(); } a.restore(); } };
await fonts(); const card = makeCard(art, 'ผู้ฝึกหัด', '9'); await play(card, backCard(), (t) => ({ flip: seg(t, .1, .8, ease.inOutCubic), z: lerp(.74, .82, t / 4) - .1 * (1 - seg(t, 0, .7, ease.outCubic)), rot: lerp(.04, -.01, t / 4) }), window.DURATION);
const N = plaque('สายผู้ฝึกหัด · ลำดับ 9', 'left:50%;bottom:5vh;transform:translateX(-50%);white-space:nowrap;font:400 6.4vh/1.4 Chonburi;', true), s0 = window.seek; window.seek = (t) => { s0(t); N.show(seg(t, 2.0, .25)); }; window.seek(0); void rays;
