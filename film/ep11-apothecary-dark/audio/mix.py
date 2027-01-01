"""Mix: narration + sampled orchestra in a hall + recorded sound effects (CC0). mix.py VOICE STEMS_DIR FX_DIR OUT.wav"""
import json, sys, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt, sosfiltfilt, resample_poly
VOICE, ST, FX, OUT = sys.argv[1:5]; SR = 48000; DUR = 315.7; NN = int(DUR * SR); rs = np.random.default_rng(62)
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
music *= env([(0, 1), (9.9, 0), (29.5, 2), (34, 1), (63.3, 0), (75.3, 1), (98, 0), (105.6, 1), (126.6, 1), (136, 0), (154.3, 0), (161.5, 1), (171, 1), (180.5, 0), (188.3, 1), (200.6, 2), (214.5, 1), (214.8, 3), (222, 2), (225.5, 1), (234.5, 2), (246.8, 1), (248.6, -6), (248.75, -60), (251.9, -60), (252.1, 2), (262, 2), (262.4, 0), (284.5, 1), (291.3, 3), (296.5, 1), (303.0, 0), (303.9, -60), (306.1, -60), (306.3, 2), (315.7, 2)])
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
tick = lambda a, b, v=-37, p=0: loop('429112', a, b, v + 7, seg=5.6, lo=500, p=p)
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
one = lambda t, v=-16, w=.7: s('429112', t, v, 0, .28, onset=True, lo=300, w=w)  # one single tick
harbour = lambda a, b, v=-36: loop('71778', a, b, v, seg=5, hi=1300, w=.3, rate=.5)
scratch = lambda a, b, v=-28, q=.34, p=0: [s('367328', a + i * q, v - 2 * (i % 2), .5, .22, rate=1.2, w=.2, p=p) for i in range(int((b - a) / q))]
# a bottle with no label
street(0, 9.9, -43); glass(1.4, -26); [step(5.0 + i * .5, -32, -.4) for i in range(2)]; glass(8.2, -23, .2)
# behind their backs
street(9.8, 18.3, -38); whoosh(9.85, -23, 1.5); thud(10.6, -24, .8, -.3); thud(12.2, -23, 1.8, -.3); whoosh(15.35, -26, 1.6); glass(15.6, -27, .3); [s('71778', 16.0 + i * .5, -29, .6, .16, hi=3000, rate=1.4, p=.3) for i in range(3)]
whoosh(18.2, -23, 1.5); thud(20.2, -23, 1.8, -.3); whoosh(21.55, -26, 1.6); cloth(22.1, -25, .9, .3); cloth(23.0, -28, 1, .3)
street(24.6, 29.5, -42); [(cloth(a, -25, 1.2, p_), thud(a + .05, -23, 1.7, p_)) for a, p_ in ((24.65, -.4), (26.0, 0), (27.5, .4))]
whoosh(29.5, -22, .8); thud(31.0, -22, 1.1)
# Eli: his room ticks
tick(34.1, 47.3, -35, -.3); fire(34.1, 63.3, -42); chair(38.0, 38.5, -30, .3); tick(47.3, 51.1, -33, -.2); tick(51.1, 55.1, -41); tick(55.0, 57.5, -25); tick(57.5, 63.3, -38, -.2); whoosh(51.1, -30, .6); whoosh(57.4, -30, .6)
# the loudest scolding of her life
whoosh(63.2, -21, 1.5); thud(63.8, -18, 1.4); mutter(64.6, 66.6, -31, .13); thud(68.8, -16, 1.1, .3); mutter(69.0, 70.6, -28, .12); [(whoosh(a - .1, -24, 1.6), thud(a, -18, 1.3)) for a in (70.85, 72.0, 73.8)]; glass(71.4, -27, -.3)
tick(75.3, 83.1, -36, -.3); fire(75.3, 83, -42)
# twelve recipes
street(83, 98.3, -46); cloth(83.3, -25); scratch(84.0, 86.0, -29); [scratch(a, a + .7, -27) for a in (86.6, 87.7, 88.8, 89.9, 90.8)]; [glass(a, -33, .4) for a in (87.3, 88.4, 89.5)]; cloth(93.9, -32)
# it works; the light does not agree
tick(98.3, 105.6, -34, -.3); [step(100.3 + i * .55, -29, -.1) for i in range(3)]; [click(a, -31, 2.0, .1) for a in (102.6, 103.5, 104.4)]; whoosh(105.5, -30, .6); tick(105.6, 114.4, -39, -.2)
# the letter, and one sentence
cloth(114.6, -24, 1.3); cloth(116.0, -29, 1.5); tick(114.4, 126.6, -38, -.3); tick(126.6, 132.5, -34, -.3); glass(132.8, -28)
# the old books
cloth(135.8, -24, .9); [(cloth(a, -24, 1.1, p_), thud(a + .05, -24, 1.7, p_)) for a, p_ in ((138.4, .3), (142.0, .3), (145.0, -.3), (148.9, .3), (151.0, .1))]
# no clock in the room
night(154.3, 161.5, -42); scratch(155.2, 157.4, -38, .42); one(160.4, -12); beat(161.8, 171, 1.0, -23); tick(161.5, 166.6, -30, .5); [one(166.9 + i * 1.0, -23 - i) for i in range(4)]; s('341178', 166, -32, 5.6, 2.4, fi=.8, fo=.6, hi=1000, w=.5, rate=.6)
# one question, and no answer
street(171.5, 180.5, -45); ding(171.6, -26, 1.5, -.4); [step(171.9 + i * .5, -28, -.3) for i in range(3)]; cloth(176.3, -32, 1.3)
whoosh(180.4, -24, 1.5); thud(181.1, -24, 1.6, -.3); thud(183.1, -24, 1.4); thud(186.1, -25, 1.0, .3)
# the night she listens
tick(188.3, 200.6, -35, -.2); fire(188.3, 214.7, -40); [step(188.5 + i * .55, -29, .3) for i in range(3)]; chair(190.4, 191.2, -28, .3); tick(200.6, 206, -37, -.2); tick(206, 210.5, -28); tick(210.5, 214.7, -36, -.2)
# she runs
street(214.6, 218.9, -36); whoosh(214.6, -18, 1.5); click(214.9, -22, 1.6); run(214.8, 218.9, -21, .29); harbour(218.8, 225.5, -33); [thud(219.0 + i * .33, -25 - .5 * i, 1.5) for i in range(10)]; s('341178', 222.5, -27, 5.6, 2.2, fi=.3, fo=1, hi=500, w=.9, rate=.42, p=.3); steam(222.4, 225.3, -40, p=.3)
# a label at last
pour(225.9, 228.3, -25); glass(228.9, -26); scratch(230.0, 233.0, -26, .32); glass(233.3, -26, .1)
# the chair, all night
chair(234.6, 236.0, -24, .3); tick(234.5, 243.3, -35, -.3); fire(234.5, 251, -40); night(242.5, 251, -44); tick(243.3, 247.4, -30, 0); [one(a, v, .5) for a, v in ((247.55, -17), (248.05, -18), (248.65, -19))]  # the last three, then nothing
# Nora
street(251.9, 262, -45); [step(252.3 + i * .6, -30, .3) for i in range(3)]; chair(254.3, 254.8, -30, .3); click(256.8, -22, 2.2); cloth(259, -34, 1.2)
# the sum
cloth(262.1, -25, .9); [(cloth(a, -28, 1.4, p_), thud(a + .05, -23, 1.7, p_)) for a, p_ in ((264.6, -.3), (267.0, -.3), (268.9, .3), (270.2, .3))]; cloth(272.7, -25, .8); [thud(a, -19, .9) for a in (273.2, 276.4)]; cloth(279.4, -25, .9); glass(279.8, -27, .2); thud(281.7, -22, 1.1)
# the next bottle
pour(284.8, 285.7, -27, -.2); cloth(285.9, -22, .8, .1); whoosh(286.0, -25, .9); glass(286.7, -25, .1); whoosh(290.9, -22); thud(292.3, -22, 1.2)
# every bottle has a label; no clock in the room
[glass(297.3 + i * .6, -30, -.4 + .25 * i) for i in range(4)]; night(301, 315.7, -43); scratch(301.6, 303.9, -33, .36); one(304.35, -11); ding(307.5, -33, 1.6, .2); ding(310.0, -35, 1.7, .2); s('366086', 312.0, -20, 0, 2.4, fo=1.6, hi=600, w=.5)
fx += fftconvolve(wet, HALL, axes=0)[:NN]
# ---- balance: music and effects step back under the voice
m0 = np.sqrt((music[int(114 * SR):int(150 * SR)] ** 2).mean()); music *= db(-17.5) / m0
music = music * (1 - gate * (1 - db(-5.5))); dip = sosfilt(butter(1, (900, 3800), 'band', fs=SR, output='sos'), music, axis=0); music -= dip * gate * .35
trim = np.zeros(NN)  # every paragraph: the music at least 7 dB under the voice (rule 50, step 8)
for a_, b_, at_ in CUT: q = slice(int(at_ * SR), int((at_ + b_ - a_) * SR)); trim[q] = min(0, 20 * np.log10(np.sqrt((V[q] ** 2).mean()) / np.sqrt((music[q] ** 2).mean() + 1e-12)) - 7)
music *= db(np.minimum(0, sosfiltfilt(butter(1, .5, 'low', fs=SR, output='sos'), trim)))[:, None]
if len(sys.argv) > 5: print('voice over music, each paragraph:', *[round(20 * np.log10(np.sqrt((V[q] ** 2).mean()) / np.sqrt((music[q] ** 2).mean() + 1e-12)), 1) for q in [slice(int(c * SR), int((c + b - a) * SR)) for a, b, c in CUT]])
fx *= 1 - gate * (1 - db(-3)); mix = V + music + fx; mix *= env([(0, -30), (.35, 0), (314.1, 0), (315.5, -60), (315.7, -60)])
if len(sys.argv) > 5:
    for a in range(0, 316, 5): q = slice(a * SR, (a + 5) * SR); print(f'{a:4d}s', *[f'{nm} {20 * np.log10(np.sqrt((x[q] ** 2).mean()) + 1e-9):6.1f}' for nm, x in (('voice', V), ('music', music), ('fx', fx))])
sf.write(OUT + '.raw.wav', mix * .5, SR, subtype='FLOAT')
import json, re
L = 'loudnorm=I=-14:TP=-1.5:LRA=13'; r = subprocess.run(['ffmpeg', '-hide_banner', '-i', OUT + '.raw.wav', '-af', L + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr; j = json.loads(re.findall(r'\{[^{}]+\}', r)[-1]); print(j['input_i'], j['input_tp'], j['input_lra'])
g = -14 - float(j['input_i']); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', OUT + '.raw.wav', '-af', f'volume={g}dB,aresample=192000,alimiter=limit=0.60:attack=4:release=80:level=false,aresample=48000', '-c:a', 'pcm_s24le', OUT], check=True); os.remove(OUT + '.raw.wav')
