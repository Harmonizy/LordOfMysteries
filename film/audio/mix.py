"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 151.5; NN = int(DUR * SR); rs = np.random.default_rng(18)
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
music *= env([(0, 2), (14.8, 1), (15, 0), (45, 0), (60, 1), (66, 1), (69.6, 2), (69.78, 2), (69.95, -60), (70.2, -60), (70.5, 0), (74.4, 0), (75.2, -40), (75.45, -40), (75.5, 1), (79.8, 0), (96.4, 0), (96.66, -14), (96.9, 3), (103, 2), (110, 0), (143, 0), (151.5, 0)])
# ---- narration, cut to the picture
v = load(VOICE).mean(1); v = filt(v, 75); CUT = [(0, 11.3, 2.2), (12.0, 25.4, 15.5), (25.9, 39.9, 30.5), (40.6, 54.0, 45.72), (54.5, 62.95, 60.8), (63.5, 66.8, 70.93), (67.0, 69.7, 75.53), (70.2, 81.35, 80.85), (81.9, 84.3, 93.84), (84.5, 87.75, 98.14), (88.3, 93.5, 103.95), (93.75, 102.4, 110.55), (102.8, 111.65, 120.55), (112.0, 115.3, 130.8), (115.43, 119.5, 135.35)]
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
# room / mirror
loop('327771', 0, 15, -36, seg=14, hi=900); [s('429112', .4 + i, -33, .0, .9, p=.35, lo=700) for i in range(0, 14, 1)][:0]; loop('429112', .3, 14.6, -34, seg=5.6, p=.3, lo=500); s('378402', 1.2, -38, 1, 5, lo=300, p=-.2); s('265754', 6.9, -31, 8.8, 2.2, hi=3500, p=-.3, w=.3)
# coat and city
s('367328', 15.0, -30, .5, 2.5, w=.2); loop('327771', 15, 23.6, -37, seg=8, hi=1000); s('125956', 16.2, -36, 2, 2.4, hi=3000, p=-.6, w=.4)
s('71778', 23.25, -25, .3, None, p=.5, w=.5, hi=5000); loop('179349', 23.3, 30.1, -31, seg=7, hi=2600); s('345656', 25.2, -33, 6.5, 5, p=-.4, w=.25); s('219047', 26.6, -26, w=.7, hi=3200); s('234782', 27.9, -33, p=.6, w=.3); s('231452', 24.2, -33, 0, 5.8, hi=2500, p=.2)
# newspapers
s('332112', 30.0, -25, .5, 1.8, w=.1)
for at, p_ in [(32.75, -.5), (33.5, -.45), (34.4, .5)]: s('429508', at - .05, -24, 10.3, .45, p=p_, onset=True); s('106135', at + .12, -29, 7.0, .3, p=p_, hi=1500, onset=True)
for i, at in enumerate(np.arange(30.5, 36.2, .62)): s('360601', at + .1 * rs.random(), -32, p=.25)
for at in (37.25, 37.8, 38.4): s('397609' if at != 37.8 else '397610', at, -23, p=.25)
s('378299', 38.95, -25, 1.5, 1.6, p=.3); s('120528', 40.7, -29, 1.5, 3.2, p=.3); s('137229', 41.0, -35, 3, 3.9, fi=.6, fo=1, p=.2); s('377987', 41.6, -27, .4, .6, p=.35, onset=True); s('378402', 41.55, -30, 3, 1.2, lo=600, p=.3)
# stairs: every step he takes
for i in range(21):
    at = 45.3 + (i + .62) * 14.6 / 21; s('106135', at, -26 + .25 * i, [.15, 3.45, 4.55, 5.7, 7.0][i % 5], .34, p=-.12 + .24 * (i % 2), onset=True, w=.35, rate=.94 + .02 * (i % 4))
