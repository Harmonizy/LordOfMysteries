"""The film's score, played note by note on the sampled orchestra in MuseScore_General (MIT licence).
score.py OUT_DIR -> one wav stem per instrument (dry); mix.py places them in a hall. 72 BPM, D minor, one bar = 3.333 s."""
import sys, os, random, struct, subprocess
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; SF = '/usr/share/sounds/sf2/MuseScore_General_Full.sf2'; os.makedirs(OUT, exist_ok=True)
PROG = dict(box=10, celesta=8, harp=46, strings=48, slow=49, trem=44, pizz=45, cello=42, violin=40, bass=43, clar=71, bassoon=70, choir=52, organ=19, timp=47, bone=57, horn=60, piano=0, harpsi=6, bell=14, accord=21, viola=41)
R = random.Random(18); EV = {k: [] for k in PROG}; CC = {k: [] for k in PROG}; B = 60 / 72
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
def p(s):
    a = 1 if '#' in s else -1 if 'b' in s else 0
    return N[s[0]] + a + 12 * (int(s[-1]) + 1)
def n(i, beat, s, d, v=70, hum=.012):
    for q in s.split():
        t = max(0, beat * B + R.gauss(0, hum)); EV[i].append((t, d * B, p(q), max(1, min(127, int(v + R.gauss(0, 4))))))
def swell(i, b0, b1, pts):  # expression curve over beats b0..b1
    k = 24
    for j in range(k + 1):
        u = j / k * (len(pts) - 1); a = min(int(u), len(pts) - 2); CC[i].append(((b0 + (b1 - b0) * j / k) * B, int(pts[a] + (pts[a + 1] - pts[a]) * (u - a))))
def pad(i, b, d, s, v=60, pts=(30, 95, 70)): n(i, b, s, d * 1.04, v, .02); swell(i, b, b + d, pts)
# the man's theme: it climbs, reaches, and falls back short of home
TH = [('D4', 1.5), ('E4', .5), ('F4', 1), ('A4', 1), ('Bb4', 1.5), ('A4', .5), ('E4', 2), ('F4', 1.5), ('G4', .5), ('A4', 1), ('D5', 1), ('C#5', 2.5), ('A4', 1.5)]
def up(s, o): return ' '.join(q[:-1] + str(int(q[-1]) + o) for q in s.split())
def theme(i, b, v, o=0, notes=TH, leg=1.03, k=1):
    for s, d in notes: n(i, b, up(s, o), d * leg * k, v + (6 if d >= 1.5 else 0), .018); b += d * k
