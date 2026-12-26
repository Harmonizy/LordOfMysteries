"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 213.5; NN = int(DUR * SR); rs = np.random.default_rng(41)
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
music *= env([(0, 0), (9, 2), (11.8, 0), (33.4, 0), (46, 2), (48, 0), (58.5, 0), (64.5, 2), (67, 1), (77.5, 1), (78.5, 0), (89.0, 0), (89.4, -14), (91.1, -14), (91.6, 0), (97.6, 0), (105, 1), (120, 2), (122, 1), (123.1, 2), (134.5, 3), (135.4, -2), (140.6, 4), (149, 4), (149.8, 1), (153.8, 1), (162.2, 0), (169.4, 0), (178.5, 2), (179.7, 4), (186.5, 3), (187.7, -2), (188.2, -2), (194.7, 0), (197, -2), (197.4, 0), (201.8, 3), (206.4, 1), (213.5, 2)])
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
# the shadow steals; the card turns over
loop('395918', 0, 9, -44, seg=6, w=.2); [(whoosh(a - .5, -27, 1.1, .2 + .15 * i), ding(a, -31, 1.5 + .2 * i, .3 + .1 * i)) for i, a in enumerate((2.4, 3.8, 5.1, 6.4))]; s('366086', 7.25, -22, 0, 1.8, fo=1.2, hi=600, w=.5)
whoosh(9.05, -23); s('209941', 9.1, -30, 0, 3, fi=.2, fo=1, w=.5); whoosh(10.05, -21, .8); thud(10.75, -18, .7)
# the tooth on the table
night(12, 21, -42); ding(13.3, -25, 1.3); ding(17.0, -31, 1.4); s('332112', 18.3, -27, .5, .5, rate=1.2, p=.2)
# five things
s('263483', 21.4, -40, 1, 3, p=-.6, w=.4); s('164219', 25.4, -18, onset=True, rate=1.3, p=-.5, w=.2); s('431156', 26.95, -21, 0, .5, onset=True, p=-.25); ding(28.45, -21, 1.7); s('164219', 28.5, -24, onset=True, rate=1.9); s('164219', 29.75, -19, onset=True, rate=1.6, p=.25, w=.2); s('363181', 31.05, -15, .7, .5, onset=True, rate=1.0, p=.5); s('171233', 32.3, -27, 1, .7, rate=1.1, p=.6)
# the door
s('171233', 33.6, -24, 1, 1.0, rate=.9, w=.2); [s('336606', a, -30, w=.05, rate=1.6) for a in (35.2, 35.45)]
# paper theatre: the potion bites
s('367328', 36.0, -26, .5, 1.4, w=.2); s('431156', 36.4, -32, 0, .8); loop('395280', 37.4, 45.8, -35, a=1.4, seg=3.4, hi=3500, w=.1); whoosh(39.85, -28, 1.5); thud(41.55, -26, 1.6); s('341178', 44.2, -26, 5.6, 1.8, fi=.4, hi=1200, w=.4, rate=.6); whoosh(45.8, -21, .7); s('336606', 46.6, -21, w=.2, rate=.7); s('363181', 46.75, -14, .7, .5, onset=True, rate=.7)
# ring, two pounds, forty soli
ding(49.3, -26, 1.6); ding(51.7, -30, 1.8); whoosh(52.8, -29, 1.4); coin(53.65, -16, .95, -.2); coin(53.88, -16, 1.0, .2); [coin(54.98 + a * .16, -21, 1.25 + .06 * a, -.6 + .17 * a) for a in range(8)]
# manga
[(whoosh(a - .14, -23, 1.4, p_), thud(a, v, r, p_)) for a, v, r, p_ in ((60.3, -19, 1.2, -.5), (62.2, -16, 1.0, 0), (64.5, -12, .75, .5))]
# the street
loop('274349', 67, 84.4, -39, seg=8, hi=2600, w=.3); [step(67.3 + i * .34, -33, -.4 + .03 * i) for i in range(31)]
[(whoosh(a, -28, 1.6, -.3 + .2 * i), ding(a + .3, -28, 1.6 + .15 * i, -.3 + .2 * i)) for i, a in enumerate((68.99, 71.98, 74.97))]; [s('219047', 75.0 + i * .9, -33, rate=2.2, w=.9, lo=500, p=.4) for i in range(3)]
[step(78.2 + i * .36, -29, .7 * (-1) ** i) for i in range(17)]; [s('332112', 78.8 + i * .8, -30, .5, .5, p=.6 * (-1) ** i, rate=1.1) for i in range(7)]
# the bag; the last thing
s('431156', 84.6, -22, 0, 1.6, w=.2)
[s(('349275', '164219', '378917', '63523', '164219')[i % 5], 84.5 + .7 + i * .17 + .4, -22, onset=True, d=.5, p=.5 * (-1) ** i, rate=.9 + .13 * (i % 4)) for i in range(18)]
s('164219', 89.35, -19, onset=True, rate=.9); [s('429112', a, -16, 0, .28, onset=True, lo=400, w=.3) for a in (89.5, 90.1, 90.75)]; tick(91.2, 106.2, -33)
for k in range(5): s('363181', 101.9 + k * .8, -23, .7, .35, onset=True, hi=220, rate=.72)
# the arrest
loop('274349', 106.3, 115.4, -41, seg=8, hi=2200, w=.3); s('193058', 107.35, -18, 0, .5, onset=True, w=.2); click(107.7, -13, 1.3); s('193058', 107.95, -20, 0, .4, onset=True, w=.2, rate=1.1); s('319808', 111.4, -26, onset=True, rate=.9)
s('367328', 115.5, -26, .5, 1.2, w=.2); s('431156', 115.7, -32, 0, .8); [whoosh(116.4 + i * 1.1, -33, 1.7, .4 * (-1) ** i) for i in range(3)]; whoosh(119.9, -24, .9); s('193058', 120.8, -17, 0, .5, onset=True, w=.2); click(121.0, -12, 1.2, .3)
# twenty-three roofs
night(123, 135.2, -39)
for i in range(9): a = 123 + i / (7.4 / 12.25) - .52 / (7.4 / 12.25); [step(a + j * .24, -28) for j in range(4) if a + j * .24 > 123.1]; whoosh(a + .9, -27, 1.4) if a > 122.5 else None; ding(a + 1.05, -32, 1.6 + .12 * (i % 5), .3) if a > 122.5 else None; thud(a + 1.66, -27, 1.5) if a > 122.5 else None
s('219047', 131.0, -34, w=.9, hi=2500, p=.6)
# the cell
s('235255', 135.3, -25, 7.6, 1.4, fi=.2, fo=.2); s('203374', 136.65, -17, 0, .4, onset=True, rate=1.3); ding(136.85, -19, 1.5); s('235255', 137.6, -23, 7.6, 2.2, fi=.4, fo=.6); ding(138.85, -27, 1.8)
# two names
loop('395918', 140.5, 149.7, -42, seg=6, w=.3); ding(141.0, -28, 1.1); ding(147.2, -30, 1.3); whoosh(148.7, -29, .8)
# pillow
night(149.7, 153.7, -42); s('235255', 149.9, -31, 7.6, 2.2, fi=.4, fo=.6, p=.4, rate=1.15); tick(149.8, 151.6, -34); s('431156', 151.2, -25, 0, .9, w=.15)
# sorry
loop('274349', 153.8, 162.2, -42, seg=8, hi=2200, w=.3); tick(153.9, 158, -40, -.3); s('193058', 158.35, -21, 0, .3, onset=True, w=.2); s('164219', 158.95, -17, onset=True, rate=.8, w=.3); s('164219', 159.1, -20, onset=True, rate=.95, w=.3)
# not theft
for k in range(4): s('363181', 165.0 + k * .95, -24 + k, .7, .35, onset=True, hi=220, rate=.7)
s('341178', 166.6, -31, 5.6, 2.1, fi=.8, hi=900, w=.5, rate=.6)
# hands and the eye
tick(169.3, 173.6, -36, -.4); ding(170.9, -28, 1.2, .4); whoosh(174.25, -25, .8); s('336606', 175.9, -30, w=.1); whoosh(178.6, -27, .9); s('431156', 178.8, -26, 0, .7)
# bells
night(179.5, 187.7, -41); s('431156', 179.7, -30, 0, 1.2, w=.1); jing(182.1, -21, -.3); jing(184.7, -21, .3); s('333397', 186.4, -30, 0, .8, w=.2)
# gone
s('263483', 188.2, -44, 1, 2.6, p=-.6, w=.4); s('431156', 190.5, -33, 0, .8); jing(196.3, -23, .25)
# excuses, and the card
[s('203374', a, -25, 0, .3, onset=True, rate=1.5 + .1 * i, p=(-.4, .4, -.5, .5)[i]) for i, a in enumerate((198.1, 198.9, 199.7, 200.5))]
whoosh(201.85, -24); s('209941', 201.4, -28, 0, 4, fi=.3, fo=1, w=.5); s('375533', 201.85, -25, 0, 4, fo=2.2, w=.4); [s(('193812', '143902')[i % 2], 202.8 + i * .5, -37, 1 + i, .9, fi=.2, fo=.3, p=.7 * (-1) ** i, rate=1.3) for i in range(5)]
s('219047', 206.6, -26, w=.7, hi=3000); tick(207, 212.6, -36); jing(210.6, -29, .3)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(123.5 * SR):int(134 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (211, 0), (213.3, -60), (213.5, -60)])
if len(sys.argv) > 5:
    for a in range(0, 211, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
