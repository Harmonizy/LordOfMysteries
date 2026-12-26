"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 247.75; NN = int(DUR * SR); rs = np.random.default_rng(41)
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
music *= env([(0, 1), (13, 0), (13.2, 2), (15.5, 0), (66.8, 0), (67, 2), (68.5, 0), (93.4, -3), (94.8, 1), (112, 0), (115, 3), (117, 2), (117.6, -1), (126.4, -3), (132.9, -2), (138, -3), (147, -1), (149.3, 2), (154.05, 4), (154.15, -50), (155.3, -50), (155.6, -2), (158.4, 1), (163, 0), (178, -1), (181, 1), (189, 1), (190, -1), (209, 0), (217.6, 0), (225.5, 3), (228.5, 0), (236.3, 3), (240.7, 1), (247.7, 2)])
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
# she walks past; dark; riches
night(0, 7.7); [step(.35 + i * .49, -29, -.6 + .18 * i) for i in range(8)]; whoosh(1.75, -25); s('431156', 1.95, -22, 0, 1.1, w=.2); tick(2.2, 4, -34, .2)
s('209941', 5.3, -27, 0, 2.6, fi=.3, fo=.6, w=.5); [ding(5.7 + i * .33, -33, 1.7 + .2 * (i % 3), .5 * (-1) ** i) for i in range(5)]
[ding(8 + i * .4, -34, 2, .4 * (-1) ** i) for i in range(4)]; [s(c, 9.75 + i * .09, -23 - i, onset=True, d=.7, p=.4 * (-1) ** i, rate=.8 + .1 * i) for i, c in enumerate(('164219', '63523', '349275', '378917', '164219', '235481'))]; s('431156', 10.3, -28, 0, 1.6, w=.2); tick(10.6, 13, -31, .3)
whoosh(13.05, -23); s('209941', 13.1, -29, 0, 3, fi=.2, fo=1, w=.5)
# key spin; potion; ingredients
s('319808', 16.5, -26, onset=True, p=-.3); s('319808', 17.0, -29, onset=True, rate=1.2, p=-.3); whoosh(16.5, -33, 1.8)
loop('395280', 20.6, 36.5, -36, a=1.4, seg=3.4, hi=3500, w=.1); s('94987', 22.9, -33, 0, 1.2); s('418853', 24.5, -25, .3, 1.3, w=.05); s('336606', 25.8, -27, w=.2); whoosh(26.4, -31)
s('203374', 28.55, -33, 0, .3, rate=1.6); s('189504', 28.9, -26, 0, .6, onset=True); [s('189504', a, -36, 0, .15, rate=1.8, onset=True) for a in np.arange(29.8, 31, .16)]; [s('189504', a, -30, 0, .22, rate=1.2, onset=True) for a in (31.8, 32.05, 32.3, 32.6)]; [ding(34.2 + i * .16, -38, 2.4) for i in range(9)]
# nine snips
s('367328', 36.5, -26, .5, 1, w=.2)
for i in range(9): a = 37.25 + i * .46; s('397609', a + .13, -19, onset=True, d=.25, rate=1.3 + .05 * (i % 3), p=.05); ding(a + .5, -33, 2.4)
# pawned
tick(42.6, 57, -40, .3); s('431156', 43.0, -29, 0, 2, w=.2); s('431156', 45.6, -27, 2, 1.6, w=.2); [coin(48.75 + i * .16, -23, 1.2 + .05 * i, .3) for i in range(5)]; s('125956', 42.5, -34, .1, 1.6, w=.3, hi=2500)
s('431156', 53.5, -23, 0, 2.4, w=.2); ding(54.8, -30, 1.7); ding(56.0, -31, 1.9)
# the theatre: a fist, a gun
s('367328', 57.75, -26, .5, 1.4, w=.2); [step(58.0 + i * .35, -24, -.5 + .08 * i) for i in range(6)]; s('431156', 60.0, -32, 0, .8); [thud(61.4 + i * .12, -28, 1.7) for i in range(5)]; s('336606', 63.3, -27, w=.1); whoosh(64.7, -27, .9); s('333397', 65.3, -28, 0, .8, w=.2); click(66.2, -20)
s('391328', 66.93, -7, 0, 1.2, onset=True, w=.5); s('367328', 67.4, -28, .5, 1)
# three nights, notebook
night(68.7, 76.3, -36); s('219047', 69.2, -31, w=.8, hi=2500, p=.5); s('219047', 71.9, -32, w=.8, hi=2500, p=.5); s('219047', 74.3, -33, w=.8, hi=2500, p=.5); s('263483', 72.6, -38, 1, 2, w=.4, p=-.6)
s('332112', 76.2, -26, .5, .9); loop('378402', 76.4, 82.3, -31, seg=3, a=1, w=.05); s('173080', 78.2, -29, 0, 1.6); s('173080', 81.4, -28, 0, 1)
# three locks
whoosh(82.5, -25, 1.4); [whoosh(83.5 + i * .22, -30, 1.8, .4 * (i - 1)) for i in range(3)]; [s('319808', 84.9 + i * .3, -31, onset=True, rate=1.3) for i in range(3)]
for i, a in enumerate((86.1, 86.6, 87.1)): click(a, -12, 1.3 + .12 * i, .4 * (i - 1)); s('363181', a + .03, -22, .7, .3, onset=True, rate=1.6, p=.4 * (i - 1))
whoosh(88.0, -27); [s('319808', 88.3 + i * .37, -24, onset=True, rate=.85 + .1 * (i % 3)) for i in range(5)]
# dark room, bells
s('273466', 90.5, -31, .6, 1.6, w=.4, hi=2200, rate=1.1); [step(92.0 + i * .8, -36) for i in range(3)]; s('209941', 94.6, -30, 0, 4, fi=.4, fo=1.5, w=.6); [ding(97.6 + i * .3, -36, 2.3 + .2 * i, .5) for i in range(3)]
# the sense; the needle
[s('219047', 100.8 + i * 1.2, -33, rate=2.2, w=.9, lo=500) for i in range(4)]; [ding(101.3 + i * .37, -36, 1.8 + .15 * (i % 4), .7 * (-1) ** i) for i in range(11)]
[(whoosh(105.75 + a, -30, 2), s('164219', 105.95 + a, -29, onset=True, rate=1.9)) for a in (.7, 1.35, 1.9, 2.5, 2.95, 3.3, 3.6)]; s('171233', 109.6, -29, 1, 1.7, rate=1.3)
# everything shouts
[ding(112.6 + i * .17, -34 + .5 * i, 1.4 + .3 * (i % 4), .8 * (-1) ** i) for i in range(14)]; loop('94987', 113, 117.4, -31, seg=5); [s(('164219', '63523', '203374', '378917', '386224')[i % 5], 114.8 + i * .13, -24, onset=True, d=.4, p=.8 * (-1) ** i, rate=.9 + .15 * (i % 4)) for i in range(19)]; s('320571', 114.9, -31, 1, 2.4)
# snoring; the tooth
[step(117.8 + i * .52, -36, -.5 + .1 * i) for i in range(6)]
s('235255', 117.8, -26, 7.6, 2.2, fi=.4, fo=.6, p=.4); s('235255', 121.0, -21, 7.6, 2.2, fi=.4, fo=.6); s('235255', 124.1, -25, 7.6, 2.0, fi=.4, fo=.5, p=.3); ding(121.55, -21, 1.5); ding(122.6, -26, 1.8); s('336606', 123.8, -30, w=.1)
# price; hush
[ding(126.5 + i * .3, -34, 1.6 + .2 * (i % 3), .7 * (-1) ** i) for i in range(11)]; tick(129.8, 133, -29); whoosh(133.5, -32, .8); tick(133.6, 138, -36)
# the swap: breathing, tick, coins
s('235255', 137.9, -29, 7.6, 2.2, fi=.4, fo=.6, p=-.3); s('235255', 141.6, -31, 7.6, 2.2, fi=.4, fo=.6, p=-.3); s('235255', 144.9, -31, 7.6, 2.0, fi=.4, fo=.6, p=-.3); s('431156', 138.05, -25, 0, 1.5, w=.15); s('367328', 140.0, -35, .5, .6)
[coin(a + .17, -21, 1.3, .2) for a in (141.05, 142.05, 143.05, 146.35)]
for k in range(4): s('363181', 144.9 + k * .7, -25, .7, .35, onset=True, hi=220, rate=.75)
# he wakes: click, click
s('265754', 149.4, -23, 9.6, 1.0, hi=2600, w=.2); whoosh(150.6, -22, 1.1); s('363181', 151.0, -20, .7, .3, onset=True, rate=1.3); s('171233', 153.3, -22, 1, .45, rate=1.6)
for k in range(5): s('363181', 151.3 + k * .55, -21, .7, .35, onset=True, hi=230, rate=.8)
click(154.17, -9, 1.2, -.2); click(154.57, -20, 1.8, -.2); click(154.78, -8, 1.15, -.2)
# six rounds
[s('164219', 158.5 + i * .07, -25, onset=True, rate=1.9 + .1 * (i % 3), w=.2) for i in range(6)]; tick(159, 163.2, -40)
whoosh(163.2, -26, .8); click(163.6, -22, 1.2, -.3); s('171233', 163.7, -28, 1, .6, rate=1.4)
for i in range(6): a = 164.15 + i * .55; s('431156', a, -34, 0, .2, onset=True, rate=1.5); s('164219', a + .42, -23, onset=True, rate=1.7 + .06 * i, p=.3, w=.2)
# paid, and returned
coin(170.62, -16, 1.1); s('235481', 170.7, -23, 0, 1.6, onset=True); [s('164219', 173.5 + i * .3, -21, onset=True, rate=1.6 + .05 * i, p=.1 + .08 * i, w=.2) for i in range(6)]; whoosh(176.4, -26, 1, .6); s('273466', 177.2, -35, .6, 1.0, w=.4, hi=2000, p=.7)
# morning: the lid
s('263483', 178.6, -42, 1, 2.6, p=.6, w=.4); tick(178.4, 189.7, -35); click(180.45, -21, 1.6); s('336606', 180.9, -31, w=.2, rate=.9)
# the scales
[(s('164219', a + .2, -20, onset=True, rate=1.1 + .1 * i, p=-.4, w=.3)) for i, a in enumerate((192.6, 193.45, 194.95))]; [(s('363181', a + .2, -18, .7, .5, onset=True, rate=.9 - .08 * i, p=.4, w=.3)) for i, a in enumerate((197.5, 199.2, 201.6))]; s('273466', 205.3, -32, .6, 1.2, hi=2000, rate=1.3); s('219047', 206.9, -25, w=.6); s('363181', 206.9, -19, .7, .5, onset=True, p=-.4)
# tags turn over
[s('332112', a, -26, .5, .5, p=p_, rate=1.2) for a, p_ in ((214.3, 0), (214.6, -.3), (214.8, .3), (215.1, .5), (215.3, -.5))]
# the pouch
night(217.8, 228.7, -36); s('407143', 218.2, -27, 0, 1.9, w=.1); ding(221.0, -23, 1.3); ding(222.4, -29, 1.2)
for k in range(5): s('363181', 222.6 + k * .8, -23 + k, .7, .35, onset=True, hi=220, rate=.72)
for c, a, p_ in [('143902', 1.6, -.8), ('193808', 3, .8)]: s(c, 224.6, -32, a, 3.6, fi=1.6, fo=.5, p=p_, w=.5)
s('341178', 225.2, -31, 5.6, 2.1, fi=.6, hi=900, w=.5, rate=.6); s('366086', 225.55, -21, 0, 2, fo=1.6, hi=600, w=.5)
# next bottle, card, end
s('423488', 229.0, -29, 8, 2.6, fi=.3, fo=.6); loop('395280', 229, 236.2, -34, a=1.4, seg=3, w=.1); s('367328', 233.9, -24, .5, 1.4, w=.3); whoosh(236.4, -24); s('209941', 235.9, -28, 0, 4, fi=.3, fo=1, w=.5); s('375533', 236.35, -25, 0, 4, fo=2.2, w=.4)
[s(('193812', '143902')[i % 2], 237.3 + i * .5, -37, 1 + i, .9, fi=.2, fo=.3, p=.7 * (-1) ** i, rate=1.3) for i in range(5)]
s('219047', 240.8, -26, w=.7, hi=3000); tick(241.2, 247, -36)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(163.5 * SR):int(169.5 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (245.2, 0), (247.5, -60), (247.75, -60)])
if len(sys.argv) > 5:
    for a in range(0, 245, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
