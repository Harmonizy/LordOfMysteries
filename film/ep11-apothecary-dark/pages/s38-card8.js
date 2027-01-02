// Sequence 8, the Beast Tamer (card moontarot)
import { makeCard, backCard, play, fonts, seg, ease, lerp } from '../../ep02-seer/card.js'; import { plaque } from '../../ep02-seer/cast.js'; import { tamer } from '../../lib/tarot-moon.js';
await fonts(); const card = makeCard(tamer, 'นักฝึกสัตว์', '8'); await play(card, backCard(), (t) => ({ flip: seg(t, .1, .8, ease.inOutCubic), z: lerp(.72, .84, t / 5.8) - .1 * (1 - seg(t, 0, .7, ease.outCubic)), rot: lerp(-.04, .015, t / 5.8) }), window.DURATION);
const N = plaque('สายจันทรา · ลำดับ 8', 'left:50%;bottom:5vh;transform:translateX(-50%);white-space:nowrap;font:400 6.4vh/1.4 Chonburi;', true), s0 = window.seek; window.seek = (t) => { s0(t); N.show(seg(t, 3.3, .25)); }; window.seek(0);
