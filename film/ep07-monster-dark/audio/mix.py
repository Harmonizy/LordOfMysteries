"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 249.0; NN = int(DUR * SR); rs = np.random.default_rng(61)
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
music *= env([(0, 2), (4.4, 0), (15, 1), (30, 0), (54, 0), (66, 1), (76, -1), (98, 1), (115, 2), (125, 0), (138.9, 0), (149.5, 2), (159, 1), (165.2, 3), (166.8, 0), (173.1, 3), (176, 0), (186, -3), (193, -1), (197.6, 3), (202, 1), (216, 0), (233, 0), (246, 2), (249, 2)])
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
# the street runs
run(.1, 4.4, -19, .11, -.4); run(.15, 4.4, -20, .13, .4); run(.2, 4.3, -24, .09); s('171233', .5, -24, 1, .8, p=-.5, w=.4); s('171233', 2.3, -26, 1, .8, p=.5, w=.4, rate=1.2); fire(0, 9.1, -25)
s('431156', 9.2, -25, 0, .5); [thud(9.5, -26, 1.8)]; s('332112', 11.25, -24, .5, .7, rate=1.0)
whoosh(13.1, -24); s('209941', 13.2, -30, 0, 2, fi=.2, fo=1, w=.5); whoosh(14.6, -20, .7); thud(15.4, -15, .7)
# the office
tick(18.7, 25.2, -37, .2); [(s('431156', 19.7 + i * .22, -26, 0, .4, onset=True, rate=1.4, p=-.3 + .2 * i), thud(20.05 + i * .22, -26, 1.7, -.3 + .2 * i)) for i in range(4)]; thud(22.7, -13, .8, .3)
s('367328', 25.1, -27, .5, 1.3, w=.2); coin(25.3, -15, .95); [coin(26.3 + i * .04, -24, 1.25 + .02 * i, -.5 + .05 * i) for i in range(18)]; whoosh(27.6, -24, 1.0); [coin(27.7 + i * .04, -25, 1.4, .5) for i in range(14)]
# the bar
street(29.1, 34.6, -36); [s('203374', 29.6 + i * 1.1, -32, 0, .25, onset=True, rate=1.6 + .1 * i, p=.5 * (-1) ** i, w=.3) for i in range(5)]; [coin(31.3 + i * .07, -20, 1.2, 0) for i in range(6)]; [thud(33.3 + i * .09, -25, 2.0, .3) for i in range(4)]
s('366086', 34.3, -26, 0, 2, fo=1.4, hi=500, w=.5); beat(37.7, 39.6, .5, -17); s('395918', 37.8, -28, 0, 1.8, fi=.3, fo=.4, p=.5, w=.5)
thud(39.85, -15, .9); [coin(41.9 + i * .05, -20, 1.2, .3) for i in range(6)]; [coin(43.1 + i * .06, -18, 1.4, .3) for i in range(3)]; coin(44.25, -12, .95, .3); jing(44.3, -24)
# her own mouth
night(46.3, 54.8, -40); [step(46.5 + i * .55, -28) for i in range(9)]; mutter(47.6, 53.0, -30); s('219047', 49.0, -37, w=.9, p=-.6); s('333397', 53.0, -20, 0, .7, w=.2); beat(53.2, 54.7, .5, -19)
# the rule; the eye
ding(56.8, -28, 1.6, -.3); jing(57.0, -30, -.3); s('395918', 58.8, -28, 0, 2.4, fi=.6, fo=.4, w=.5, p=.4); s('366086', 59.8, -15, 0, 1.8, fo=1, hi=500, w=.6, p=.3)
s('431156', 61.5, -26, 0, .5); beat(63.5, 66.1, .6, -20); s('193058', 66.25, -13, 0, .4, onset=True, rate=.7, w=.4); thud(66.27, -13, .6); [s('341178', 66.6, -26, 5.6, 1.2, fi=.2, hi=900, w=.4, rate=.6)]
# the stall
coin(68.3, -18, .95); ding(69.2, -31, 1.8); street(71.5, 76.4, -37); jing(71.7, -27); [coin(74.9 + i * .08, -23, 1.4, .3) for i in range(5)]
[coin(76.5 + i * .09, -20, 1.4, .3) for i in range(5)]; whoosh(78.0, -25, 1.5); thud(78.3, -18, 1.3, -.2); thud(79.7, -16, .8, .3)
thud(81.45, -17, 1.0, -.2); [step(81.2 + i * .25, -25, .3) for i in range(8)]; [thud(83.3 + i * .34, -26, 2.0, -.3) for i in range(6)]; s('193058', 85.4, -10, 0, .3, onset=True, rate=1.1, w=.3); whoosh(85.5, -20, 1.4); s('171233', 85.5, -22, 1, .5, rate=.9); crash(85.98, -11, -.1, .7); thud(85.98, -9, .6); [thud(86.2 + i * .13, -21 - i, 1.4, .3 * (-1) ** i) for i in range(7)]
ding(87.8, -30, 2.2); [thud(90.15 + i * .3, -19, 1.2, .5 * (-1) ** (i + 1)) for i in range(2)]
# the queue
street(92.1, 98, -36); [step(92.5 + i * .31, -30, .5 * (-1) ** i) for i in range(17)]; [coin(92.6 + (i / 22) ** .7 * 5, -25, 1.35 + .02 * i, -.4) for i in range(22)]
[thud(98.1 + i * .1, -25, 1.8, .2 * (i - 2)) for i in range(5)]; tick(98.4, 102.4, -30); tick(99.6, 102.4, -30, -.4); whoosh(100.0, -26, .9); whoosh(101.2, -24, 1.2)
# trance
night(102.5, 115.2, -39); mutter(102.8, 113.4, -28); [step(102.8 + i * .4, -31, .7 * (-1) ** i) for i in range(16)]; run(110.7, 111.6, -26, .2, .5); [step(111.4 + i * .42, -30, .6) for i in range(3)]
# the vision
s('366086', 115.15, -14, 0, 2, fo=1.2, hi=600, w=.5); ding(117.2, -27, 1.4); s('171233', 118.0, -60, 1, .3); tick(120.2, 121.2, -20); s('429112', 121.2, -12, 0, .3, onset=True, lo=300, w=.5); crash(121.22, -16, 0, 1.4); fire(121.8, 126.2, -20); beat(122.2, 126, .8, -20)
# three days
tick(126.2, 128.4, -30); street(128.4, 135, -39); step(129.2, -30, -.3); step(129.8, -30, -.4); s('431156', 131.7, -27, 0, .5); [coin(132.8 + i * .1, -27, 1.3, -.3) for i in range(4)]; whoosh(136.6, -25, .8, .4); s('193058', 137.3, -29, 0, .4, onset=True, rate=.8)
# goodnight
tick(138.9, 147.4, -39, .4); loop('369410', 138.9, 147.4, -38, a=1, seg=3.4, p=-.5); s('333397', 145.5, -21, 0, .7, w=.3); s('193058', 147.6, -26, 0, .4, onset=True, p=-.3); thud(148.3, -30, 1.8); loop('369410', 148.3, 149.5, -28, a=1, seg=3.4)
# 2.10
s('429112', 149.5, -12, 0, .28, onset=True, lo=300, w=.6); s('429112', 150.4, -11, 0, .28, onset=True, lo=300, w=.6); s('366086', 151.3, -10, 0, 3, fo=2, hi=700, w=.5); crash(151.35, -13, .2, .9); crash(151.7, -17, -.3, 1.1); fire(151.3, 157, -17); whoosh(154.7, -22, .8); whoosh(156.2, -22, 1.1); fire(156.8, 159.4, -27); beat(157, 159.4, .5, -18)
whoosh(159.9, -23, .6); fire(159.4, 162.2, -31); [thud(162.35 + i * .32, -23, 1.5, .5 * (-1) ** i) for i in range(4)]; ding(162.4, -22, 1.2, -.4)
# too late
run(165.2, 166.7, -16, .2); fire(165.2, 166.7, -17); s('395918', 168.0, -30, 0, 1.6, fi=.3, fo=.4, p=-.7, w=.5); beat(166.8, 170.2, .8, -24); beat(170.3, 172.4, .3, -14); s('395918', 170.4, -25, 0, 2, fi=.2, fo=.2, w=.5)
fire(172.4, 178, -17); run(172.4, 173.1, -17, .18); s('391328', 173.1, -12, onset=True, w=.4, fo=1); crash(173.15, -10, -.2, .7); crash(173.4, -14, .3, .9); [thud(173.6 + i * .15, -18 - i * .6, .7 + .1 * (i % 4), .6 * (-1) ** i) for i in range(10)]; thud(174.2, -15, .8, .1)
fire(178, 182.2, -20); [step(178.3 + i * .49, -23, -.2) for i in range(8)]; [thud(182.4 + i * .5, -32, 1.4, .5 * (-1) ** i) for i in range(5)]; street(182.2, 202.4, -43)
[step(186.5 + i * .24, -29, .3) for i in range(5)]; s('219047', 188.5, -40, w=.9, p=.6); [coin(194.62 + i * .52, -21, 1.25) for i in range(5)]; [step(201.0 + i * .3, -31, .3) for i in range(5)]
# the sum
s('367328', 202.3, -26, .5, 1.4, w=.2); [thud(a, -22, 1.5, .3) for a in (206.05, 206.85, 207.85)]; [thud(a, -18, .9, p_) for a, p_ in ((211.7, -.4), (213.2, .4), (214.4, -.4))]; s('193058', 216.8, -30, 0, .4, onset=True, rate=.7); whoosh(219.8, -24, .7); thud(220.35, -12, .7)
# grey
s('341178', 223.7, -27, 5.6, 1.8, fi=.2, hi=1200, w=.4, rate=.8); whoosh(226.0, -22, .9); loop('375533', 226.4, 239.6, -31, seg=5, w=.3); ding(226.8, -27, 2.4); whoosh(229.0, -24); click(229.6, -16, 1.0); click(231.4, -20, 1.3); click(232.4, -20, 1.4)
ding(236.1, -30, 2.2); s('341178', 236.7, -28, 5.6, .8, fi=.1, hi=900, w=.3, rate=.9); beat(233.6, 238.2, .9, -22); night(239.8, 249, -40); s('366086', 246.0, -20, 0, 2.4, fo=1.6, hi=600, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(162 * SR):int(176 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (247.4, 0), (248.8, -60), (249, -60)])
if len(sys.argv) > 5:
    for a in range(0, 250, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
