"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 179.0; NN = int(DUR * SR); rs = np.random.default_rng(29)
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
music *= env([(0, 1), (12.2, 0), (12.4, 2), (15.5, 0), (62.3, 0), (63.2, 3), (64.6, 0), (84.7, 0), (84.8, 2), (89.6, -2), (102, 0), (108.6, 3), (113.6, 2), (115.3, -1), (121, 3), (124.4, 4), (124.55, -40), (125.2, -40), (125.6, -3), (131.5, 0), (133, 3), (134.75, 3), (134.95, -50), (137.5, -50), (137.9, -1), (146, 0), (153.6, 2), (156, -2), (158.6, -8), (159.5, 0), (167.1, 0), (167.3, 2), (179, 2)])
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
# six bars on a table; the lamp-black room
def rain(a, b, v=-38, hi=1500): loop('54964', a, b, v, seg=9, a=1, hi=hi)
rain(0, 12.2, -34); s('243757', .2, -30, 3.5, 7, fo=2, hi=600, w=.3)
for i in range(6): s('164219', .5 + i * .38, -17 - (i % 2), onset=True, p=-.2 + .08 * i, rate=.82 + .03 * i, w=.3); s('389798', .5 + i * .38, -23, 0, .25, onset=True, rate=.8, p=-.2 + .08 * i); s('63523', .52 + i * .38, -28, 0, .25, onset=True, rate=.75)
s('265754', 3.2, -35, 9.6, 1.6, hi=2600, p=.4); s('193810', 4.0, -40, 3, 3, fi=1.2, fo=1, w=.8, p=.5); s('431156', 6.7, -33, 0, 2, w=.2); s('431156', 9.4, -35, 2, 2, w=.2)
s('392404', 12.3, -25, 7.4, 1.1, w=.4); s('209941', 12.2, -29, 0, 3, fi=.2, fo=1, w=.5); s('392404', 13.45, -23, 7.4, 1.0, rate=.75, w=.5); s('363181', 14.4, -26, .7, 1, onset=True, hi=900, rate=.8, w=.5)
# scales
loop('429112', 16, 27.4, -37, seg=5.6, p=.4, lo=500); s('125956', 16.2, -37, 2, 1, hi=3000, rate=1.4); s('349275', 19.2, -24, w=.2, onset=True, p=-.4, rate=1.2)
for i in range(5): s('63523', 20.8 + i * .33, -24 + i * .6, 0, .3, onset=True, p=.5, rate=.95 + .04 * i); s('378917', 20.82 + i * .33, -31, 0, .25, onset=True, p=.5)
s('125956', 21.2, -31, .1, 1.7, hi=2500, w=.3, rate=.9); s('392404', 23.5, -34, 7.6, .5, rate=1.5); s('383201', 25.7, -25, onset=True, w=.2); s('332112', 25.8, -31, .5, .6); s('389798', 26.2, -17, 0, .3, onset=True, rate=.9, w=.2)
# the mirror
rain(27.5, 46, -41, 1200)
for i in range(3): s('164219', 29.5 + .55 * i, -20, onset=True, rate=.8 + .03 * i, w=.35); s('389798', 29.5 + .55 * i, -25, 0, .25, onset=True, rate=.75)
# no name; struck out
s('332112', 32.6, -26, .5, 1.1, p=.2); s('429508', 34.2, -34, .3, .8, p=.2); [s('378402', a, -31, 1 + i, .7, onset=True, p=-.4) for i, a in enumerate((33.6, 35.6, 37.4))]
s('209941', 39.0, -32, 0, 5, fi=.5, fo=2, w=.6)
for a in (40.6, 41.35, 42.1): s('378299', a, -27, 1.5, .35, lo=1200, p=-.3); s('389798', a + .05, -21, 0, .25, onset=True, rate=.9)
s('193808', 42.6, -37, 2, 3.4, fi=1.4, fo=.4, p=.4, w=.7)
# pendulum
loop('429112', 46.2, 56.2, -39, seg=5.6, p=.5, lo=500); s('431156', 46.6, -31, 0, 2, p=.1)
for a in np.arange(49.7, 52.0, .62): s('392404', a, -37, 7.5, .5, rate=1.3, p=.2 if int(a * 2) % 2 else -.2)
for a in np.arange(52.8, 56, .55): s('392404', a, -36, 7.5, .5, rate=1.05, p=-.2 if int(a * 2) % 2 else .2)
# the cane
rain(56.2, 67.7, -39); s('413270', 57.0, -34, .5, .3, onset=True); s('392404', 62.4, -29, 7.4, .8, w=.2, p=-.2); s('389798', 63.25, -13, 0, .35, onset=True, w=.35, rate=1.1, p=-.3); s('386224', 63.27, -17, 0, .5, onset=True, p=-.3, w=.3); s('389798', 63.52, -25, 0, .2, onset=True, rate=1.4, p=-.25); s('389798', 63.66, -31, 0, .2, onset=True, rate=1.5, p=-.25)
s('392404', 63.5, -35, 7.4, 1.1, rate=.8); s('265754', 66.0, -31, 9.6, 1.7, hi=2200, rate=.8, w=.5)
# the dream
s('209941', 68.4, -27, 0, 6, fi=1, fo=2, w=.7); loop('193812', 69.6, 76.8, -39, seg=7, w=.9, hi=3000); loop('327771', 69, 77, -36, seg=8, hi=700, w=.5); s('392404', 69.6, -24, 7.4, 1.4, rate=.7, w=.6); s('203374', 73.5, -25, 0, .35, w=.6); s('378287', 73.5, -29, 1.0, .3, onset=True, w=.5); s('367328', 74.6, -29, .5, 2, w=.5)
# talking; the mirror behind the gold
loop('429112', 77, 83.5, -39, seg=5.6, p=.5, lo=500); [s('164219', a, -29, onset=True, rate=.9, w=.3) for a in (77.6, 78.3)]; s('209941', 80.8, -28, 0, 3.4, fi=.8, fo=1, w=.6, rate=.8)
# the cold
s('209941', 84.7, -26, 0, 5, w=.5); s('402382', 85.4, -29, 0, 4, fi=.8, fo=1.5, rate=.5, hi=600, w=1); loop('327771', 84.7, 90.5, -34, seg=6, a=3, hi=1500, w=.4); s('193810', 86.2, -36, 5, 3.4, fi=1, fo=.4, w=.7, p=.7); s('341178', 87.4, -33, 5.6, 2.1, fi=.6, hi=900, w=.5, rate=.6); s('392404', 89.75, -30, 7.6, .8, rate=1.2)
for k in range(5): s('363181', 85.75 + k, -24, .7, .4, onset=True, hi=220, rate=.7); s('363181', 86.03 + k, -28, .7, .4, onset=True, hi=220, rate=.75)
# three tosses
rain(92, 102.5, -41, 1200)
for a, b in ((92.75, 95.0), (96.2, 97.0), (98.05, 98.9)): s('349275', a, -23, w=.3, onset=True, rate=1.2); [s('392404', a + .15 + i * .3, -35, 7.6, .28, rate=1.6, p=.2 * (-1) ** i) for i in range(int((b - a) / .3))]; s('383201', b, -25, onset=True, w=.2, rate=.9); s('63523', b + .01, -23, onset=True, w=.3)
s('367328', 100.5, -28, .5, .9, rate=1.2)
# he rises; no colour
s('265754', 102.9, -28, 9.6, 1.8, hi=2200, rate=.8, w=.4, p=.3); s('125956', 103.0, -30, .1, 1.6, w=.4, hi=2500, rate=.8, p=.3); loop('327771', 103, 109, -33, seg=7, a=5, hi=700, w=.5); s('341178', 106.3, -28, 5.6, 2.1, fi=.5, hi=1000, w=.5, rate=.6)
s('209941', 108.8, -25, 0, 6, fi=.3, fo=2, w=.6); loop('193812', 109.2, 115.2, -38, seg=6, w=.9, hi=3500); s('392404', 111.5, -26, 7.4, 1.4, rate=.55, w=.7); loop('327771', 111.4, 115.3, -30, seg=5, a=8, hi=1100, w=.6); s('366086', 113.7, -18, 0, 2, fo=1.6, hi=700, w=.5)
# whispers close in
for c, a, t0, p_, v in [('143902', .5, 115.3, -.8, -33), ('193808', 1, 115.8, .8, -33), ('193812', 1, 117.2, -.4, -31), ('193810', 1, 118.4, .5, -29), ('143902', 1.6, 120.6, -.7, -26), ('193808', 3, 120.8, .7, -26)]: d = 124.52 - t0; s(c, t0, v, a, d, fi=1.2, fo=.03, p=p_, w=.4)
s('273466', 117.2, -25, .6, 1.4, w=.4, hi=1800, rate=.7); s('132929', 117.4, -29, 0, 1.4, fi=.2, fo=.8, hi=500); s('203374', 119.75, -17, 0, .5, w=.4, p=.2); s('378287', 119.77, -23, 1.0, .3, onset=True, p=.2); s('333397', 120.0, -26, 0, 1.0, w=.3)
for k in range(9): a = 119.9 + k * .52; s('363181', a, -19 - .2 * k, .7, .35, onset=True, hi=240, rate=.75); s('363181', a + .2, -23, .7, .35, onset=True, hi=240, rate=.8)
# candle out: nothing but one breath of smoke, then eyes
s('234782', 124.55, -26, 0, .5, fo=.35, hi=6000, w=.4)
for i in range(7): s('189504', 125.05 + i * .32, -36, 0, .16, rate=.6 + .1 * (i % 3), onset=True, p=.7 * (-1) ** i, w=.6)
s('341178', 126.0, -31, 5.6, 1.8, fi=.7, hi=700, w=.6, rate=.55); s('431156', 127.9, -28, 0, 2.4, p=.1, w=.4)
for a in np.arange(130.6, 132.4, .6): s('392404', a, -34, 7.5, .5, rate=1.1, p=.2 if int(a * 2) % 2 else -.2, w=.5)
for i, a in enumerate(np.arange(132.4, 134.6, .30)): s('392404', a, -30 + .7 * i, 7.5, .35, rate=1.5 + .05 * i, p=.3 * (-1) ** i, w=.5)
s('209941', 133.3, -22, 0, 1.6, fi=.3, fo=.15, w=.3)
# morning
loop('263483', 138.0, 141, -44, seg=3, p=.6, w=.4); rain(137.7, 146.2, -46, 900); s('265754', 139.2, -37, 9.6, 1.4, hi=2000); s('392404', 140.2, -37, 7.4, .8); s('193810', 144.4, -37, 3, 2, fi=.4, fo=.5, w=.7, p=-.6)
# the question; the knock
s('431156', 146.6, -34, 0, 2, w=.3); s('209941', 153.4, -31, 0, 3, fi=.4, fo=1, w=.6)
loop('429112', 156.3, 162.8, -37, seg=5.6, p=-.4, lo=500)
for a, v in ((158.7, -17), (158.98, -17), (159.26, -14)): s('389798', a, v, 0, .4, onset=True, w=.4, p=.6)
s('333397', 158.85, -29, 0, .8, w=.2); [s('363181', 159.6 + i * .42, -24, .7, .3, onset=True, hi=240, rate=.85) for i in range(5)]; s('367328', 161.2, -32, .5, .6); s('336606', 161.75, -25, w=.2)
# next bottle, clown
s('423488', 163.2, -28, 8, 1.4, fi=.2, fo=.4); s('395280', 163.8, -34, 1.4, 1.6, w=.1); s('367328', 165.0, -25, .5, 1.4, w=.3); loop('395280', 165.4, 167.2, -32, a=1.4, seg=2, w=.1); s('171233', 165.3, -32, 1, 1.7)
s('392404', 167.5, -26, 7.4, 1.1, w=.4); s('209941', 166.8, -28, 0, 4, fi=.3, fo=1, w=.5); s('375533', 167.27, -24, 0, 4, fo=2.2, w=.4); s('418897', 168.4, -36, .3, 3.6, fi=.5, fo=1, hi=3000, w=.6)
s('219047', 172.27, -26, w=.7, hi=3000); s('431156', 172.6, -36, 0, 2, w=.4)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(146.5 * SR):int(156 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (176.4, 0), (178.8, -60), (179, -60)])
if len(sys.argv) > 5:
    for a in range(0, 175, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
