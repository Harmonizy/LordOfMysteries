"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 279.6; NN = int(DUR * SR); rs = np.random.default_rng(61)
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
music *= env([(0, 0), (12.3, 1), (23.5, 2), (28, 0), (46, 0), (67.4, 1), (74.7, 0), (84.8, 0), (88.4, 3), (91, 0), (98.8, 0), (125.4, 1), (128.6, 3), (134, 0), (141, 1), (171.4, 1), (181, -2), (187, 0), (195, 3), (198.4, 1), (200, 3), (208, 0), (222, 1), (231.4, 3), (234.6, 1), (250.5, 0), (255, 2), (262.4, 0), (276, 2), (279.6, 2)])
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
# a wall in a parlour
tick(0, 7.5, -37, -.3); s('431156', .2, -27, 0, .5, p=-.2); [knock(a, -13, 1.4, .3) for a in (.95, 1.25, 1.55)]; s('431156', 2.0, -26, 0, .4, p=-.2); open_(4.8, -24, .3); s('193058', 6.15, -20, 0, .4, onset=True, rate=.8, p=.3)
whoosh(7.6, -19, 1.5); thud(7.75, -20, 1.6); thud(10.5, -24, 2.0)
# the circus
street(12.3, 18.9, -36); [step(14.7 + i * .49, -25, -.4 + .1 * i) for i in range(9)]; [(whoosh(a, -28, 1.2), thud(a + .12, -20, 1.2 - .15 * i, -.4 + .4 * i)) for i, a in enumerate((19.05, 20.2, 21.5))]
whoosh(23.55, -23); thud(25.6, -22, 1.2); [step(28.0 + i * .52, -27, -.4 + .1 * i) for i in range(7)]; open_(27.9, -22); whoosh(29.7, -26, .7); [click(32.5 + i * .26, -15, 1.0 + .1 * i, -.5 + .25 * i) for i in range(5)]
click(36.45, -12, .9, -.5); s('193058', 36.55, -22, 0, .4, onset=True, p=-.5); click(39.45, -12, 1.0); s('193058', 39.6, -20, 0, .5, onset=True, rate=.7); s('366086', 40.1, -27, 0, 1, hi=400, w=.4, fo=.5); open_(41.9, -27, .5); click(42.55, -12, 1.2, .5); s('71778', 41.0, -32, 0, 3.5, hi=3000, rate=1.2, p=.5); thud(43.9, -16, 1.6, .4)
# promises
street(46, 58.5, -40); [(s('431156', a, -25, 0, .35, onset=True, rate=1.5, p=p_), thud(a + .04, -27, 2.0, p_)) for a, p_ in ((49.9, -.4), (50.3, .4), (50.7, -.4), (51.0, .4), (51.4, -.4), (52.9, .4))]
street(58.5, 67.3, -40); run(63.2, 65.6, -26, .19, .5); [tick(63.2, 65.2, -30)]
# the glove
night(67.3, 74.7, -40); s('332112', 70.0, -22, .5, .7, rate=.9); click(69.9, -20, .9); s('431156', 71.4, -30, 0, .4, hi=2000)
# clue
s('431156', 74.8, -23, 0, .4, onset=True); thud(74.85, -24, 1.8); s('431156', 76.7, -23, 0, .4, onset=True, p=-.4); thud(76.75, -24, 1.8, -.4); thud(78.7, -18, 1.4, -.4); s('431156', 80.2, -23, 0, .4, onset=True, p=-.4); thud(80.25, -24, 1.7, -.4); s('367328', 81.1, -25, .5, 1.2, w=.2, p=.3)
# three tons, one basement
s('366086', 87.6, -20, 0, .9, hi=500, w=.4); crash(88.42, -13, -.1, .7); s('391328', 88.43, -10, onset=True, w=.4, fo=1); thud(88.45, -8, .45); [thud(88.7 + i * .14, -20 - i * .7, .8 + .1 * (i % 4), .5 * (-1) ** i) for i in range(9)]; street(91.1, 96.2, -33); [step(91.3 + i * .4, -30, .6 * (-1) ** i) for i in range(11)]
s('193058', 96.5, -13, 0, .4, onset=True, rate=.8); s('71778', 96.55, -17, 0, 2.6, fo=.6, w=.3, p=-.2); s('366086', 96.55, -20, 0, 2, hi=600, w=.4)
# rubble
[knock(a, -14, .75, .1) for a in (99.9, 100.4, 100.9)]; s('341178', 101.5, -28, 5.6, .8, fi=.1, w=.5, rate=1.5); [thud(102.3 + i * .3, -30, 1.8, .4) for i in range(4)]
open_(105.6, -26, -.4); thud(107.7, -22, 1.6, -.3); [thud(108.7 + i * .09, -20, .8 + .1 * i, .4) for i in range(5)]; thud(109.75, -15, .8, .4)
s('431156', 112.9, -23, 0, .4, onset=True); [thud(a, -19, 1.3, .3) for a in (117.7, 118.9)]; s('367328', 120.2, -25, .5, 2, w=.2); ding(123.1, -25, 2.0)
# a straight line
run(125.8, 132.5, -20, .16); [(open_(a, -28), whoosh(a + .1, -21, 1.5), s('203374', a + .25, -28, 0, .3, onset=True, rate=1.4)) for a in (127.45, 129.4, 131.3)]; s('71778', 132.3, -28, 0, 2, hi=3000, rate=1.2, p=.3); thud(132.5, -17, 1.4); s('71778', 132.6, -22, 0, .6, onset=True, p=.3)
# the last wall
water(134.5, 141, -36, .4); [knock(a, -12, 1.2, -.3) for a in (136.25, 136.55, 136.85)]; [knock(a, -15, 1.7, .4) for a in (138.1, 138.45, 138.8)]
water(141, 151.4, -35, .3); water(151.4, 161.3, -38); [s('71778', 152.0 + i * .7, -29, 1, .5, fi=.1, fo=.3, hi=2000, rate=.8) for i in range(4)]; open_(151.6, -30, -.4); thud(154.7, -15, .9, -.2); s('193058', 158.9, -28, 0, .4, onset=True, rate=.7)
# the trunk
open_(161.4, -26); [step(161.6 + i * .45, -25, -.4 + .15 * i) for i in range(6)]; ding(163.2, -24, 1.8); s('332112', 164.6, -26, .5, .6); s('193058', 166.45, -18, 0, .4, onset=True, p=-.3); click(166.55, -16, 1.0, -.3); run(167.7, 168.1, -18, .13); crash(168.17, -18, .2, .7); thud(168.17, -9, .6, .2); thud(168.65, -14, .9, -.4); [thud(168.9 + i * .14, -23, 1.5, -.4) for i in range(3)]
# he stays
water(171.4, 192.8, -37); s('341178', 177.9, -29, 5.6, 1.5, fi=.3, fo=.8, w=.6, rate=.9, p=-.3); beat(174, 180, 1.0, -26)
[knock(a, -13, .8, -.3 + .15 * i) for i, a in enumerate((184.4, 185.15, 185.95))]; knock(186.84, -10, 1.9, .2); ding(186.86, -20, 1.0, .2); s('366086', 186.85, -24, 0, 1.6, hi=600, w=.7); s('332112', 188.0, -20, .5, 1.4, rate=.6, p=.3); [thud(188.2 + i * .35, -24, 1.1, .3) for i in range(4)]; [s('203374', 188.4 + i * .5, -30, 0, .25, onset=True, rate=1.6, p=.4) for i in range(3)]
s('193058', 194.9, -13, 0, .6, onset=True, rate=.55, w=.5); s('332112', 195.0, -17, .5, 1.6, rate=.5, w=.5); s('71778', 195.6, -22, 0, 2.8, fi=.4, fo=1, hi=2400, rate=.7)
# out of the bakery
street(198.5, 207.9, -34); s('366086', 199.1, -20, 0, 1, hi=500, w=.4); s('391328', 199.98, -12, onset=True, w=.4, fo=1); crash(200.0, -13, 0, .8); s('71778', 200.0, -15, 0, 4, fo=2, w=.3); [thud(200.4 + i * .13, -18 - .3 * i, 1.0 + .12 * (i % 4), .6 * (-1) ** i) for i in range(18)]; thud(201.6, -12, .8, -.3)
night(208, 212.4, -40); [s('431156', 208.4 + i * .3, -31, 0, .2, onset=True, rate=1.8) for i in range(5)]; whoosh(210.0, -26, 1.3)
# one sandwich
thud(212.9, -12, .5); s('203373', 213, -26, 0, .6, onset=True, rate=.6); click(218.2, -10, .8); s('332112', 218.4, -17, .5, 1.2, rate=.55, w=.4); whoosh(219.35, -22, 1.2); ding(219.6, -19, 1.9)
# a hundred
street(222.1, 234.8, -39); [step(222.5 + i * .6, -32, .6) for i in range(8)]; run(231.4, 234.3, -29, .2, .5); jing(233.6, -26)
# the sum
s('367328', 234.8, -26, .5, 1.4, w=.2); [thud(a, -22, 1.5, .3) for a in (237.4, 239.2)]; [thud(a, -18, .9, p_) for a, p_ in ((242.2, -.4), (243.6, .4), (245.4, -.4))]; open_(247.0, -26)
s('341178', 250.6, -27, 5.6, 1.4, fi=.2, hi=1200, w=.4, rate=.8); whoosh(252.6, -22, .9); jing(253.1, -28); s('391328', 254.95, -15, onset=True, w=.5, fo=.8); whoosh(255.9, -20, .6); [whoosh(257.1 + i * .12, -28, 1.8 + .1 * i, .4 * (-1) ** i) for i in range(5)]; [s('106135', 257.4 + i * .06, -30, .15, .12, onset=True, rate=1.6, p=.6 * (-1) ** i) for i in range(28)]
whoosh(259.35, -23); thud(260.1, -22, 1.2); water(262.4, 270.4, -38); s('341178', 262.5, -30, 5.6, 3, fi=.5, fo=1.5, w=.7, rate=.7, p=-.3); beat(264.2, 268, 1.0, -21); s('429112', 268.0, -14, 0, .28, onset=True, lo=300, w=.7)
night(270.4, 279.6, -40); s('349275', 271.4, -30, w=.4, onset=True, rate=1.6, p=.2); s('349275', 273.9, -33, w=.4, onset=True, rate=1.7, p=.2); s('366086', 276.4, -20, 0, 2.4, fo=1.6, hi=600, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(141 * SR):int(155 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (278.0, 0), (279.4, -60), (279.6, -60)])
if len(sys.argv) > 5:
    for a in range(0, 280, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
