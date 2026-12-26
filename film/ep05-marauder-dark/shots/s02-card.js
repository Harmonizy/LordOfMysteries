// The same card, reversed: the dark side
await import('../../ep04-marauder/shots/s04-card.js'); const { plaque, seg, ease } = await import('../cast.js');
const N = plaque('นักจารกรรม · ด้านมืด', 'left:50%;bottom:6vh;transform:translateX(-50%);white-space:nowrap;font:400 7vh/1.4 Chonburi;', true), c = document.querySelector('canvas'), s0 = window.seek; window.seek = (t) => { s0(Math.min(t, 2.2)); c.style.transform = `rotate(${180 * seg(t, 1.0, .75, ease.inOutCubic)}deg)`; N.show(seg(t, 1.7, .25)); }; window.seek(0);
