// Passers-by without faces, every one a different person: clothes, headgear, hair and build are written out by hand, so no two look alike (DIRECTOR.md, rules 38 and 39). crowd(n) gives person n; differ(list) names any pair that could be mistaken for each other.
import { ink, fill, at, tube, INK } from './pen.js'; import { HAIR, HAT, collar, tie, suit, gown, robe, shirt, waistcoat, workApron, stack, trousers, shoes, arm, beard } from './wardrobe.js';
const C = { navy: ['#4d586c', '#363e4f', '#5e6a80'], moss: ['#66705a', '#484f3f', '#768069'], rust: ['#855d4b', '#5f4136', '#966d5a'], plum: ['#6b5468', '#4b3b4a', '#7b6378'], sand: ['#a3937a', '#776b58', '#b3a38a'], slate: ['#667277', '#475155', '#768388'], brick: ['#8a5551', '#623b39', '#996560'], coal: ['#4c4a4d', '#343235', '#5d5b5f'], ochre: ['#98803f', '#6d5b2f', '#a8904f'], teal: ['#50706d', '#38504e', '#607f7c'], cream: ['#c9bda6', '#978c79', '#d8cdb8'], brown: ['#6f5a48', '#4e3f33', '#806a57'], dove: ['#8f8c8a', '#686563', '#a19e9c'], wine: ['#6e414a', '#4c2c33', '#7f515a'] };
const HR = { black: ['#3f3a3b', '#2b2728', '#524c4d', '#201d1e'], brown: ['#63503f', '#45372c', '#77624f', '#332a22'], fair: ['#a08a62', '#74633f', '#b39d75', '#594b30'], red: ['#8d5a3c', '#64402b', '#a06b4b', '#4a2f20'], grey: ['#96928c', '#6d6964', '#a8a49e', '#514e4a'] }, SK = [['#d9bfae', '#a68d83'], ['#cbab96', '#967a6c'], ['#dfc8b8', '#ad978d'], ['#b8917a', '#866657']];
const LIN = ['#cfc6b6', '#a0978a'], hand = (q, s) => q[s < 0 ? 'wl' : 'wr'], ITEM = {
  cane: (q) => { const w = hand(q, 1); if (w) { const x = w.W[0], y = w.W[1] + 46, b = 1610 * q.c.bh; tube(q.g, [[x - 26, y - 16], [x + 4, y - 26], [x + 14, y + 8], [x + 22, b]], [11, 12, 12, 9], '#5d4a3c', '#40332a', { lw: 3.6 }); } },
  basket: (q) => { const w = hand(q, -1); if (w) { const x = w.W[0], y = w.W[1] + 70; ink(q.g, [[x - 62, y + 40], [x - 30, y - 30], [x + 30, y - 30], [x + 62, y + 40]], 11, '#6f5a44'); const p = [[x - 82, y + 34], [x + 82, y + 34], [x + 62, y + 130], [x - 62, y + 130]]; fill(q.g, p, '#a38b66'); ink(q.g, p, 4.4, INK, { closed: true }); for (const k of [62, 94]) ink(q.g, [[x - 74, y + k], [x + 74, y + k]], 3, '#6f5a44'); fill(q.g, [[x - 70, y + 34], [x - 30, y + 2], [x + 34, y + 6], [x + 70, y + 34]], '#cfc6b6'); } },
  parcel: (q) => { const w = hand(q, -1); if (w) { const x = w.W[0] + 6, y = w.W[1] + 64, p = [[x - 70, y - 50], [x + 66, y - 54], [x + 70, y + 60], [x - 66, y + 64]]; fill(q.g, p, '#a99470'); ink(q.g, p, 4.4, INK, { closed: true }); ink(q.g, [[x, y - 52], [x + 2, y + 62]], 4, '#6f5a44'); ink(q.g, [[x - 68, y + 4], [x + 68, y + 2]], 4, '#6f5a44'); } },
  paper: (q) => { const w = hand(q, 1); if (w) at(q.g, w.W[0] + 4, w.W[1] + 40, .3, 1, () => { const p = [[-24, -90], [26, -86], [24, 92], [-22, 88]]; fill(q.g, p, '#d8cdb8'); ink(q.g, p, 4, INK, { closed: true }); for (let i = 0; i < 6; i++) ink(q.g, [[-14, -66 + i * 26], [16, -64 + i * 26]], 3, '#8a8174'); }); },
  bag: (q) => { const w = hand(q, 1); if (w) { const x = w.W[0], y = w.W[1] + 66, p = [[x - 74, y], [x + 74, y], [x + 80, y + 96], [x - 80, y + 96]]; ink(q.g, [[x - 26, y], [x - 20, y - 30], [x + 20, y - 30], [x + 26, y]], 9, '#40332a'); fill(q.g, p, '#5d4638'); ink(q.g, p, 4.4, INK, { closed: true }); fill(q.g, [[x - 12, y - 4], [x + 12, y - 4], [x + 12, y + 18], [x - 12, y + 18]], '#a8905f'); } } };
