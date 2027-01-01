"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 271.7; NN = int(DUR * SR); rs = np.random.default_rng(62)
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
music *= env([(0, 0), (6.6, 1), (11.6, 1), (21.6, 2), (27, 0), (54, 1), (69, 0), (89.2, 1), (103.4, 0), (112.9, 1), (118, 3), (125, 0), (130.9, 1), (134.1, 2), (138.4, 0), (148, 3), (153.6, 0), (163.4, -1), (172.6, 0), (177, -3), (179.2, -4), (182, 0), (189, 1), (195, 0), (206, 2), (218.6, 0), (239.4, 2), (247.2, 0), (255, 0), (262.4, 1), (267.8, 1), (268.4, -4), (271.7, -4)])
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
roar = lambda t, v=-14, d=1.3, r=.42, p=0: (s('71778', t, v, 0, d, fi=.05, fo=.5, lo=60, hi=900, rate=r, w=.4, p=p), s('366086', t, v - 3, 0, d, hi=500, rate=.8, w=.4, p=p))
snore = lambda t, v=-27, p=0: s('71778', t, v, 1, .9, fi=.35, fo=.45, lo=80, hi=700, rate=.45, w=.3, p=p)
hinge = lambda t, v=-20, d=1.6, r=.5, p=0: s('332112', t, v, .5, d, rate=r, w=.5, p=p)
shut = lambda t, v=-26, p=0: [ding(t + i * .07, v - i, 2.6 - .3 * i, p) for i in range(3)]
clap = lambda a, b, v=-27, q=.055: [s('106135', a + i * q, v - 2 * (i % 3), .15, .10, onset=True, rate=1.5 + .1 * (i % 5), lo=500, w=.6, p=.7 * np.sin(i * 1.7)) for i in range(int((b - a) / q))]
def whistle(t, d, v=-19):  # a policeman's pea whistle: two close tones, chopped by the pea
    n_ = int(d * SR); q = np.arange(n_) / SR; x = (np.sin(2 * np.pi * 2350 * q) + .7 * np.sin(2 * np.pi * 2790 * q)) * (.62 + .38 * np.sin(2 * np.pi * 34 * q)) * np.minimum(1, q / .03) * np.minimum(1, (d - q) / .06); x = np.repeat((x * db(v) * .8)[:, None], 2, 1); add(fx, x, t); add(wet, x * .35, t)