# --- 0-15 s: a room, a red moon, a stranger in the mirror
swell('slow', 0, 18, (20, 60, 45, 80, 40))
for b, c in [(0, 'D2 A2 D3'), (4, 'D2 A2 E3'), (8, 'Bb1 F2 D3'), (12, 'G1 D2 Bb2'), (16, 'A1 E2 C#3')]: n('slow', b, c, 4.1 if b < 16 else 2, 58, .02)
theme('box', 1, 62, 1)
for b, s in [(9, 'D6'), (10.5, 'F5'), (11.5, 'E5'), (13, 'Bb5'), (14.5, 'A5'), (16, 'C#6'), (17, 'E5')]: n('box', b, s, 2, 50)
pad('viola', 11.6, 6.2, 'A4 Bb4', 44, (0, 75, 20)); n('piano', 11.9, 'D2 D1', 4, 56)
# --- 15-30 s: the coat, then the city wakes: clockwork
for b, c in [(18, 'D2 A2 F3'), (22, 'C2 G2 E3'), (26, 'Bb1 F2 D3'), (28, 'Bb1 F2 D3'), (32, 'G1 D2 Bb2'), (35, 'A1 E2 C#3')]: n('slow', b, c, 4.1 if b not in (26, 32, 35) else (2 if b == 26 else 3 if b == 32 else 1.2), 56, .02)
swell('slow', 18, 36, (35, 60, 50, 85, 70, 40)); theme('cello', 18.5, 66, -1, TH[:9]); swell('cello', 18, 28, (50, 95, 60))
def clock(b0, b1, chords, v=52, i='pizz'):  # restless eighth-note works
    b = b0
    while b < b1 - .01:
        c = chords[int((b - b0) // 2) % len(chords)].split(); j = int(round((b - b0) * 2)) % 4; n(i, b, c[[0, 2, 1, 2][j]], .45, v + (9 if j == 0 else 0), .006); b += .5
clock(28, 36, ['Bb2 D3 F3', 'D3 F3 A3', 'G2 Bb2 D3', 'A2 C#3 E3'], 58); clock(28, 36, ['D4 F4 Bb4', 'D4 F4 A4', 'D4 G4 Bb4', 'C#4 E4 A4'], 44, 'harp')
for b in range(28, 36, 2): n('bass', b, ['Bb1', 'D2', 'G1', 'A1'][(b - 28) // 2], 1.6, 66)
theme('horn', 28, 58, 0, [('F3', 1.5), ('G3', .5), ('A3', 2), ('Bb3', 1.5), ('A3', .5), ('E3', 2)])
# --- 30-45 s: newspapers: dry, curious, a little comic
NW = ['D3 F3 A3', 'D3 F3 A3', 'G2 Bb2 D3', 'A2 C#3 E3']; clock(36, 54, NW, 60)
for k, b in enumerate(range(36, 54, 2)): n('bassoon', b, ['D2', 'A1', 'G1', 'A1'][k % 4], .5, 66); n('harpsi', b + 1, ['A3 D4 F4', 'A3 D4 F4', 'Bb3 D4 G4', 'A3 C#4 E4'][k % 4], .4, 42)
cl = [('A4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5), ('D4', 1), ('E4', .5), ('F4', .5), ('G4', .5), ('A4', .5), ('G4', .5), ('E4', .5), ('C#4', 2)]
theme('clar', 37, 62, 0, cl, .8); theme('clar', 45, 58, 0, cl[:7], .8); swell('clar', 36, 54, (80, 95, 70, 80))
pad('trem', 44, 10, 'D3 Ab3', 46, (0, 35, 90, 40)); n('celesta', 48.2, 'D6 Ab6', 2, 50); n('celesta', 49.8, 'C#6 G6', 2, 46); n('timp', 44.8, 'D2', 3, 48)
# --- 45-60 s: the staircase: the same four notes, one step higher every bar
root = ['D', 'Eb', 'E', 'F', 'F#']
SC = {'D': 'D3 F3 A3', 'Eb': 'Eb3 Gb3 Bb3', 'E': 'E3 G3 B3', 'F': 'F3 Ab3 C4', 'F#': 'F#3 A3 C#4'}
for k, r in enumerate(root):
    b = 54 + 4 * k; e = min(b + 4, 72); clock(b, e, [SC[r]], 56 + 7 * k); clock(b, e, [up(SC[r], 1)], 34 + 9 * k, 'harp')
    if k > 0: n('trem', b, up(SC[r], 1), (e - b) * 1.02, 48 + 8 * k)
    n('cello', b, up(SC[r].split()[0], -1), (e - b), 68 + 6 * k); n('bass', b, up(SC[r].split()[0], -1), e - b, 66 + 6 * k)
    if k > 1: n('horn', b, up(SC[r].split()[2], 0), e - b, 50 + 9 * k)
    for j in range(int((e - b) * (1 if k < 3 else 2))): n('timp', b + j / (1 if k < 3 else 2), up(SC[r].split()[0], -1), .5, 40 + 8 * k + (10 if j == 0 else 0))
swell('trem', 58, 72, (20, 60, 115)); swell('horn', 60, 72, (40, 80, 115)); swell('cello', 54, 72, (60, 90, 115)); swell('bass', 54, 72, (70, 90, 115)); pad('choir', 64, 8, 'F#3 C4 F#4', 58, (0, 60, 115))
# --- 60-70 s: he loses: panic, whispers, the thing
clock(72, 76, ['D3 Ab3 D4', 'Eb3 A3 Eb4'], 84); clock(72, 76, ['D2 Ab2 D3', 'Eb2 A2 Eb3'], 84)
for j in range(16): n('timp', 72 + j / 4, 'D2' if j % 4 < 2 else 'Eb2', .3, 58 + (22 if j % 4 == 0 else 0) + j)
n('bone', 72, 'D2 Ab2', 1.6, 78); n('bone', 74.55, 'Eb2 A2', 1.4, 90)
for j, s in enumerate('D4 Eb4 E4 F4 F#4 G4 Ab4 A4'.split()): n('trem', 76 + j * .43, s, 3.7 - j * .43, 70)
swell('trem', 76, 79.6, (30, 70, 127)); pad('choir', 76, 3.6, 'D4 Eb4 A4', 60, (10, 50, 120))
for j in range(14): n('timp', 76.4 + j * .23, 'D2', .3, 34 + j * 5)
swell('bone', 72, 84, (110, 110, 127, 127)); H = 79.62
for i, s, v in [('bone', 'D1 D2 Ab2 Eb3', 118), ('horn', 'D3 Ab3 Eb4', 116), ('organ', 'D1 D2 Ab2 Eb3 A3', 104), ('choir', 'D3 Ab3 Eb4 A4', 110), ('trem', 'D5 Eb5 A5', 105), ('bass', 'D1 Eb1', 116), ('timp', 'D2', 124), ('piano', 'D1 Eb1 D2', 118)]: n(i, H, s, 3.95, v, .004)
for b in (80.6, 81.6, 82.35, 83.0, 83.3): n('timp', b, 'D2', .5, 112); n('piano', b, 'D1 Eb1', .6, 104); n('bone', b, 'D2 Eb2', .5, 108)
for i in ('horn', 'choir', 'trem', 'organ', 'bass'): swell(i, 79.5, 83.6, (110, 85, 127))
# --- 70-80 s: scales: almost nothing, so that the line is heard
pad('bass', 84.6, 4.6, 'D1 D2', 60, (0, 70, 0)); pad('cello', 85, 4.2, 'A2 Eb3', 48, (0, 70, 0))
n('bell', 90.66, 'D4', 5, 70); n('piano', 90.66, 'D1 D2', 5, 74); n('bell', 92.22, 'Ab3', 4, 74); n('piano', 92.22, 'Ab0 D1', 4, 84); pad('trem', 92.2, 3.8, 'D3 Ab3', 44, (30, 75, 0))
# --- 80-96.7 s: paper theatre: three in a bar, a wind-up waltz, then a sour fairground
W3 = ['D2|F3 A3', 'D2|F3 A3', 'G2|Bb3 D4', 'A2|C#4 G4']; b = 96.0; k = 0
while b < 111:
    lo, hi = W3[k % 4].split('|'); n('bassoon', b, lo, .6, 64); n('pizz', b, lo, .5, 66)
    for j in (.6667, 1.3333): n('harpsi', b + j, hi, .4, 44); n('pizz', b + j, hi, .4, 48)
    b += 2; k += 1
u = 2 / 3
for bb, s, d in [(98, 'D5', 2), (100 - 2 / 3, 'E5', 1), (100, 'F5', 2), (102 - 2 / 3, 'A5', 1), (102, 'Bb5', 2), (104 - 2 / 3, 'A5', 1), (104, 'E5', 3), (106, 'F5', 2), (108 - 2 / 3, 'G5', 1), (108, 'A5', 1), (108 + u, 'F5', 1), (108 + 2 * u, 'D5', 1), (110, 'C#5', 2)]: n('box', bb, s, d * u * 1.3, 66); n('celesta', bb, up(s, 0), d * u, 38)
b = 111; k = 0
while b < 115.9:
    lo, hi = W3[k % 4].split('|'); n('bassoon', b, lo, .6, 74); n('accord', b, up(lo, 1), .5, 58)
    for j in (.6667, 1.3333): n('accord', b + j, hi, .35, 54)
    b += 2; k += 1
for bb, s, d in [(111, 'A4', 1), (111 + u, 'Bb4', 1), (111 + 2 * u, 'A4', 1), (113, 'Ab4', 1), (113 + u, 'F4', 1), (113 + 2 * u, 'D4', 1), (115, 'C#5', 1.4)]: n('accord', bb, s + ' ' + up(s, 1), d * u, 66); n('clar', bb, up(s, 1), d * u * .9, 64)
# --- 96.7-103.3 s: his face: one piano, one cello
for bb, s, d, v in [(116, 'D3 A3', 2, 44), (116.5, 'F4', 1.5, 56), (117.5, 'A4', 2, 58), (119, 'Bb2 F3', 2, 44), (119.5, 'D4', 1, 48), (120, 'Bb4', 2, 60), (121.5, 'A4', 1, 54), (122, 'G2 D3', 2, 44), (122.5, 'E4', 2, 56), (123.3, 'D4', 1, 48)]: n('piano', bb, s, d * 1.6, v, .02)
theme('cello', 117.5, 62, -1, [('A4', 1.5), ('Bb4', .5), ('A4', 1), ('F4', 1), ('E4', 2.5)]); swell('cello', 116, 124, (35, 100, 60, 30))
# --- 103.3-110 s: above the grey fog: sacred
pad('organ', 124, 4, 'D2 A2 D3 F3', 52, (60, 95)); pad('organ', 128, 4, 'Bb1 F2 D3 E3', 52, (95, 80)); pad('choir', 124, 4, 'D4 F4 A4', 64, (25, 100)); pad('choir', 128, 4, 'D4 E4 Bb4', 66, (100, 70)); n('bell', 124, 'D4', 6, 52); n('harp', 126, 'D3 A3 E4', 3, 50)
# --- 110-120 s: the card, and the man on the other side of it
for bb, c in [(132, 'D2 A2 F3 D4'), (134, 'Bb1 F2 D3 D4'), (136, 'G1 D2 Bb2 D4')]: n('slow', bb, c, 2.1, 64, .02)
swell('slow', 132, 138.6, (50, 105, 90, 20))
for j in range(12): n('harp', 132 + j / 2, ['D3', 'A3', 'D4', 'F4', 'Bb2', 'F3', 'D4', 'F4', 'G2', 'D3', 'Bb3', 'D4'][j], 1.5, 56)
theme('violin', 132, 66, 0, TH[:7]); swell('violin', 132, 139, (55, 105, 100, 30)); n('celesta', 138.5, 'A5 D6 F6', 3, 46)
for bb, s, d, v in [(139, 'F3 C4', 3, 46), (139.3, 'F4', 1.5, 58), (140.4, 'G4', .8, 52), (140.9, 'A4', 1.2, 58), (141.8, 'D5', 2.4, 62), (142, 'Bb2 F3', 2, 44)]: n('piano', bb, s, d * 1.5, v, .02)
pad('slow', 139.5, 4.5, 'F2 C3 A3', 42, (10, 65, 40))
# --- 120-130 s: Backlund: a bigger, colder machine
CB = ['D3 F3 A3', 'D3 F3 A3', 'Bb2 D3 F3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']; clock(144, 156, CB, 66); clock(144, 156, [up(c, 1) for c in CB], 46, 'harp'); clock(144, 156, [up(c, -1) for c in CB], 58)
for k, c in enumerate(CB): n('bass', 144 + 2 * k, up(c.split()[0], -1), 1.9, 72); n('timp', 144 + 2 * k, 'D2' if k < 4 else 'G2' if k == 4 else 'A2', .6, 58)
pad('trem', 148, 8, 'A4 Bb4', 48, (10, 90, 40)); theme('horn', 148, 62, -1, TH[:7]); swell('horn', 144, 156, (60, 100, 70)); n('box', 150.4, 'D6', 2, 52); n('box', 152.8, 'Ab5', 2, 52)
# --- 130-143.3 s: the mirror again, and the theme at last in full
for bb, c, d in [(156, 'D2 A2 D3', 4), (160, 'D2 A2 F3', 2), (162, 'Bb1 F2 D3 F3', 2), (164, 'G1 D2 Bb2 G3', 2), (166, 'F1 C2 A2 F3', 2), (168, 'E1 Bb1 G2 E3', 2), (170, 'A1 E2 C#3 A3', 2)]: n('slow', bb, c, d * 1.04, 56 + (bb - 156) * 1.6, .02); n('bass', bb, c.split()[0] if c.split()[0] not in ('E1', 'F1') else c.split()[0], d, 56 + (bb - 156))
swell('slow', 156, 172, (25, 45, 80, 100, 127)); swell('bass', 156, 172, (40, 70, 110)); theme('box', 156.5, 54, 1, TH[:4])
theme('violin', 160, 74, 1, TH[:7]); theme('cello', 160, 74, 0, TH[:7]); theme('horn', 160, 58, 0, TH[:7]); theme('violin', 168, 88, 1, [('F4', 1), ('A4', 1), ('C#5', 2)]); theme('horn', 168, 84, 0, [('F4', 1), ('A4', 1), ('C#5', 2)])
for i in ('violin', 'cello', 'horn'): swell(i, 160, 172, (50, 95, 90, 125))
pad('choir', 164, 8, 'D4 G4', 56, (0, 60, 110)); pad('trem', 168, 4, 'E4 A4 C#5', 66, (20, 120))
for j in range(12): n('timp', 169 + j / 4, 'A2', .3, 40 + j * 6)
# --- 143.3 s: title
for i, s, v in [('slow', 'D2 A2 D3 F3 A3 D4', 100), ('organ', 'D1 D2 A2 D3', 84), ('choir', 'D4 F4 A4 D5', 92), ('bone', 'D2 A2 D3', 92), ('horn', 'D3 F3 A3', 92), ('bass', 'D1 D2', 104), ('timp', 'D2', 118), ('bell', 'D4', 92), ('piano', 'D1 D2', 100)]: n(i, 172, s, 5.4, v, .004); swell(i, 172, 177.6, (120, 95, 55, 0) if i not in ('timp', 'bell', 'piano') else (110, 110))
for bb, s in [(175, 'D5'), (176, 'E5'), (176.6, 'F5'), (177.4, 'A5'), (178.6, 'D6')]: n('box', bb, s, 3, 56)
def var(x):
    o = [x & 127]
    while x > 127: x >>= 7; o.insert(0, (x & 127) | 128)
    return bytes(o)
def midi(i):
    ev = [(0, 0, bytes([0xC0, PROG[i]])), (0, 0, bytes([0xB0, 11, CC[i] and 60 or 110]))]
    ev += [(t, 1, bytes([0xB0, 11, max(0, min(127, v))])) for t, v in CC[i]]
    for t, d, q, v in EV[i]: ev += [(t, 2, bytes([0x90, q, v])), (t + d, 0, bytes([0x80, q, 0]))]
    ev.sort(key=lambda e: (round(e[0] * 1000), e[1])); tr = b'\0\xff\x51\x03' + (500000).to_bytes(3, 'big'); last = 0
    for t, _, m in ev: k = round(t * 1000); tr += var(k - last) + m; last = k
    tr += var(6000) + b'\xff\x2f\0'; f = f'{OUT}/{i}.mid'; open(f, 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 500) + b'MTrk' + struct.pack('>I', len(tr)) + tr)
    r = subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.5', '-r', '48000', '-F', f'{OUT}/{i}.wav', SF, f], capture_output=True, text=True); return i, r.returncode, len(EV[i]), r.stderr[-200:]
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(midi, [i for i in PROG if EV[i]]): print(*r)