// kind garment colour | headgear colour | hair | height build | item, scarf colour, beard
const T = `m ulster navy|top coal|grey|1.07 122|cane
w gown wine|wide coal|brown|.95 112|
m vest sand|flat brown|red|.98 146|
c dress teal|plaits -|fair|.62 100|
w apron slate|mob cream|grey|.90 150|basket
m frock rust|bowler brown|black|1.00 158|
m apron moss|bald -|grey|.95 168|beard
w shawl ochre|bun -|black|.99 104|
c vest brick|flat slate|brown|.70 104|
m cape coal|wide moss|brown|1.10 128|
w coat plum|tilt plum|red|1.02 118|bag
m jumper cream|bandana brick|black|1.03 154|
c shirt navy|loose -|red|.66 98|
w gown dove|straw sand|fair|.93 122|parcel
m short teal|slick -|fair|1.05 116|paper
m braces brown|bald -|black|.91 176|
w shawl brick|bandana cream|brown|.88 140|basket
m ulster ochre|bowler coal|red|.94 130|beard
w coat moss|bun -|grey|.96 108|cane
c dress sand|bow wine|black|.58 98|
m frock plum|top navy|brown|1.04 140|scarf cream
w apron rust|curls -|red|.97 132|
m vest dove|bandana teal|fair|1.01 122|
m short coal|flat ochre|grey|.92 148|bag
w gown navy|tilt teal|fair|1.00 102|
c coat wine|bowler brick|fair|.72 108|
m cape rust|slick -|grey|1.08 118|beard
w shawl teal|curls -|black|.91 146|
m apron slate|flat plum|brown|.99 160|
w coat cream|wide brick|black|.98 114|
m jumper wine|loose -|red|.96 134|beard
c shirt ochre|straw cream|brown|.64 102|basket
m ulster brick|wide slate|black|1.02 150|
w gown moss|bow ochre|red|.94 106|paper
m frock slate|slick -|black|1.09 126|cane
w apron plum|straw brown|grey|.89 156|
m braces sand|bowler moss|brown|.97 170|
c dress rust|loose -|brown|.60 100|
m vest navy|top wine|red|1.06 120|
w shawl coal|wide teal|fair|1.01 110|parcel
m short ochre|bandana slate|grey|.90 138|
w coat dove|curls -|brown|.95 126|bag
c vest cream|bandana navy|red|.74 106|
m cape teal|bowler sand|grey|.98 144|scarf wine
w gown sand|bun -|red|.92 134|
m apron brick|loose -|fair|1.03 152|
m ulster moss|flat coal|fair|1.00 116|paper
w apron teal|tilt rust|black|.97 120|basket
c coat plum|mob sand|black|.68 102|
m frock cream|straw ochre|brown|.95 132|
w shawl navy|plaits -|red|.93 114|
m jumper slate|bald -|red|1.05 164|beard
w coat brick|straw slate|fair|.90 138|
m braces teal|flat cream|black|1.02 142|
m vest wine|wide sand|grey|.94 128|cane
w gown rust|bandana dove|black|.99 116|
c shirt moss|bowler dove|grey|.71 110|
m short dove|top plum|black|1.11 124|
w coat ochre|bow navy|grey|.87 130|
m cape navy|bandana wine|fair|.96 156|`.split('\n').map((l) => { const [a, b, h, s, x = ''] = l.split('|'), [kind, cut, col] = a.split(' '), [hat, hc] = b.split(' '), [bh, sw] = s.split(' ').map(Number); return { kind, cut, col, hat, hc, hr: h, bh, sw, x: x.split(' ') }; });
export const HEADS = T.length; const made = {};
export const crowd = (n) => made[n] ||= (() => { const p = T[n]; if (!p) throw new Error('nobody number ' + n); const a = C[p.col], h = C[p.hc], keys = Object.keys(C), low = C[keys[(keys.indexOf(p.col) + 3 + n % 5) % 14]], w = p.kind === 'w', ch = p.kind === 'c', S = SK[(n * 7 + 1) % 4], H = HR[p.hr];
  const f = { crowd: n, bh: p.bh, up: 20, sw: p.sw, neck: ch ? 26 : w ? 28 : 30 + p.sw * .04, handS: ch ? .68 : w ? .86 : .96, color: a[0], skin: { c: S[0], s: S[1], blush: '215,130,115' }, hair: { c: H[0], s: H[1], hi: H[2], dk: H[3] }, face: { w: .92 + .13 * ((n * 5) % 7) / 6, jaw: .9 + .24 * ((n * 3) % 5) / 4, chin: 148 + (n * 4) % 11, chinW: 1, blush: 0, my: 114, mw: 18, ears: w ? 0 : 1, open: 1, blank: 1, bald: p.hat === 'bald' ? 1 : 0, nose: { kind: 'small', len: 0, w: 10 } }, eye: { x: 48, y: 40, s: .8, h: .8, tilt: 0, iris: ['#888', '#555', '#222'] }, brow: { y: -8, th: 5, arch: 6 } };
  const hats = { top: () => HAT.top(h, low[1], { h: 150 }), bowler: () => HAT.bowler(h, h[1]), flat: () => HAT.flat(h), wide: () => HAT.wide(h, low[1], { h: 66, r: 196 }), straw: () => HAT.straw(h, low[1]), tilt: () => HAT.tilt(h, h[1]), bandana: () => HAT.bandana(h), mob: () => HAT.mob(h) }, hat = hats[p.hat]?.();
  const G = p.hat === 'bald' ? HAIR.tufted() : p.hat === 'curls' ? HAIR.curls({ r: 1, L: 110 }) : p.hat === 'loose' ? HAIR.loose({ L: 60, list: [[-44, -120, 24, 56], [46, 118, 26, 56], [-22, -60, -8, 54], [24, 62, -6, 54], [0, 0, 2, 50]], tf: [[-20, -46, -26, 28], [30, 40, -24, 26]] }) : w || p.hat === 'plaits' || p.hat === 'bow' ? HAIR.up({ bun: p.hat === 'bun' || p.hat === 'bow' ? [0, -206, 50, 42] : null, low: n % 2 }) : HAIR.slick({ part: n % 2 ? 30 : -30 });
  const tails = (q) => { for (const s of [-1, 1]) { const o = q.P(s * 112, 30, 10); for (let i = 0; i < 5; i++) { const e = [[o[0] + s * i * 5 - 22, o[1] + i * 34], [o[0] + s * i * 5 + 22, o[1] + i * 34], [o[0] + s * i * 5 + 16, o[1] + 40 + i * 34], [o[0] + s * i * 5 - 16, o[1] + 40 + i * 34]]; fill(q.g, e, H[0]); ink(q.g, e, 3.4, INK, { closed: true }); } } }, ribbon = (q) => { const o = q.P(0, -196, 20); for (const s of [-1, 1]) { const e = [[o[0], o[1]], [o[0] + s * 74, o[1] - 40], [o[0] + s * 78, o[1] + 34]]; fill(q.g, e, h[0]); ink(q.g, e, 4, INK, { closed: true }); } };
  const top = p.hat === 'plaits' ? tails : p.hat === 'bow' ? ribbon : hat; f.hairUnder = G.hairUnder && !hat ? G.hairUnder : undefined; f.hairFront = (q) => { G.hairFront(q); top && top(q); }; f.hairBack = (q) => { G.hairBack(q); top && top(q); };
  const LS = arm([98, 82, 66], ['#c4bbab', '#958c80']), own = arm([100, 84, 66], a, { cuff: LIN, ch: 14 }), stock = ['#4e4a48', '#383534'], boot = ['#4a3c34', '#332a25'], tr = trousers(low, { crease: false, w: ch ? [104, 84, 70] : [104 + (p.sw - 130) * .4, 88, 76], x: ch ? [48, 52, 52] : [48, 54, 54], k: ch ? .8 : 1 }), turn = collar.turn(['#d8cfc0', '#a99f92']);
  Object.assign(f, { ulster: () => ({ legs: tr, body: robe({ col: a, len: 1250, flare: 194, dbl: n % 2, lapel: [a[2], a[1]], buttons: '#3a3836' }), collar: turn, sleeve: own }), frock: () => ({ legs: tr, body: suit({ coat: a, vest: low, len: 980, tie: tie.cravat([low[2], low[1]]) }), collar: turn, sleeve: own }), short: () => ({ legs: tr, body: suit({ coat: a, vest: low, len: 760, tie: tie.long([low[1], low[1]]) }), collar: turn, sleeve: own }), cape: () => ({ legs: tr, body: robe({ col: a, len: 1160, flare: 180, buttons: '#3a3836' }), collar: collar.capelet([a[2], a[1], a[0]], { w: 1.5, len: 600 }), sleeve: arm([104, 86, 66], a) }), vest: () => ({ legs: tr, body: ch ? stack(shirt({ col: LIN, rib: false }), waistcoat(a)) : stack(shirt({ col: LIN, rib: false, belt: '#4a433d' }), waistcoat(a)), collar: turn, sleeve: LS }), shirt: () => ({ legs: tr, body: shirt({ col: a }), collar: collar.roll(a), sleeve: arm([98, 82, 64], a) }), jumper: () => ({ legs: tr, body: shirt({ col: a }), collar: collar.roll([a[2], a[1], a[2]]), sleeve: arm([106, 90, 72], a) }), braces: () => ({ legs: tr, body: shirt({ col: a, belly: 26, braces: '#4a3c34', rib: false }), collar: turn, sleeve: arm([104, 88, 68], a) }), coat: () => ({ legs: shoes(40, boot, .84, stock), body: robe({ col: a, len: w ? 1450 : 1200, flare: 200, belt: low[1], buttons: '#3a3836' }), collar: collar.up(a, 50, .9), sleeve: own }), apron: () => w ? { legs: shoes(40, boot, .84, stock), body: gown({ col: a, flare: 214, belt: low[1], waist: .74, apron: LIN, bib: true }), collar: collar.band(a, '#cfc6b6'), sleeve: arm([100, 80, 60], a) } : { legs: tr, body: stack(shirt({ col: a, rib: false }), workApron(['#8d8169', '#665c4a'])), collar: turn, sleeve: arm([104, 88, 68], a) }, gown: () => ({ legs: shoes(40, boot, .84, stock), body: gown({ col: a, flare: 228, belt: low[1], waist: .66 }), collar: collar.band(a, '#cfc6b6'), sleeve: arm([98, 78, 58], a) }), dress: () => ({ legs: shoes(46, boot, .8, ['#cfc4ae', '#9f9582']), body: gown({ col: a, flare: 196, hem: 1290, waist: .84, belt: low[1] }), collar: collar.turn(LIN, 1.2), sleeve: arm([82, 68, 56], a) }), shawl: () => ({ legs: shoes(40, boot, .84, stock), body: gown({ col: low, flare: 208, belt: low[1], waist: .72 }), collar: collar.capelet(a, { w: 1.5, len: 620 }), sleeve: arm([98, 78, 58], low) }) }[p.cut]());
  const it = ITEM[p.x[0]], bd = p.x[0] === 'beard' && beard({ len: .5 + (n % 3) * .3 }), sc = p.x[0] === 'scarf' && collar.scarf([C[p.x[1]][0], C[p.x[1]][1], C[p.x[1]][2]]); if (sc) { const c0 = f.collar; f.collar = (q) => { c0(q); sc(q); }; } f.last = (q) => { if (q.back) { it && it(q); return; } bd && bd(q); it && it(q); }; return f; })();
/** Pairs in a list that could be taken for the same person: the same coat in the same colour, or the same head. */
export const differ = (L) => { const bad = []; L.forEach((a, i) => L.forEach((b, j) => { if (j <= i) return; const p = T[a], q = T[b]; if (a === b || (p.kind === q.kind && p.cut === q.cut && p.col === q.col) || (p.hat === q.hat && p.hc === q.hc && p.hr === q.hr && p.kind === q.kind)) bad.push([a, b]); })); return bad; };
