"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 304.8; NN = int(DUR * SR); rs = np.random.default_rng(61)
db = lambda x: 10 ** (x / 20)
def load(f):
    x, r = sf.read(f, always_2d=True); x = x.mean(1) if x.shape[1] > 2 else x; x = x if x.ndim == 2 else x[:, None]
    if r != SR: g = np.gcd(r, SR); x = resample_poly(x, SR // g, r // g, axis=0)
    return np.repeat(x, 2, 1) if x.shape[1] == 1 else x
def filt(x, lo=None, hi=None, o=2):
    if lo: x = sosfilt(butter(o, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(o, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x
def hall(sec, pre, bright):  # diffuse tail, highs die first
    n = int(sec * SR); t = np.arange(n) / SR; o = np.zeros((n, 2))
    for lo, hi, rt in [(90, 400, sec * .95), (400, 1800, sec * .8), (1800, 5200, sec * .5 * bright), (5200, 12000, sec * .24 * bright)]:
        o += sosfilt(butter(2, (lo, hi), 'band', fs=SR, output='sos'), rs.standard_normal((n, 2)), axis=0) * np.exp(-6.9 * t / rt)[:, None]
    o *= np.minimum(1, t / .02)[:, None]; o = np.vstack([np.zeros((int(pre * SR), 2)), o]); return o / np.sqrt((o ** 2).sum() / 2)
HALL, ROOM = hall(3.2, .028, 1), hall(.7, .008, .9)
def rev(x, ir, wet): return x + wet * fftconvolve(x, ir, axes=0)[:len(x)]
def pan(x, p): return x * np.array([np.sqrt(1 - p) if p > 0 else 1, np.sqrt(1 + p) if p < 0 else 1])
def add(bus, x, t):
    i = int(t * SR); x = x[max(0, -i):]; i = max(0, i); m = min(len(x), NN - i)
    if m > 0: bus[i:i + m] += x[:m]
# ---- music: seating and level of each section, wet share of the hall
SEAT = dict(box=(.15, 0, .5), celesta=(-.3, -2, .5), harp=(-.5, 0, .4), strings=(0, 0, .5), slow=(0, 2, .45), trem=(-.15, -1, .5), pizz=(.2, 1, .35), cello=(.3, 3, .4), violin=(-.35, 0, .5), viola=(.1, 0, .5), bass=(.4, 1, .3), clar=(.12, 0, .4), bassoon=(.28, 0, .35), choir=(0, 1, .7), organ=(0, -3, .6), timp=(-.2, 0, .45), bone=(.35, 0, .4), horn=(-.3, 0, .55), piano=(-.05, 2, .4), harpsi=(.4, -5, .3), bell=(-.2, 0, .7), accord=(-.2, -3, .3))
music = np.zeros((NN, 2)); send = np.zeros((NN, 2))
for f in sorted(os.listdir(ST)):
    if not f.endswith('.wav'): continue
    k = f[:-4]; x = load(f'{ST}/{f}')[:NN]; x = np.vstack([x, np.zeros((max(0, NN - len(x)), 2))]); p, g, w = SEAT[k]; x = pan(x, p) * db(g); music += x; send += x * w
music += fftconvolve(send, HALL, axes=0)[:NN] * .55
music = filt(music, 28); tt = np.arange(NN) / SR
q = np.sqrt(np.maximum(1e-12, sosfiltfilt(butter(1, .22, 'low', fs=SR, output='sos'), (music ** 2).mean(1)))); music *= (np.clip((q / q.max()) ** -.62, 1, db(19)))[:, None]  # ride the quiet passages up, as a fader hand would
def env(pts): return np.interp(tt, [a for a, _ in pts], [db(b) for _, b in pts])[:, None]
music *= env([(0, 0), (7.3, 1), (17.5, 0), (27.6, 2), (31.3, 1), (39.5, 0), (62, 1), (80, 1), (98, 0), (110, 1), (123.5, 2), (134, 1), (144.7, 2), (152.7, 1), (165.6, 1), (170, 0), (176.8, -2), (179, 0), (193.6, 0), (194.1, 2), (195, 0), (197.7, 3), (206.6, 1), (207, 0), (223, 0), (238.8, 1), (239.2, 3), (243.3, 1), (252, 2), (255.8, 1), (277, 0), (283.2, 3), (288.9, 0), (301.2, 2), (304.8, 2)])
# ---- narration, cut to the picture
v = load(VOICE).mean(1); v = filt(v, 75); CUT = list(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cuts.json'))).values())
vo = np.zeros(NN)
for a, b, at in CUT:
    s = v[int(a * SR):int(b * SR)].copy(); f = int(.02 * SR); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); i = int(at * SR); vo[i:i + len(s)] += s
body = sosfilt(butter(1, (130, 260), 'band', fs=SR, output='sos'), vo) * .18; air = filt(vo, 5000) * .22; vo = vo + body + air
def follow(x, a, r):
    e = np.sqrt(np.maximum(0, sosfiltfilt(butter(1, a, 'low', fs=SR, output='sos'), x ** 2))); return e
e = follow(vo, 12, 0); thr = db(-22); vo *= np.where(e > thr, (np.maximum(e, 1e-6) / thr) ** -.35, 1); act = vo[np.abs(follow(vo, 4, 0)) > db(-38)]; vo *= db(-18.5) / np.sqrt((act ** 2).mean()); V = np.repeat(vo[:, None], 2, 1); V = rev(V, ROOM, .10)
gate = np.clip(follow(vo, 1.6, 0) / db(-24), 0, 1)[:, None]
# ---- recorded effects
fx = np.zeros((NN, 2)); wet = np.zeros((NN, 2)); C = {}
def s(cid, at, lvl, a=0, d=None, p=0, fi=.004, fo=.05, lo=None, hi=None, w=.12, rate=1, onset=False):
    """place clip cid at `at` s; lvl = peak level in dB of the loudest 50 ms"""
    if cid not in C: C[cid] = load(f'{FX}/{cid}.wav')
    x = C[cid][int(a * SR):(int((a + d) * SR) if d else None)].copy()
    if rate != 1: q = np.arange(0, len(x) - 1, rate); x = np.stack([np.interp(q, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    x = filt(x, lo, hi); h = int(.05 * SR); e = np.sqrt(np.convolve((x ** 2).mean(1), np.ones(h) / h, 'same'))
    if onset: i = max(0, int(np.argmax(e > e.max() * .3)) - h // 3); x = x[i:]
    lv = db(lvl + (6 if lvl < -23 else 0)); x = x * lv / (e.max() + 1e-9); x = np.tanh(x / (4 * lv)) * 4 * lv;  # no clicks: peaks stay within 12 dB
    f = min(int(fi * SR), len(x) // 2); x[:f] *= np.linspace(0, 1, f)[:, None]; f = min(int(fo * SR), len(x) // 2); x[-f:] *= np.linspace(1, 0, f)[:, None]; x = pan(x, p); add(fx, x, at); add(wet, x * w, at)
def loop(cid, t0, t1, lvl, a=0, seg=8, **k):
    t = t0
    while t < t1: d = min(seg, t1 - t + .8); s(cid, t, lvl, a, d, fi=.8, fo=.8, **k); t += seg - .8
coin = lambda t, v=-20, r=1.35, p=0: (s('349275', t, v, w=.25, onset=True, rate=r, p=p), s('63523', t + .02, v - 5, 0, .3, onset=True, p=p))
step = lambda t, v=-33, p=0: s('106135', t, v, [.15, 3.45, 4.55, 5.7][int(t * 7) % 4], .28, onset=True, hi=2200, w=.3, p=p)
thud = lambda t, v=-18, r=.9, p=0: s('389798', t, v, 0, .3, onset=True, rate=r, p=p, w=.2)
whoosh = lambda t, v=-28, r=1.2, p=0: s('392404', t, v, 7.4, .9, rate=r, p=p, w=.3)
click = lambda t, v=-14, r=1.5, p=0: (s('164219', t, v, onset=True, rate=r + .6, w=.15, p=p, lo=700), s('386224', t, v - 5, 0, .09, onset=True, rate=1.7, p=p, lo=600))
ding = lambda t, v=-24, r=1.6, p=0: s('204466', t, v, onset=True, rate=r, w=.6, p=p)
night = lambda a, b, v=-40: loop('327771', a, b, v, seg=10, hi=700, w=.3)
tick = lambda a, b, v=-37, p=0: loop('429112', a, b, v, seg=5.6, lo=500, p=p)
jing = lambda t, v=-26, p=0: [ding(t + i * .055, v - i * 1.6, 2.7 + .22 * (i % 3), p) for i in range(5)]
crash = lambda t, v=-16, p=0, r=1: (s('203373', t, v, onset=True, w=.3, p=p, rate=r), s('203374', t + .02, v - 4, onset=True, w=.3, p=p, rate=r * 1.2))
run = lambda a, b, v=-28, q=.24, p=0: [step(a + i * q, v, p + .15 * (-1) ** i) for i in range(int((b - a) / q))]
steam = lambda a, b, v=-30, **k: loop('71778', a, b, v, seg=5, lo=300, w=.3, **k)
beat = lambda a, b, q=.8, v=-22: [s('363181', a + i * q, v, .7, .35, onset=True, hi=220, rate=.75) for i in range(int((b - a) / q))]
street = lambda a, b, v=-41: loop('274349', a, b, v, seg=8, hi=2400, w=.3)
fire = lambda a, b, v=-26, **k: (loop('369410', a, b, v, a=1, seg=3.4, w=.3, **k), loop('395918', a, b, v - 12, seg=5, w=.4))
def mutter(a, b, v=-34, q=.17):  # soft consonants, never a word
    [s('106135', a + i * q, v - 3 * (i % 3), [.15, 3.45, 4.55][i % 3], .16, onset=True, rate=.55 + .07 * (i % 5), lo=300, hi=3200, w=.8, p=.6 * np.sin(i * .7)) for i in range(int((b - a) / q))]
knock = lambda t, v=-17, r=1.5, p=0: (s('389798', t, v, 0, .16, onset=True, rate=r, p=p, w=.35), s('386224', t, v - 9, 0, .06, onset=True, rate=.8, p=p, hi=2500))
open_ = lambda t, v=-28, p=0: (s('341178', t, v, 5.6, 1.0, fi=.15, lo=300, hi=2600, w=.7, rate=1.3, p=p), [ding(t + .1 + i * .07, v - 2 - i, 1.9 + .3 * i, p) for i in range(3)])
water = lambda a, b, v=-34, p=0: loop('71778', a, b, v, seg=5, hi=2600, w=.3, p=p, rate=.7)
sip = lambda t, v=-27, p=0: [s('71778', t + i * .28, v - i, .6 + i, .2, fi=.03, fo=.08, hi=1800, rate=.7, p=p) for i in range(3)]
pour = lambda a, b, v=-31, p=0: s('71778', a, v, 1, b - a, fi=.08, fo=.15, lo=500, hi=4200, rate=1.5, p=p, w=.2)
glass = lambda t, v=-25, p=0: (ding(t, v, 2.3, p), thud(t + .01, v - 4, 2.1, p))
cloth = lambda t, v=-27, r=1, p=0: s('431156', t, v, 0, .45, onset=True, rate=r, p=p, hi=3500)
chair = lambda a, b, v=-26, p=0: [s('332112', a + i * .42, v - 1.5 * (i % 2), .5, .34, rate=.72 + .05 * (i % 3), p=p, hi=3000, fi=.03, fo=.1) for i in range(int((b - a) / .42))]
# a queue in front of a green shop
street(0, 7.3, -36); mutter(2.6, 6.8, -35); [step(.4 + i * .8, -32, .5) for i in range(4)]; ding(3.4, -27, 1.5, -.2)
# what they all get
whoosh(7.25, -20, 1.5); thud(7.4, -20, 1.6); glass(10.25, -21, .3); [thud(a, -18, 1.3, .3) for a in (10.2, 11.25, 15.45, 16.0)]; ding(10.75, -19, 1.9, .3); ding(16.0, -18, 1.9, .3); cloth(13.0, -25)
fire(17.1, 22.3, -38); [glass(18.0 + i * 1.5, -33, .4) for i in range(3)]; tick(17.2, 22.3, -42, -.4); cloth(22.45, -22, 1, -.3); thud(22.5, -23, 1.8, -.3); cloth(24.2, -22, 1, .3); thud(24.25, -23, 1.8, .3); cloth(25.9, -22, 1.1, .3); thud(25.95, -23, 1.7, .3)
whoosh(27.45, -23); thud(29.3, -24, 1.2); glass(31.5, -24, .1); [ding(32.0 + i * .16, -33, 2.0 + .18 * i, .2) for i in range(7)]; sip(36.0, -26); glass(37.4, -30)
# what the potion gives
[s('332112', 39.8 + i * .5, -31, .5, .3, rate=1.3, p=-.3) for i in range(5)]; glass(42.7, -28, .3); glass(43.3, -30, .5); cloth(44.3, -29, 1.3, .2); thud(44.4, -26, 1.4, .1); whoosh(45.9, -28, .6)
street(53, 55.5, -38); whoosh(53.1, -27, 1.5); thud(55.65, -20, 1.6); mutter(55.8, 58.2, -32, .13); thud(58.5, -20, 1.2, .3); tick(58.6, 61.9, -33, .2)
street(61.9, 67.8, -42); cloth(62.9, -29); [step(62.0 + i * .5, -31, .3) for i in range(2)]; fire(62, 67.7, -40)
# the prettiest room
[step(67.9 + i * .62, -32, .4 - .1 * i) for i in range(4)]; cloth(73.2, -27, 1, .3); [s('429112', 72 + i * 1.1, -44, 0, .3, lo=400) for i in range(6)]; cloth(74.9, -29, 1.2, .3); s('341178', 77.3, -33, 5.6, 2, fi=.6, fo=1, hi=900, w=.5, rate=.7)
whoosh(80.05, -26, .6); s('341178', 83.3, -33, 5.6, 2.6, fi=.6, fo=1, hi=900, w=.6, rate=.6, p=-.3)
# cured, sick, cured, sicker
night(87.7, 90.9, -41); night(92.7, 95.8, -41); [(glass(a, -31, .1), pour(a + .15, a + 1.1, -34), sip(a + 1.3, -32, -.3)) for a in (88.3, 93.3)]; [click(a, -24, 1.4, .3) for a in (90.9, 92.75, 95.8)]; [s('341178', a, -31, 5.6, .7, fi=.1, fo=.3, hi=800, w=.4, rate=1.1, p=-.4) for a in (91.3, 96.1)]
tick(97.8, 105.4, -38, .3); [s('367328', a, -27, .5, d, w=.2, p=.2) for a, d in ((98.2, 1.3), (100.0, 1.2))]; [s('367328', 102.65 + i * .45, -25, .5, .22, w=.2, p=.2) for i in range(3)]
# the paper theatre
cloth(105.5, -25, .9); [thud(106.0 + i * .32, -25, 1.9, .1 + .15 * i) for i in range(4)]; cloth(110.0, -25, .9); glass(110.7, -28, .4); [tick(a, b, -36, -.4) for a, b in ((112.6, 115.4),)]; [(cloth(a, -27, 1.4, .3), thud(a + .05, -25, 1.8, .3)) for a in (117.3, 119.8, 121.6)]
tick(123.4, 133.7, -35, -.3); glass(124.4, -29); cloth(130.1, -32, 1.4); cloth(131.65, -32, 1.4)
# the third night
night(133.7, 144.6, -40); [step(134.0 + i * .55, -29, -.2 + .1 * i) for i in range(3)]; thud(135.3, -28, .9, .1); tick(133.8, 144.5, -41, -.4); s('341178', 141, -36, 5.6, 2, fi=.5, fo=1, hi=800, w=.5, rate=.7, p=-.3)
night(144.5, 169.5, -40); chair(144.7, 146.7, -23, .2); [step(144.8 + i * .5, -31, .2) for i in range(4)]; thud(147.65, -23, 1.1, -.4); cloth(148.7, -30, 1, 0); chair(148.6, 149.0, -32); tick(149, 166.2, -37, .3); [s('203374', 153.6 + i * 1.3, -41, 0, .18, onset=True, rate=1.9, p=.4) for i in range(5)]
cloth(160.9, -31, 1, -.3); s('341178', 160.4, -35, 5.6, 1.5, fi=.4, fo=.7, hi=800, w=.5, rate=.8, p=-.3); s('429112', 166.2, -26, 0, .28, onset=True, lo=300, w=.7)
street(169.5, 178.7, -44); [s('431156', 174.1 + i * .35, -37, 0, .2, onset=True, rate=1.9, p=-.2) for i in range(4)]; thud(177.1, -25, .6)
# the only bright one
whoosh(179.0, -26, .55); beat(182, 194, 1.0, -21); s('366086', 191, -24, 0, 3, fi=.8, fo=.3, hi=400, w=.5); s('429112', 194.1, -16, 0, .28, onset=True, lo=300, w=.7); s('341178', 194.8, -27, 5.6, 2.6, fi=.8, fo=.4, hi=1400, w=.5, rate=.6)
# she does not reach for a bottle
whoosh(197.7, -19, 1.5); glass(198.3, -21, -.3); thud(198.35, -19, 1.2, -.3); cloth(199.9, -21, .9); run(200.0, 202.2, -25, .33, .3); thud(202.3, -16, .8, .6)
[s('392404', a, -18, 7.4, .7, rate=1.6, lo=900, p=.2, w=.25) for a in (202.9, 203.6)]; [s('431156', a, v, 0, .5, onset=True, rate=r, p=.2, lo=500) for a, v, r in ((202.85, -14, .8), (203.25, -12, .65), (203.75, -13, .75), (204.4, -12, .6), (205.1, -13, .7), (205.5, -14, .8))]; [thud(205.5 + i * .17, -24, 1.5, .3 * (-1) ** i) for i in range(6)]
# clue
cloth(206.9, -22); thud(206.95, -24, 1.8); [(cloth(a, -23, 1, p_), thud(a + .05, -24, 1.7, p_)) for a, p_ in ((208.9, -.3), (211.6, .3), (213.2, -.3), (217.5, .2), (219.3, .3))]; s('367328', 221.0, -24, .5, 1.1, w=.2, p=.3)
# Mrs Harrow
[step(222.9 + i * .3, -22, -.3) for i in range(5)]; cloth(224.5, -27); cloth(225.8, -29); tick(228, 234.7, -40, .3); s('341178', 228.1, -36, 5.6, 2, fi=.5, fo=1, hi=900, w=.5, rate=.7)
whoosh(234.8, -28, .6); step(237.6, -19, -.1); thud(237.65, -23, .8, -.1); cloth(237.75, -25); street(239, 243.1, -44)
# sixpence, and a long scolding
street(243.1, 255.5, -43); ding(243.3, -24, 1.5, -.4); [step(243.4 + i * .35, -30, -.4) for i in range(3)]; coin(245.7, -17, 1.35, .1); coin(245.98, -24, 1.5, .1); s('367328', 245.45, -27, .5, .35, w=.2, p=.2); mutter(247.3, 251.9, -32, .13); [thud(a, -23, 1.7, .3) for a in (248.3, 249.5, 250.8)]; fire(243.2, 255.5, -40)
# the sum
cloth(255.5, -25, .9); [(cloth(a, -28, 1.4, .3), thud(a + .05, -23, 1.7, .3)) for a in (257.7, 259.8, 261.4, 262.7)]; cloth(263.5, -25, .8); [thud(a, -18, .9, .2) for a in (265.0, 267.6)]; cloth(270.4, -25, .9); chair(272.8, 274.4, -26, .1); thud(274.5, -25, 1.0, .1)
# the next bottle
pour(276.9, 277.8, -26, -.2); cloth(278.0, -22, .8, .1); whoosh(278.1, -24, .9); glass(278.8, -25, .1)
for i in range(3): t = np.arange(int(2.6 * SR)) / SR; f = (430, 512, 585)[i] * (1 + .03 * np.sin(2 * np.pi * (.7 + .3 * i) * t + i)); z = np.sin(2 * np.pi * np.cumsum(f) / SR) + .5 * np.sin(4 * np.pi * np.cumsum(f) / SR) + .25 * np.sin(6 * np.pi * np.cumsum(f) / SR); z *= np.clip(np.sin(2 * np.pi * (.31 + .12 * i) * t + i * 2), 0, 1) ** 1.5 * np.minimum(1, t / .5) * np.minimum(1, (2.6 - t) / .5); add(fx, pan(np.repeat(z[:, None], 2, 1) * db(-41), (-.5, .1, .6)[i]), 280.3)  # mosquitoes: a wing beat is a plain tone
whoosh(283.15, -22); thud(285.1, -22, 1.2); night(288.7, 304.8, -40); tick(288.8, 295.2, -38, .3); glass(291.5, -28, .1); beat(290, 294, 1.0, -23); s('429112', 294.0, -15, 0, .28, onset=True, lo=300, w=.7)
ding(296.5, -33, 1.6, .2); ding(299.0, -35, 1.7, .2); s('366086', 301.4, -20, 0, 2.4, fo=1.6, hi=600, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(123 * SR):int(150 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (303.2, 0), (304.6, -60), (304.8, -60)])
if len(sys.argv) > 5:
    for a in range(0, 305, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