# who broke the plate
tick(0, 6.5, -36, -.3); s('203374', .33, -13, onset=True, w=.3, rate=1.5); s('203374', .5, -22, onset=True, w=.3, rate=2.0, p=.3); s('431156', 2.7, -26, 0, .4, p=-.3); s('431156', 2.95, -27, 0, .4, p=.3); s('193058', 4.1, -24, 0, .35, onset=True, rate=1.1); shut(5.2, -24)
open_(6.7, -25, -.4); thud(6.75, -26, 2.0, -.4); whoosh(9.1, -17, 1.5, .2); run(9.3, 11.4, -24, .17, .4)
# one second
water(11.6, 21.7, -35); s('341178', 12.0, -31, 5.6, 2.5, fi=.4, fo=1.2, w=.7, rate=.8, p=-.4); beat(17.8, 21.5, 1.2, -21); s('429112', 18.0, -20, 0, .28, onset=True, lo=300, w=.7)
whoosh(21.75, -23); whoosh(24.3, -21, .8); thud(25.2, -20, 1.1)
# the bar
street(27, 44.4, -35); mutter(27.2, 34, -38, .21); s('193058', 29.4, -21, 0, .35, onset=True, rate=1.3, p=-.3); s('193058', 31.0, -20, 0, .35, onset=True, rate=1.0); coin(32.9, -20); [step(34.4 + i * .3, -25, .7 - .1 * i) for i in range(6)]; open_(36.25, -25, -.2); whoosh(37.3, -24, 1.3, -.2); shut(38.3, -26, -.2)
thud(39.9, -20, 1.7, .3); s('431156', 39.9, -22, 0, .4, onset=True, p=.3); s('193058', 41.1, -20, 0, .35, onset=True, rate=1.5); coin(43.4, -19, 1.1, .1)
# paper stage
s('367328', 44.5, -26, .5, 1.2, w=.2); open_(46.2, -26); [step(48.4 + i * .2, -29, .1 * i) for i in range(6)]; shut(49.7, -25); thud(52.15, -17, .9, -.4)
# a habit
thud(54.25, -24, 1.7); whoosh(56.4, -20, 1.4, -.4); s('431156', 57.15, -23, 0, .4, onset=True); [s('431156', 57.4 + i * .16, -28, 0, .2, onset=True, rate=1.5) for i in range(4)]; whoosh(58.6, -20, 1.4); thud(59.5, -24, 1.7, .4); open_(61.4, -26, .4); whoosh(62.0, -20, 1.4, .3); [step(62.1 + i * .23, -27, .4) for i in range(6)]
street(63.6, 89, -39); thud(64.4, -24, 1.8, -.3); run(66.6, 69, -23, .15, .4)
# the cage
[snore(a, -29, .3) for a in (69.6, 72.0)]; click(71.0, -11, .9, .3); hinge(71.2, -19, 1.3, .6, .3); thud(73.7, -13, .6, .5); s('366086', 73.7, -18, 0, .9, hi=500, w=.5); [snore(a, -27, .4) for a in (75.0, 77.2)]; open_(78.0, -26, -.4); run(78.3, 79.6, -21, .13, -.2); whoosh(79.6, -19, 1.4, -.5)
shut(81.4, -25, -.4); shut(82.4, -30, -.4); click(83.4, -12, .8, .3); [s('193058', 83.6 + i * .55, -29 - i, 0, .3, onset=True, rate=1.7, p=.3) for i in range(5)]; snore(85.6, -25); s('193058', 87.6, -19, 0, .4, onset=True, rate=.8)
# hide and seek
street(89.2, 103.2, -38); run(89.3, 90.5, -26, .17, .4); [step(93.4 + i * .3, -33, .2) for i in range(2)]; [thud(98.4 + i * .145, -27, 2.0, .3) for i in range(12)]; open_(101.3, -26); whoosh(102.2, -21, 1.4); shut(103.0, -28)
# she waits
night(103.4, 112.9, -39); tick(105, 110, -33, -.3); [s('71778', a, -36, 1, .4, fi=.1, fo=.2, hi=2000, rate=.8, p=-.4) for a in (104.5, 107.2, 109.2)]
# the lion goes for a walk
snore(113.0, -20); s('193058', 114.1, -19, 0, .4, onset=True, rate=.8); hinge(115.2, -23, .8, .7); street(116.2, 125.6, -32); [thud(116.3 + i * .42, -22, .7, -.4) for i in range(4)]; run(118.4, 119.9, -17, .07, .2); [s('193058', 118.5 + i * .2, -26, 0, .2, onset=True, rate=1.4 + .2 * i, p=.4) for i in range(5)]; whistle(119.95, .75); whistle(120.85, .95); s('193058', 122.05, -15, 0, .4, onset=True, rate=.7); thud(122.4, -15, .8); run(123.0, 124.7, -16, .1, 0); crash(124.95, -19, 0, .8); thud(125.0, -13, .6)
# five o'clock
tick(125.7, 128.4, -30); s('193058', 127.1, -21, 0, .4, onset=True); run(127.5, 128.4, -26, .15); night(128.4, 153.4, -38); open_(128.6, -24, -.4); whoosh(129.4, -24, 1.2, -.3); [step(129.5 + i * .25, -26, -.3 + .1 * i) for i in range(4)]; jing(131.0, -28)
hinge(135.4, -13, 2.3, .38, .4); s('366086', 135.6, -26, 0, 2, hi=400, w=.6, p=.4); roar(136.4, -23, 1.2, .3, .4)
# a plan
beat(138.6, 143.6, .9, -21); [snore(a, -24, .4) for a in (138.8, 141.0, 143.0, 145.4)]; [thud(138.9 + i * .7, -25, .6, .4) for i in range(3)]; open_(144.0, -23, -.4); [step(144.3 + i * .4, -29, -.2) for i in range(3)]; s('431156', 146.1, -29, 0, .4, hi=2000, p=-.2)
[step(149.4 + i * .33, -24, -.1 - .08 * i) for i in range(5)]; whoosh(150.8, -24, .9, -.4); shut(151.6, -23, -.4); s('341178', 151.4, -28, 5.6, 1.3, fi=.2, fo=.7, w=.7, rate=.7, p=-.4); roar(152.4, -29, .9, .3, .4)
# I do not know
street(153.6, 177, -37); mutter(153.7, 156.6, -40, .23); beat(158.4, 163.2, 1.0, -24); s('431156', 162.4, -29, 0, .4, hi=2000)
[knock(a, -13, 1.0, -.3) for a in (166.45, 166.8, 167.15)]; [knock(a, -15, .9, -.3) for a in (167.75, 168.0, 168.25)]
# one sandwich
[step(172.8 + i * .5, -23, -.3 + .06 * i) for i in range(7)]; s('431156', 173.2, -28, 0, .4, onset=True, p=-.2); thud(175.2, -26, 1.8, .3); hinge(175.9, -23, .9, .5)
[snore(a, -20, -.1) for a in (177.1,)]; s('193058', 178.6, -23, 0, .3, onset=True, rate=1.5); roar(179.18, -9, 1.3); thud(179.6, -10, .6, .3); [thud(179.8 + i * .17, -17 - (i % 3), .8 + .12 * (i % 5), .5 * (-1) ** i) for i in range(13)]; [s('193058', 179.9 + i * .33, -22, 0, .25, onset=True, rate=1.0 + .2 * (i % 3), p=.3 * (-1) ** i) for i in range(6)]; s('203374', 180.6, -20, 0, .5, onset=True, p=.4); s('431156', 180.3, -18, 0, .4, onset=True); run(180.1, 181.9, -23, .15, .2)
# out
street(182, 206, -36); run(182.2, 183.3, -24, .16); clap(182.6, 185.6, -36); [step(183.7 + i * .42, -24, -.1) for i in range(4)]; click(186.8, -14, .8, .3); s('193058', 187.0, -22, 0, .4, onset=True, rate=.8, p=.3); roar(187.55, -20, .45, .5)
s('431156', 192.4, -32, 0, .4, hi=2000); [s('431156', 195.5 + i * .3, -27, 0, .2, onset=True, rate=1.7 + .1 * (i % 3), p=-.2) for i in range(8)]; s('431156', 198.15, -23, 0, .4, onset=True); [s('431156', 200.7 + i * .12, -26, 0, .3, p=-.4 + .25 * i) for i in range(4)]; whoosh(202.7, -21, 1.3, .2); shut(203.2, -23, .2); shut(204.2, -29, .2)
# a room without a door
s('341178', 206.2, -29, 5.6, 3, fi=.5, fo=1.5, w=.9, rate=.6); shut(207.6, -26, -.3); night(206, 218.5, -41); beat(210, 217.6, 1.3, -25); s('431156', 214.6, -32, 0, .4, hi=1500, w=.8)
# the sum
s('367328', 218.6, -26, .5, 1.4, w=.2); [thud(a, -22, 1.5, .3) for a in (221.6, 222.9)]; [open_(224.8 + i * .55, -30, -.5 + .3 * i) for i in range(4)]; [step(225.2 + i * .2, -30, -.6 + .07 * i) for i in range(17)]; thud(226.1, -18, .9, -.4); thud(228.3, -18, .9, .4); hinge(232.8, -24, .4, .8); thud(233.12, -12, .8); click(233.2, -10, .9, .3); ding(233.4, -22, 1.8, .4)
s('341178', 235.1, -27, 5.6, 1.3, fi=.2, hi=1200, w=.4, rate=.8); whoosh(237.1, -22, .9); jing(237.6, -28); whoosh(239.45, -22); s('391328', 239.5, -16, onset=True, w=.5, fo=.8); [step(242.3 + i * .4, -29) for i in range(3)]; s('391328', 243.78, -13, onset=True, w=.5, fo=1); s('71778', 243.8, -19, 0, 1.6, fo=1, w=.4); clap(244.9, 247.3, -22, .035)
# a real door
night(247.2, 271.7, -38); [step(247.7 + i * .42, -24, -.6 + .06 * i) for i in range(6)]; s('431156', 252.9, -31, 0, .5, hi=2000, p=-.3); [knock(a, -12, 1.25, -.25) for a in (255.25, 255.65, 256.05)]; [step(256.4 + i * .4, -37, .3) for i in range(3)]; click(261.05, -17, 1.2, .3); s('341178', 261.0, -32, 5.6, 1.2, fi=.2, fo=.6, hi=900, w=.6, rate=.7)
s('332112', 265.0, -23, .5, .5, rate=.7, w=.4); thud(265.45, -13, .7); click(265.6, -14, .8); s('366086', 268.4, -20, 0, 2.4, fo=1.4, hi=600, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(103.5 * SR):int(112.5 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (270.2, 0), (271.5, -60), (271.7, -60)])
if len(sys.argv) > 5:
    for a in range(0, 270, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