loop('327771', 45, 60, -34, a=9, seg=12, hi=1200, w=.3); s('143902', 53.4, -36, 1.4, 6.4, fi=2, fo=.4, p=-.6, w=.5); s('193810', 53.8, -37, 3, 6.2, fi=2, fo=.3, p=.6, w=.5); s('209941', 53.6, -27, 0, 6, fi=.8, w=.5)
# the monster
for i in range(8): s('106135', 60.1 + i * .385, -21, [.15, 3.45, 4.55, 5.7][i % 4], .3, onset=True, rate=1.1)
s('333397', 60.9, -25, w=.2) if os.path.exists(f'{FX}/333397.wav') else None
s('392404', 61.35, -26, 7.6, .8); s('203373', 62.17, -14, p=.3, w=.35); s('203374', 62.24, -20, p=.4, w=.3)
for k, (c, a, p_) in enumerate([('143902', 1.6, -.8), ('193808', 3, .8), ('193810', 2.6, -.3), ('193812', 3, .4), ('193810', 8, .9), ('193812', 5.2, -.9)]): s(c, 63.35 + k * .22, -24, a, 3.0 - k * .22, fi=1.2, fo=.02, p=p_, w=.4)
s('326743', 66.35, -12, 0, 3.35, fo=.1, hi=6000, w=.3, rate=.8); s('341178', 66.4, -17, 5.6, 3.2, w=.3, rate=.8); s('261149', 67.6, -20, 0, 2.1, w=.3, rate=.75); s('253763', 66.35, -15, 0, 3.4, fo=.1, hi=900); s('203373', 66.33, -19, rate=.6, w=.4)
# scales
s('431156', 70.6, -28, 0, 2.4, p=-.4, w=.3) if os.path.exists(f'{FX}/431156.wav') else None
s('265754', 71.2, -31, 9.6, 2.4, w=.35, hi=3500); s('349275', 72.0, -31, p=-.5, w=.3); s('349275', 72.7, -32, p=-.45, w=.3); s('349275', 73.3, -33, p=-.5, w=.3, rate=.9); loop('327771', 70.3, 75.3, -39, seg=6, hi=700)
# theatre
s('336606', 80.1, -29, w=.2); s('367328', 82.9, -25, .5, 3.4, p=0, w=.25); s('418897', 80.0, -36, 0, 2.6, fo=1.4, hi=2600, w=.4)
s('392404', 84.6, -31, 7.4, 1.2); [s('377987', 85.3 + i * .22, -33, .4, .3, p=-.4 + .2 * i, onset=True) for i in range(5)]; s('397609', 90.6, -27); s('392404', 92.4, -29, 7.4, 1.3); s('418897', 93.2, -31, .5, 3.45, fi=.5, fo=.03, hi=4500, w=.35)
# his face, in the rain
loop('54964', 96.67, 103.5, -30, seg=7.2, a=1); s('243757', 97.4, -31, 3.5, 6, fi=.4, fo=2, hi=700, w=.3)
# fog hall
loop('327771', 103.3, 110.2, -35, seg=7.5, hi=900, w=.5); s('375533', 103.4, -27, 0, 8, fo=2, w=.4); s('332112', 104.2, -36, .6, 1, w=.4, p=.1)
# the card
s('209941', 109.6, -31, 0, 5, fi=.6, w=.4); s('392404', 115.3, -27, 7.4, 1.2, w=.3); s('349275', 115.95, -32, w=.4); loop('327771', 116, 120.2, -37, seg=5, hi=800)
# the next city
s('332112', 120.0, -25, .5, 1.6); s('429508', 120.5, -26, 10.3, .45, p=.5, onset=True); [s('360601', 120.7 + i * .7, -33, p=.3) for i in range(4)]; s('71778', 121.6, -34, .3, p=.6, w=.7, hi=1800); s('125956', 123.4, -29, .1, 3, w=.4, hi=4000, p=-.4); s('143902', 125.6, -38, 1.6, 4, fi=1.4, fo=1, p=.7, w=.5)
# the mirror
loop('54964', 130, 143.4, -37, seg=9, hi=2500); loop('429112', 130.1, 143.2, -34, seg=5.6, p=.3, lo=500); s('243757', 138.8, -29, 3.5, 4.6, fi=1.5, fo=.1, hi=600, w=.3)
s('203373', 139.55, -19, w=.4, hi=8000); s('203374', 139.85, -23, w=.4, hi=7000, p=-.2)
# title
s('219047', 143.33, -21, w=.7); s('106135', 145.32, -24, 7.0, .4, hi=900, onset=True, w=.4); loop('327771', 143.4, 150.8, -36, seg=8, hi=900)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(140 * SR):int(149 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (149.6, 0), (151.4, -60), (151.5, -60)])
if len(sys.argv) > 5:
    for a in range(0, 150, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.82:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
