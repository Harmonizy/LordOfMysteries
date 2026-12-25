"""Sampled orchestra (MuseScore_General, MIT licence) driven from Python: at(second, bpm) sets the origin, n/pad/swell/theme write notes, render(DIR) makes one dry stem per instrument."""
import sys, os, random, struct, subprocess
from concurrent.futures import ThreadPoolExecutor
SF = '/usr/share/sounds/sf2/MuseScore_General_Full.sf2'
PROG = dict(box=10, celesta=8, harp=46, strings=48, slow=49, trem=44, pizz=45, cello=42, violin=40, bass=43, clar=71, bassoon=70, choir=52, organ=19, timp=47, bone=57, horn=60, piano=0, harpsi=6, bell=14, accord=21, viola=41)
R = random.Random(9); EV = {k: [] for k in PROG}; CC = {k: [] for k in PROG}; T0, B = 0, 1
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def at(s, bpm=72):
    global T0, B; T0, B = s, 60 / bpm
def p(s): return N[s[0]] + (1 if '#' in s else -1 if 'b' in s else 0) + 12 * (int(s[-1]) + 1)
def n(i, beat, s, d, v=70, hum=.010):
    for q in s.split(): EV[i].append((max(0, T0 + beat * B + R.gauss(0, hum)), d * B, p(q), max(1, min(127, int(v + R.gauss(0, 4))))))
def swell(i, b0, b1, pts, k=24):
    for j in range(k + 1): u = j / k * (len(pts) - 1); a = min(int(u), len(pts) - 2); CC[i].append((T0 + (b0 + (b1 - b0) * j / k) * B, int(pts[a] + (pts[a + 1] - pts[a]) * (u - a))))
def pad(i, b, d, s, v=60, pts=(30, 95, 70)): n(i, b, s, d * 1.03, v, .02); swell(i, b, b + d, pts)
def up(s, o): return ' '.join(q[:-1] + str(int(q[-1]) + o) for q in s.split())
TH = [('D4', 1.5), ('E4', .5), ('F4', 1), ('A4', 1), ('Bb4', 1.5), ('A4', .5), ('E4', 2), ('F4', 1.5), ('G4', .5), ('A4', 1), ('D5', 1), ('C#5', 2.5), ('A4', 1.5)]
MAJ = [('D4', 1.5), ('E4', .5), ('F#4', 1), ('A4', 1), ('B4', 1.5), ('A4', .5), ('E4', 2), ('F#4', 1.5), ('G4', .5), ('A4', 1), ('D5', 1), ('D5', 3)]
def theme(i, b, v, o=0, notes=TH, k=1, leg=1.03):
    for s, d in notes: n(i, b, up(s, o), d * leg * k, v + (6 if d >= 1.5 else 0), .016); b += d * k
def clock(b0, b1, ch, v=52, i='pizz', per=2):
    b = b0
    while b < b1 - .01: c = ch[int((b - b0) // per) % len(ch)].split(); j = int(round((b - b0) * 2)) % 4; n(i, b, c[[0, 2, 1, 2][j]], .45, v + (9 if j == 0 else 0), .006); b += .5
def hit(v=110, deep=True, ch='D3 F3 A3'): n('timp', 0, 'D2', 2, v); n('piano', 0, 'D1 D2', 4, v - 12); n('bone', 0, 'D2 A2 D3', 1.6, v - 14); n('horn', 0, ch, 2.4, v - 14); n('bass', 0, 'D1 D2', 3, v - 6)
def waltz(b0, b1, W, v=58, sour=False):
    b, k = b0, 0
    while b < b1 - .1:
        lo, hi = W[k % len(W)].split('|'); n('bassoon', b, lo, .8, v + 6); n('pizz', b, lo, .6, v + 6)
        for j in (1, 2): n('accord' if sour else 'harpsi', b + j, hi, .5, v - 14); n('pizz', b + j, hi, .5, v - 10)
        b += 3; k += 1
_o = ['.']
def var(x):
    o = [x & 127]
    while x > 127: x >>= 7; o.insert(0, (x & 127) | 128)
    return bytes(o)
def midi(i):
    ev = [(0, 0, bytes([0xC0, PROG[i]])), (0, 0, bytes([0xB0, 11, 105]))] + [(t, 1, bytes([0xB0, 11, max(0, min(127, v))])) for t, v in CC[i]]
    for t, d, q, v in EV[i]: ev += [(t, 2, bytes([0x90, q, v])), (t + d, 0, bytes([0x80, q, 0]))]
    # after a swell has ended, plain notes come back at normal level
    end = sorted(CC[i])
    for t, d, q, v in EV[i]:
        prev = [c for c in end if c[0] <= t + .06]; near = [c for c in end if t - .06 <= c[0] <= t + d]
        if not near and (not prev or t - prev[-1][0] > .3): ev.append((max(0, t - .02), 0, bytes([0xB0, 11, 105])))
    ev.sort(key=lambda e: (round(e[0] * 1000), e[1])); tr = b'\0\xff\x51\x03' + (500000).to_bytes(3, 'big'); last = 0
    for t, _, m in ev: k = round(t * 1000); tr += var(k - last) + m; last = k
    tr += var(4000) + b'\xff\x2f\0'; f = f'{_o[0]}/{i}.mid'; open(f, 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 500) + b'MTrk' + struct.pack('>I', len(tr)) + tr)
    r = subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.5', '-r', '48000', '-F', f'{_o[0]}/{i}.wav', SF, f], capture_output=True, text=True); return i, r.returncode, len(EV[i]), r.stderr[-200:]
def render(out):
    _o[0] = out; os.makedirs(out, exist_ok=True)
    with ThreadPoolExecutor(2) as ex:
        for r in ex.map(midi, [i for i in PROG if EV[i]]): print(*r)
