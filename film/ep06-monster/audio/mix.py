"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 253.0; NN = int(DUR * SR); rs = np.random.default_rng(61)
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
music *= env([(0, 0), (15, 1), (27, 0), (54, 1), (69, 0), (82.4, 1), (87.2, 1), (106, 0), (117.8, 1), (126, 0), (150, 1), (162, 2), (165.6, 0), (172.6, 2), (177.9, 2), (180.6, -2), (185.6, 0), (193.6, 3), (197.3, 1), (207.6, 3), (211.6, 3), (212.4, 0), (238, 1), (243.5, 2), (253, 2)])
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
# thanks, pot, water
street(0, 12.4); whoosh(1.25, -29, 1.5, -.2); s('431156', 1.95, -22, 0, .4, onset=True, rate=1.5, p=.3); whoosh(3.6, -26, 1.2, .1); whoosh(3.95, -25, .9, .3); thud(4.32, -14, .8, .3); crash(4.33, -16, .3, .8)
s('189504', 7.0, -14, onset=True, w=.3, p=.3, fo=.3); [step(8.4 + i * .45, -29) for i in range(9)]; s('219047', 9.4, -38, w=.9, hi=2500, p=.6)
whoosh(12.3, -23); s('209941', 12.5, -29, 0, 3, fi=.2, fo=1, w=.5)
# the potion and its three lucky things
s('137229', 15.6, -34, 0, 4.8, fi=.3, fo=.8, w=.3); ding(15.8, -26, 1.2); [ding(a, -25, r, p_) for a, r, p_ in ((21.1, 1.3, -.4), (22.6, 1.5, 0), (24.0, 1.7, .4))]; jing(25.1, -25)
whoosh(27.2, -27, 1.5); s('203374', 28.8, -22, 0, .3, onset=True, rate=.8); [thud(28.85 + i * .22, -23, 1.1 + .15 * i, .2 + .2 * i) for i in range(3)]
# senses, and the telegram with holes
loop('395918', 31.0, 35.8, -40, seg=6, w=.3); s('367328', 35.4, -28, .5, 1.0, w=.2); thud(35.65, -26, 1.6, -.4); thud(37.2, -25, 1.6, .4); s('431156', 39.6, -26, 0, .6); [s('332112', 40.2 + i * .75, -25, .5, .5, rate=1.1, p=.2) for i in range(3)]
# the office
tick(42.3, 46.4, -36, .3); [s('431156', 42.6 + i * .7, -29, 0, .4, onset=True, rate=1.4, p=-.3) for i in range(4)]; [s('204466', 43.0 + i * .31, -33, 0, .2, onset=True, rate=1.8, p=.4) for i in range(6)]; whoosh(45.0, -24, .8)
# what she sees
s('366086', 46.5, -20, 0, 1.8, fo=1.2, hi=600, w=.5); s('429112', 46.5, -18, 0, .3, onset=True, lo=400, w=.4); crash(47.0, -22, 0, 1.4); whoosh(48.7, -25, 1.0); crash(49.25, -13, 0, 1.1); thud(50.25, -16, 1.2); loop('395918', 46.5, 54.2, -36, seg=6, w=.4); s('366086', 51.75, -15, 0, 2.4, fo=1.8, hi=700, w=.6)
s('333397', 54.3, -20, 0, .8, w=.2); beat(54.5, 57.5, .62, -21); tick(55.5, 60, -29, .2)
tick(60, 64.2, -37); thud(62.1, -11, .8, .2); s('203374', 62.1, -18, 0, .3, onset=True, rate=.7, p=.2); s('431156', 62.9, -28, 0, .4)
street(64.3, 69, -39); [step(64.4 + i * .4, -31 - i * .8, .3 * (-1) ** i) for i in range(11)]
# the board
s('431156', 69.2, -26, 0, .5); [thud(a, -25, 1.8, p_) for a, p_ in ((70.55, -.4), (72.3, .2), (72.55, .4), (72.6, .3))]; s('332112', 71.5, -21, .5, .6, rate=.9, p=-.3); whoosh(73.2, -30, 1.8); s('332112', 74.5, -24, .5, .7, rate=1.0)
street(75.7, 95, -40); [step(75.9 + i * .3, -33, .3) for i in range(5)]; ding(79.4, -30, 1.4, -.3); s('219047', 80.6, -36, w=.9, rate=1.3, p=-.5)
# running
run(82.4, 85.9, -24); whoosh(86.1, -20, 1.2); s('431156', 86.35, -24, 0, .5); step(87.2, -22); s('431156', 87.35, -27, 0, .5); s('263483', 87.7, -17, 1, 3.6, fi=.7, fo=1.0, w=.3, p=.2); whoosh(88.55, -22, .7); s('219047', 91.0, -38, w=.9, p=.4)
beat(91.6, 94.4, .75, -20); [ding(91.8 + i * .7, -33, 2.0) for i in range(4)]; step(94.7, -29); step(95.2, -30); s('395918', 95.4, -38, 0, 3, fi=.6, fo=.8, w=.3)
# the kitchen, the boiler
loop('369410', 98.2, 101.8, -38, a=1, seg=3.4, p=-.5); s('193058', 98.6, -27, 0, .4, onset=True, p=-.2); run(99.5, 100.3, -30, .19, .4); s('235255', 100.4, -60, 0, .2)
s('341178', 101.7, -22, 5.6, 2.1, fi=.4, hi=900, w=.4, rate=.55); steam(101.8, 106, -27); [s('193058', 102.2 + 3.4 * (i / 12) ** .7, -26 + .6 * i, 0, .2, onset=True, rate=1 + .04 * i, p=.4 * (-1) ** i, w=.3) for i in range(13)]
# they laugh; the milk
s('203374', 108.15, -26, 0, .3, onset=True); [s('389798', 108.3 + i * .22, -31, 0, .15, onset=True, rate=1.8, p=.5 * (-1) ** i) for i in range(5)]; s('377987', 109.5, -27, 0, .5, onset=True, rate=1.1); whoosh(111.45, -24, 1.3); [s('137229', 111.7, -28, 0, 1.6, fi=.1, fo=.5, rate=.7)]
# deeper
loop('395918', 113.8, 126, -33, seg=6, w=.5); beat(114, 118, .8, -22); [(s('106135', 119.7 + i * .28, -29, .15, .2, onset=True, rate=.6, w=.7, p=.6 * (-1) ** i)) for i in range(9)]; s('366086', 122.75, -12, 0, 3, fo=2, hi=500, w=.6); s('341178', 122.9, -18, 5.6, 2.6, fi=.3, hi=900, w=.6, rate=.45); beat(123, 126, .45, -18)
s('333397', 126.05, -17, 0, .8, w=.2); beat(126.4, 129, .6, -23); tick(128.6, 131.4, -28, -.1); tick(131.4, 135.6, -38)
s('431156', 131.6, -27, 0, .7); jing(134.0, -25)
# typing it out
[s('204466', a, -20 - 3 * (i % 2), 0, .12, onset=True, rate=2 + .15 * (i % 3), w=.1, p=.1) for i, a in enumerate(np.arange(136.2, 141.4, .105)) if i % 9 != 8]; [ding(a, -25, 1.8) for a in (137.4, 138.9, 140.2)]; thud(141.8, -12, .8); s('203374', 141.82, -20, 0, .3, onset=True, rate=.7)
s('367328', 143.0, -25, .5, 1.3, w=.2); coin(143.4, -14, .95); [coin(144.3 + i * .037, -23, 1.25 + .02 * i, -.5 + .05 * i) for i in range(20)]; [thud(146.7 + i * .22, -26, 1.7, .2 * i) for i in range(4)]
# the stampede
run(148.5, 151.2, -19, .11, -.3); run(148.6, 151.2, -21, .13, .3); s('171233', 148.4, -20, 1, .7, rate=1.5); [whoosh(148.8 + i * .55, -23, 1.3, .5 * (-1) ** i) for i in range(4)]; street(151.1, 162, -41); run(151.4, 152.1, -22, .13, .6); whoosh(152.0, -21, .9, .3); s('395280', 152.1, -60, 0, .2); s('431156', 152.6, -25, 0, .5, p=.3)
[ding(155.9 + i * .5, -26, 1.2 + .2 * i, -.4 + .3 * i) for i in range(3)]; s('333397', 157.5, -20, 0, .6, w=.2); beat(157.7, 159, .5, -20)
run(159.0, 160.4, -22, .16); thud(160.2, -22, 1.5); s('171233', 160.3, -24, 1, .8, p=.1, w=.3)
steam(161.9, 175.6, -26); run(162.0, 165.5, -22, .23); s('341178', 162.0, -25, 5.6, 2.4, hi=700, w=.5, rate=.5); [s('193058', 162.3 + i * .55, -28, 0, .3, onset=True, rate=.9 + .1 * (i % 3), w=.5, p=.5 * (-1) ** i) for i in range(20)]
beat(165.7, 172.5, .62, -15); s('395918', 168.2, -26, 0, 1.6, fi=.3, fo=.4, p=-.7, w=.5); ding(169.8, -24, 1.3, .6)
s('333397', 172.7, -24, 0, .6, p=.3); run(174.0, 175.7, -19, .2); run(174.05, 175.7, -23, .16, .2)
s('429112', 175.75, -16, 0, .28, onset=True, lo=400, w=.4); s('429112', 176.75, -11, 0, .28, onset=True, lo=300, w=.6)
# 8.17
s('391328', 177.9, -8, onset=True, w=.4, fo=1); s('366086', 177.92, -10, 0, 3.4, fo=2, hi=700, w=.5); s('74892', 177.95, -13, 0, 4.5, onset=True, w=.3, fo=3); crash(178.1, -13, .4, .8); crash(178.5, -16, -.4, 1); [thud(178.7 + i * .17, -19 - i * .4, .7 + .12 * (i % 4), .6 * (-1) ** i) for i in range(12)]; steam(178.4, 184, -30)
[s('389798', 180.8 + i * .16, -23 - i * .5, 0, .2, onset=True, rate=1.3 + .1 * (i % 5), p=-.4) for i in range(15)]; loop('395918', 180.6, 198, -40, seg=6, w=.3); ding(183.6, -30, 1.3)
tick(185.7, 187.2, -34); s('203374', 188.0, -28, 0, .5, onset=True, rate=1.6); thud(189.1, -28, 1.4); whoosh(190.2, -31, .8); whoosh(193.8, -24, .7); street(193.5, 212, -42)
[thud(198.6 + i * .8, -32, 1.6, .5 * (-1) ** i) for i in range(3)]; whoosh(201.65, -24, 1.4); coin(201.75, -22, 1.2)
ding(209.95, -28, 1.7)
# the scales
s('367328', 211.8, -26, .5, 1.4, w=.2); s('431156', 212.2, -32, 0, .8); [thud(a, -22, 1.5, -.4) for a in (214.55, 215.5, 216.75)]; [thud(a, -20, 1.2, .4) for a in (219.0, 219.95, 221.25)]; s('193058', 216.9, -30, 0, .4, onset=True, rate=.8); s('193058', 221.4, -28, 0, .4, onset=True, rate=.8)
street(223.2, 227.6, -40); [step(223.4 + i * .45, -29) for i in range(9)]; whoosh(223.6, -26, 1.1); thud(224.4, -15, .8, -.2); crash(224.4, -18, -.2, .8); s('366086', 225.3, -24, 0, 2, fi=.2, hi=500, w=.5); thud(226.95, -22, .6)
# cogs
loop('375533', 227.5, 240, -30, seg=5, w=.3); ding(227.8, -28, 1.0); whoosh(232.4, -26); whoosh(237.0, -23); s('209941', 237.1, -28, 0, 3, fi=.2, fo=1, w=.5); click(237.25, -16, 1.0)
night(240, 243.5, -41); ding(240.4, -29, 1.3, -.3); beat(241.9, 243.5, .5, -20)
loop('369410', 243.4, 249.4, -22, a=1, seg=3.4, w=.3); loop('395918', 243.4, 249.4, -36, seg=5, w=.4); beat(243.6, 249, 1.0, -22)
s('366086', 249.15, -18, 0, 2.4, fo=1.8, hi=600, w=.5); s('209941', 249.2, -31, 0, 3, fi=.2, fo=1, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(162 * SR):int(176 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (251, 0), (252.8, -60), (253, -60)])
if len(sys.argv) > 5:
    for a in range(0, 250, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
