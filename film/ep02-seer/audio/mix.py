"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 227.0; NN = int(DUR * SR); rs = np.random.default_rng(29)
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
music *= env([(0, 1), (11.5, 1), (14, 1), (14.4, -2), (33.6, -2), (34, 0), (51.4, 0), (51.6, -1), (57.2, -1), (57.33, -30), (57.36, 1), (60.3, 0), (78, 0), (100.55, 0), (100.6, -30), (100.65, 2), (102, 0), (123, 0), (123.3, 2), (133, 0), (136.45, 1), (136.55, -2), (144.2, 0), (151.2, -3), (151.34, -30), (151.36, 4), (154, 1), (162, 2), (165, 0), (190, 0), (201.4, 0), (201.5, 3), (205.6, 0), (217.9, 0), (218, 2), (227, 2)])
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
# search in the rain, a penny in the air
loop('54964', 0, 14, -31, seg=9, a=1); s('243757', .1, -29, 3.5, 7, fo=2, hi=700, w=.3); loop('327771', 0, 12, -38, seg=9, hi=900)
for i in range(9): s('106135', .5 + i * .72, -31, [.15, 3.45, 4.55, 5.7, 7.0][i % 5], .32, p=-.5 + .12 * i, onset=True, hi=2600, w=.3)
s('402382', 3.0, -34, 4, 6, w=.8, hi=2200, p=.4, fo=2); s('349275', 8.1, -27, p=.25, w=.3, onset=True, rate=1.15); s('63523', 9.45, -30, p=.25, w=.2, onset=True)
s('392404', 11.3, -26, 7.4, 1.1, w=.3); s('209941', 11.7, -29, 0, 3, fi=.3, fo=1, w=.4)
# potion
loop('395280', 23, 33.8, -36, a=1.4, seg=3.4, hi=3500, w=.1); loop('378402', 14.4, 33.8, -41, seg=9, a=1, hi=5000); s('377987', 18.6, -34, .4, .6, onset=True, p=.2); s('94987', 20.4, -35, 0, 2, p=.4)
s('120528', 22.9, -29, 1.5, 1.8, p=.1); s('203374', 25.35, -35, 0, .3, rate=1.5); s('189504', 25.75, -28, 0, .5, onset=True); s('423488', 27.4, -29, 8, 1.4, fi=.1, fo=.3)
for a in np.arange(28.6, 29.6, .15): s('189504', a, -36, 0, .16, rate=1.7 + .3 * rs.random(), onset=True)
s('392404', 30.0, -37, 7.4, .8); [s('189504', a, -32, 0, .22, rate=1.25, onset=True) for a in (31.4, 31.65, 31.9)]; s('378299', 32.4, -37, 1.5, 1.0, lo=2500); s('234782', 32.9, -31, w=.3)
# taste
s('418853', 34.7, -25, .3, 1.3, w=.05); s('336606', 36.2, -28, w=.2); s('395280', 37.0, -36, 1.4, 2, rate=.7); s('392404', 38.6, -31, 7.6, .8)
# spirit vision
s('209941', 41.4, -27, 0, 5, fi=.4, fo=2, w=.6); s('193810', 42.2, -39, 3, 8, fi=2, fo=2, p=-.6, w=.8); s('193808', 43, -39, 1, 7.4, fi=2, fo=2, p=.7, w=.8); s('392404', 49.0, -32, 7.4, 1.3, w=.6)
# the theatre and the fish
s('367328', 51.4, -26, .5, 1.6, w=.2); s('431156', 52.0, -33, 0, .9, p=-.3); s('378287', 52.8, -33, 1.0, .3, onset=True); s('184833', 51.6, -40, 0, 1) if os.path.exists(f'{FX}/184833.wav') else None
s('392404', 57.13, -21, 7.4, .5, w=.1); s('383201', 57.34, -9, w=.25, onset=True); s('326954', 57.36, -17, 0, .4, onset=True, p=-.2); s('189504', 57.4, -21, rate=.8, onset=True); s('392404', 57.5, -25, 7.6, 1, p=-.7, rate=1.3); s('418897', 58.0, -33, .5, 2.4, fi=.3, fo=.6, hi=4500, w=.3); s('336606', 58.75, -24, p=-.8)
# glove, pendulum
loop('54964', 60.25, 89.2, -40, seg=9, hi=1800); loop('429112', 60.4, 89, -36, seg=5.6, p=.4, lo=500); s('265754', 60.3, -36, 9.6, 1.4, p=-.5, hi=3000, w=.3); s('367328', 61.3, -30, .5, 1.2); s('367328', 63.6, -35, 3.5, 1.6)
s('431156', 70.7, -31, 0, 2, p=.1); s('332112', 72.2, -30, .5, 1.1, p=-.3); s('332112', 74.8, -30, .5, 1.1, p=.3); s('389798', 75.95, -32, 0, .25, onset=True, rate=1.3); s('378299', 78.0, -29, 1.5, .7, p=.3); s('431156', 80.4, -32, 2, 2.4)
for a in np.arange(85.5, 88.8, .62): s('392404', a, -37, 7.5, .5, rate=1.3, p=.2 if int(a * 2) % 2 else -.2)
# the cane, and a wall
loop('54964', 89.2, 106, -33, seg=9, a=1); s('413270', 89.5, -33, .5, .3, onset=True); s('265754', 92.9, -36, 9.6, 1.6, hi=2600); s('389798', 94.72, -23, 0, .3, onset=True, w=.3)
for i in range(6): s('106135', 95.3 + i * .42, -28, [.15, 3.45, 4.55, 5.7][i % 4], .3, p=-.1 + .05 * i, onset=True, hi=3000)
for i in range(7): s('106135', 97.8 + i * .40, -27, [.15, 3.45, 4.55, 5.7][i % 4], .3, onset=True, hi=3000); s('389798', 97.98 + i * .8, -34, 0, .2, onset=True, rate=1.5) if i < 3 else None
s('363181', 100.63, -11, .7, 1.2, onset=True, hi=2600, w=.25, rate=.9); s('389798', 100.65, -13, 0, .3, onset=True, rate=.8, w=.25); s('386224', 101.05, -26, 0, .5, onset=True); [s('204466', 101.2 + i * .33, -37, p=.3 - .3 * (i % 3), rate=1.5) for i in range(4)]
for i in range(8): s('106135', 102.7 + i * .36, -32, [.15, 3.45, 4.55, 5.7][i % 4], .3, onset=True, hi=2500, p=.1 * i - .3)
# the dream
s('209941', 105.8, -26, 0, 6, fi=1, fo=2, w=.7); loop('193812', 107, 122.6, -41, seg=9, w=.9, hi=3000); loop('327771', 106, 123, -37, seg=12, hi=700, w=.5); s('402382', 111.9, -33, 0, 4, fi=.6, fo=2, hi=700, w=1)
s('418153', 114.35, -27, 2.0, 1.6, w=.6, onset=True); [s('386224', 116.2 + i * .28, -29, 0, .5, onset=True, w=.6, rate=.8 + .08 * i) for i in range(5)]; s('392404', 117.8, -33, 7.4, 1.3, w=.6)
# the tower
loop('54964', 123.1, 129.5, -29, seg=8, a=1); loop('327771', 123.2, 136.6, -33, seg=12, a=5, hi=1300); s('74892', 129.42, -12, .8, 3.4, fo=2.8, w=.25); loop('54964', 129.5, 133.7, -38, seg=6, hi=1200); s('418153', 132.6, -31, 2.0, 1.4, onset=True, w=.6, rate=1.05)
# running; the cold
loop('54964', 133.6, 146.9, -30, seg=9, a=2); [s('106135', 133.8 + i * .285, -23, [.15, 3.45, 4.55, 5.7][i % 4], .28, onset=True, rate=1.12) for i in range(10)]; s('333397', 136.5, -24, 0, 1.1, w=.4); s('209941', 136.4, -27, 0, 5, w=.5); s('193810', 137.6, -36, 5, 3.5, fi=1, fo=.4, w=.7, p=.7); s('402382', 138.9, -29, 0, 3.6, fi=.8, fo=1, rate=.5, hi=600, w=1)
s('349275', 141.4, -20, w=.4, onset=True, rate=1.1); [s('392404', 141.7 + i * .38, -34, 7.6, .3, rate=1.6, p=.3 * (-1) ** i) for i in range(6)]; s('63523', 144.24, -20, onset=True, w=.3); s('363181', 144.26, -27, .7, .6, onset=True, hi=1500)
# one, two, three, bell
loop('54964', 146.7, 164.6, -38, seg=9, hi=1500); s('273466', 147.4, -30, .6, 3.6, w=.5, hi=3000); s('378287', 149.6, -25, 1.0, .6, onset=True, w=.5); s('378287', 150.55, -21, 2.6, .5, onset=True, w=.5); s('392404', 150.8, -20, 7.4, .6, rate=.7, w=.4)
s('366086', 151.33, -8, 0, 2.6, fo=2.1, hi=5000, w=.3); s('132929', 151.35, -11, 0, 2.2, fo=1.6, w=.3); s('402382', 151.34, -10, 4, 2.6, fo=2.4, onset=True, rate=.62, w=.6); s('164219', 151.34, -10, onset=True, rate=.6); s('219047', 151.36, -13, rate=.7, w=.6)
for i in range(9): s('386224', 152.2 + i * .33 + .1 * rs.random(), -27 - i * 1.2, 0, .45, onset=True, p=rs.random() - .5, rate=.8 + .5 * rs.random(), w=.5)
# the climb
[s('106135', 156.7 + i * .47, -23, [.15, 3.45, 4.55, 5.7, 7.0][i % 5], .32, onset=True, w=.4, p=-.3 + .06 * i) for i in range(8)]; s('392404', 160.95, -22, 7.4, .9, w=.4); s('106135', 162.02, -17, 7.0, .45, onset=True, w=.4); s('386224', 162.05, -22, 0, .6, onset=True, w=.5); s('367328', 162.4, -30, .5, 1.4); s('200336', 163.0, -30, 2.4, 1.6, onset=True, w=.4)
# home
loop('378402', 164.7, 173.2, -37, seg=7, a=1, hi=4000, p=-.4); loop('395918', 165.4, 173.2, -36, seg=7, p=.5, hi=2500); s('125956', 164.7, -33, 2, 1.6, hi=3000, p=-.5); s('367328', 166.3, -31, .5, 1.4)
loop('54964', 173.2, 178.7, -36, seg=8, a=1); s('63523', 175.75, -23, onset=True); s('378917', 175.95, -27, .3, 1.1, rate=1.1, p=-.2); s('63523', 176.95, -25, onset=True, rate=1.2); s('189504', 177.75, -20, 0, .7, onset=True, w=.6, rate=.9)
# the light
s('209941', 178.6, -29, 0, 6, fi=.8, fo=2, w=.6); s('392404', 184.6, -33, 7.4, 1.3, w=.6)
# gold
s('389798', 190.25, -19, 0, .4, onset=True, w=.4); s('389798', 190.62, -19, 0, .4, onset=True, w=.4); s('389798', 190.99, -17, 0, .4, onset=True, w=.4); s('125956', 191.3, -27, .1, 2, w=.4, hi=3500, p=-.4); loop('54964', 191.4, 205.6, -39, seg=9, hi=1500)
for i in range(6): s('164219', 193.34 + i * .19, -20, onset=True, p=.2, rate=1.35 + .06 * i, w=.3); s('63523', 193.35 + i * .19, -25, 0, .2, onset=True, p=.2, rate=.8)
for c, a, p_ in [('143902', 1.6, -.8), ('193808', 3, .8), ('193812', 3, .3)]: s(c, 198.5, -29, a, 3.0, fi=1.8, fo=.04, p=p_, w=.5)
s('341178', 199.4, -26, 5.6, 2.1, fi=.6, hi=1500, w=.4, rate=.7); s('363181', 201.5, -17, .7, 1.5, onset=True, hi=900, w=.5, rate=.7); s('392404', 202.5, -31, 7.4, 1)
# next bottle, tightrope, card
s('423488', 205.9, -31, 8, 1.4, fi=.2, fo=.4); s('377987', 207.3, -29, .4, .6, onset=True); loop('395280', 208.3, 211.2, -33, a=1.4, seg=3, w=.1); s('171233', 209.6, -33, 1, 1.7)
s('418897', 211.2, -35, .3, 5.8, fi=.5, fo=1.5, hi=3500, w=.4); s('265754', 212.0, -34, 9.6, 2.4, hi=2600, rate=1.2); s('265754', 214.6, -33, 8.8, 2, hi=2600, rate=1.3); s('392404', 216.9, -26, 7.4, 1.2); s('332112', 217.3, -28, .5, .9)
s('209941', 217.4, -28, 0, 5, fi=.3, w=.5); s('375533', 217.95, -24, 0, 5, fo=2.5, w=.4); s('219047', 221.0, -26, w=.7, hi=3000)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(179 * SR):int(189 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (224.2, 0), (226.8, -60), (227, -60)])
if len(sys.argv) > 5:
    for a in range(0, 225, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
