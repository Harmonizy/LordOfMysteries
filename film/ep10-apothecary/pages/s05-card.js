// The Apothecary (card moontarot). The same gold card as Noah's, Mira's, Nyx's and Finn's
import { makeCard, backCard, play, fonts, seg, ease, lerp } from '../../ep02-seer/card.js'; import { plaque } from '../../ep02-seer/cast.js'; import { apothecary } from '../../lib/tarot-moon.js';
await fonts(); const card = makeCard(apothecary, 'นักปรุงยา', '9'); await play(card, backCard(), (t) => ({ flip: seg(t, .1, .8, ease.inOutCubic), z: lerp(.74, .82, t / 4) - .1 * (1 - seg(t, 0, .7, ease.outCubic)), rot: lerp(.04, -.01, t / 4) }), window.DURATION);
const N = plaque('สายจันทรา · ลำดับ 9', 'left:50%;bottom:5vh;transform:translateX(-50%);white-space:nowrap;font:400 6.4vh/1.4 Chonburi;', true), s0 = window.seek; window.seek = (t) => { s0(t); N.show(seg(t, 1.6, .25)); }; window.seek(0);
