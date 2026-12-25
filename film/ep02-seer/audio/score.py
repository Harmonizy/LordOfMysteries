"""Episode 2 score on the sampled orchestra in MuseScore_General (MIT licence). score.py OUT_DIR -> one dry stem per instrument.
at(second, bpm) moves the origin, so every cue starts exactly on its cut; beats below are local to the cue."""
import sys, os, random, struct, subprocess
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; SF = '/usr/share/sounds/sf2/MuseScore_General_Full.sf2'; os.makedirs(OUT, exist_ok=True)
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
# 0 search in the rain
at(0, 72)
for b, c, d in [(0, 'D2 A2 D3', 4), (4, 'Bb1 F2 D3', 4), (8, 'G1 D2 Bb2', 2.5), (10.5, 'A1 E2 C#3', 3)]: n('slow', b, c, d * 1.03, 60, .02)
swell('slow', 0, 13.5, (20, 75, 60, 95, 60)); theme('box', 1, 60, 1, TH[:7]); theme('cello', 8.4, 62, -1, TH[:4]); swell('cello', 8, 13.5, (50, 95, 40)); pad('trem', 4, 4.4, 'D4 A4', 40, (0, 60, 10)); n('timp', 0, 'D2', 3, 52)
# the Seer card
at(11.7); n('bell', 0, 'D4', 5, 74); pad('choir', -.2, 3.2, 'D4 F4 A4', 66, (40, 110, 30)); n('harp', -.6, 'D3', 2, 50)
for j, s in enumerate('A3 D4 F4 A4 D5 F5 A5 D6'.split()): n('harp', -.6 + j * .09, s, 2, 48 + j * 3)
pad('organ', 0, 3, 'D2 A2 D3', 50, (70, 90, 20))
# potion: curious little works
at(14.25, 100); CH = ['D3 F3 A3', 'D3 F3 A3', 'G2 Bb2 D3', 'A2 C#3 E3']; clock(.5, 32.5, CH, 56)
for k, b in enumerate(range(0, 32, 2)): n('bassoon', b + .5, ['D2', 'A1', 'G1', 'A1'][k % 4], .5, 62); n('harpsi', b + 1.5, ['A3 D4 F4', 'A3 D4 F4', 'Bb3 D4 G4', 'A3 C#4 E4'][k % 4], .4, 40)
CL = [('A4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5), ('D4', 1), ('E4', .5), ('F4', .5), ('G4', .5), ('A4', .5), ('G4', .5), ('E4', .5), ('C#4', 2)]
theme('clar', 2.5, 62, 0, CL, 1, .8); theme('clar', 18.5, 60, 0, CL, 1, .8); pad('viola', 10, 8, 'D4 A4', 46, (0, 70, 40)); pad('viola', 18, 14, 'D4 Bb4', 48, (30, 80, 100))
for s, q in [(22.95, 'D5'), (25.1, 'A5 D6'), (27.5, 'E5'), (28.6, 'F5'), (30.05, 'G5'), (31.05, 'Ab4'), (32.45, 'A5 C#6')]: at(s); n('celesta', 0, q, 1.4, 70); n('harp', .06, q, 1.6, 52)
# taste
at(34.0, 72); pad('trem', 0, 2.4, 'C#4 G4 Bb4', 50, (20, 110)); n('timp', 1.6, 'A2', .9, 46)
at(36.15, 84); n('bassoon', 0, 'D2', .5, 92); n('pizz', 0, 'D2 Ab2', .5, 88); n('bassoon', .9, 'F3', .6, 70); n('bassoon', 1.5, 'E3', .6, 70); n('bassoon', 2.1, 'Eb3', .6, 72); n('bassoon', 2.7, 'D3', 1.5, 74)
for b, s in [(4, 'D3'), (4.5, 'F3'), (5, 'Ab3'), (6, 'D3')]: n('pizz', b, s, .4, 62)
n('harpsi', 6, 'D2 Ab2 C3', .7, 64)
# spirit vision
at(41.5, 72); pad('choir', .4, 6, 'D4 A4 E5', 62, (0, 100, 80)); pad('choir', 6.4, 5.4, 'Bb3 F4 D5', 62, (80, 100, 30)); pad('slow', .4, 6, 'D2 A2 E3', 54, (10, 80, 60)); pad('slow', 6.4, 5.4, 'Bb1 F2 D3', 54, (60, 80, 30))
for j in range(40): n('harp', .8 + j * .25, ['D4', 'A4', 'E5', 'F5', 'D5', 'A4'][j % 6] if j < 23 else ['Bb3', 'F4', 'D5', 'A5', 'D5', 'F4'][j % 6], 1, 40 + (j % 6 == 0) * 10)
for b, s in [(2, 'A5'), (3.5, 'E6'), (5, 'D6'), (7, 'F6'), (9.2, 'D6'), (9.55, 'E6'), (9.9, 'F6'), (10.25, 'A6')]: n('celesta', b, s, 2, 50)
# the fishmonger: a penny theatre waltz that is stopped by a fish
at(51.5, 176); W = ['D2|F3 A3', 'D2|F3 A3', 'G2|Bb3 D4', 'A2|C#4 G4']; waltz(0, 16.4, W, 62)
for b, s, d in [(0, 'D5', 2), (2, 'E5', 1), (3, 'F5', 2), (5, 'A5', 1), (6, 'Bb5', 2), (8, 'A5', 1), (9, 'E5', 3), (12, 'F5', 1), (13, 'E5', 1), (14, 'D5', 1), (15, 'C#5', 1)]: n('box', b, s, d * 1.2, 66); n('clar', b, up(s, -1), d * .8, 56)
at(57.35, 100); n('timp', 0, 'D2', 1, 108); n('bone', .02, 'D2 Ab2', .5, 88)
for b, s, d in [(1.3, 'F3', .6), (2.0, 'E3', .6), (2.7, 'Eb3', .6), (3.4, 'D3', 1.3)]: n('bone', b, s, d, 62); n('bassoon', b, up(s, -1), d, 66)
# the glove
at(60.5, 66)
for b, s, d, v in [(0, 'D3 A3', 2, 46), (.5, 'F4', 1.5, 56), (1.5, 'A4', 2, 58), (3, 'Bb2 F3', 2, 46), (3.5, 'D4', 1, 48), (4, 'Bb4', 2, 60), (5.5, 'A4', 1, 54), (6, 'G2 D3', 2, 44), (6.5, 'E4', 1, 54), (7.5, 'F4', 1, 54), (8.3, 'A2 E3', 2, 46), (8.8, 'C#4', 1.6, 50)]: n('piano', b, s, d * 1.6, v, .02)
theme('cello', 2, 64, -1, TH[:7], .95); swell('cello', 0, 10.5, (30, 100, 80, 20)); pad('slow', 3, 7.6, 'D3 F3', 42, (0, 70, 10))
# pendulum rules
at(70.5, 90); clock(0, 13.5, ['D3 A3 D4', 'D3 F3 A3', 'Bb2 D3 F3', 'A2 C#3 E3'], 44, 'harp'); clock(0, 7.8, ['D2 A2 D3', 'D2 F2 A2'], 50)
for b in range(0, 14, 2): n('celesta', b + .5, ['A5', 'D6', 'F5', 'E5', 'A5', 'D6', 'C#6'][b // 2], 1, 42)
at(75.9, 90)
for j, s in enumerate('D4 F#4 A4 D5'.split()): n('box', .5 + j * .25, s, 1.4, 66)
at(78.1, 90)
for j, s in enumerate('D4 Bb3 Ab3 D3'.split()): n('box', .5 + j * .25, s, 1.4, 66); n('bassoon', .5 + j * .25, up(s, -1), .3, 52)
# is she alive?
at(80.0, 72); pad('viola', 0, 6.4, 'A3 E4', 46, (0, 65, 55)); pad('trem', 1, 5.4, 'D4 E4', 38, (0, 50, 80)); n('timp', 3.0, 'D2', 1, 34); n('timp', 4.2, 'D2', 1, 36); n('timp', 5.4, 'D2', 1, 38)
at(85.5, 80)
for j in range(16): n('harp', j * .25, ['D4', 'F#4', 'A4', 'D5'][j % 4] if j < 8 else ['G4', 'B4', 'D5', 'G5'][j % 4], 1, 46 + j * 1.5)
pad('strings', 0, 4.9, 'D3 A3 F#4', 56, (10, 95, 70)); n('violin', 2.4, 'A5', 2.4, 58); swell('violin', 2.4, 5, (20, 90, 20)); n('celesta', 2.5, 'D6 F#6', 2, 56)
# the cane
at(89.25, 96); clock(0, 5.4, ['D3 A3 D4', 'D3 F3 A3'], 54); n('timp', 5.8, 'A2', .4, 36); n('timp', 6.05, 'A2', .4, 42); n('timp', 6.3, 'A2', .4, 50); n('pizz', 7.4, 'D2 D3', .5, 84)
at(94.65, 104)
def march(b0, b1, v):
    b = b0; k = 0
    while b < b1 - .05: n('pizz', b, ['D2 D3', 'A2', 'Bb1 Bb2', 'A2'][k % 4], .5, v); n('bassoon', b, ['D2', 'A2', 'Bb1', 'A2'][k % 4], .5, v - 4); n('harpsi', b + .5, ['F3 A3', 'F3 A3', 'D3 F3', 'E3 C#4'][k % 4], .3, v - 22); b += 1; k += 1
march(0, 10.2, 66); theme('clar', 1, 66, 0, [('D4', .75), ('E4', .25), ('F4', .5), ('A4', .5), ('Bb4', .75), ('A4', .25), ('E4', 1), ('F4', .75), ('G4', .25), ('A4', .5), ('D5', .5), ('C#5', 1.5)]); theme('horn', 6, 66, 0, [('D4', .75), ('E4', .25), ('F4', .5), ('A4', .5), ('D5', 1.9)]); swell('horn', 6, 10.2, (60, 115))
at(100.66, 90); n('timp', 0, 'D2', 1, 112); n('piano', 0, 'D2 Eb2', .5, 92); n('bone', 0, 'D2 Ab2', .4, 84)
for b, s, d in [(1.9, 'A3', .4), (2.3, 'Ab3', .4), (2.7, 'G3', .4), (3.1, 'F3', .4), (3.5, 'E3', 1.2), (5.5, 'D3', .4), (6, 'D2', .7)]: n('bassoon', b, s, d, 66)
for b, s in [(5.5, 'D3 F3'), (6, 'D2 D3')]: n('pizz', b, s, .4, 64)
# the dream
at(106.0, 60); pad('slow', 0, 5, 'D2 A2 F3', 50, (20, 70, 90)); theme('box', .5, 50, 1, TH[:4]); pad('choir', 3.4, 6, 'D4 E4 A4', 58, (0, 105, 70)); pad('choir', 9.4, 4, 'Bb3 E4 G4', 58, (70, 95, 60)); pad('choir', 13.2, 4, 'D4 F4 A4 D5', 60, (60, 105, 20)); pad('bass', 5, 8, 'D1 D2', 52, (10, 80, 30)); pad('trem', 5, 8, 'D5 E5', 34, (0, 60, 20))
for b, s in [(6.3, 'D5 G#5'), (8.2, 'F5 B5'), (10.1, 'E5 Bb5')]: n('celesta', b, s, 2, 62); n('bell', b, s.split()[0], 4, 46); n('harp', b + .05, up(s, -1), 2, 50)
for j in range(12): n('harp', 12.6 + j * .22, ['D3', 'A3', 'D4', 'F4', 'A4', 'D5'][j % 6], 1.4, 44 + j)
# the tower
at(123.25, 76); pad('organ', 0, 8, 'D2 A2 D3', 54, (40, 105)); pad('slow', 0, 4, 'D2 A2 F3', 62, (50, 90)); pad('slow', 4, 4, 'Bb1 F2 D3', 62, (80, 110)); theme('horn', .3, 72, 0, TH[:6]); swell('horn', 0, 8, (60, 115)); 
for j in range(8): n('timp', 4 + j * .5, 'D2', .4, 38 + j * 6)
at(129.55, 72); n('timp', 0, 'D2', 2, 98); n('piano', 0, 'D1 D2', 3, 88); pad('trem', 0, 4.9, 'D4 A4 F5', 52, (110, 40, 30)); theme('violin', .6, 62, 0, [('A4', 1), ('Bb4', .7), ('A4', .5), ('F4', .8), ('E4', 1.6)]); swell('violin', 0, 5, (40, 95, 30))
# running, then the cold
at(133.75, 132); clock(0, 5.9, ['D3 F3 A3', 'D3 Ab3 D4'], 74); clock(0, 5.9, ['D2 F2 A2', 'D2 Ab2 D3'], 72)
for j in range(12): n('timp', j / 2, 'D2', .3, 52 + 3 * j)
at(136.55, 60); pad('violin', 0, 4.6, 'D6 Eb6', 44, (90, 45, 80)); pad('trem', 0, 4.6, 'A5 Bb5', 40, (100, 40, 90)); n('piano', 0, 'D1', 3, 66); n('celesta', .3, 'Eb6', 2, 50); pad('choir', 2, 2.5, 'D3 Eb3 A3', 60, (0, 110)); pad('bass', 2, 2.5, 'D1 Eb1', 70, (10, 120)); n('timp', 1, 'D2', .5, 40); n('timp', 2, 'D2', .5, 46); n('timp', 3, 'D2', .5, 54); n('timp', 3.6, 'D2', .5, 62)
# the coin
at(141.0, 120)
for j in range(13): n('harp', j / 2, ['A4', 'D5'][j % 2], .5, 44 + j * 2); n('pizz', j / 2, 'D4', .3, 36 + j * 2)
pad('trem', 0, 6.4, 'D4 G#4', 40, (20, 100)); at(144.27, 72); n('piano', 0, 'D1 Eb1 D2', 3, 92); n('timp', 0, 'D2', 1.5, 78); n('bell', 0, 'D4', 4, 58)
# one, two, three
at(146.75, 72); pad('bass', 0, 5.2, 'D1', 52, (0, 60, 90))
for s, v in [(148.75, 54), (149.5, 62), (150.3, 72)]: at(s); n('timp', 0, 'D2', .5, v); n('timp', .28, 'D2', .5, v - 14)
at(151.35, 72); hit(122, ch='D3 Ab3 Eb4'); n('bell', 0, 'D3 G#3', 7, 112); n('organ', 0, 'D1 D2 Ab2', 1.8, 84); swell('organ', 0, 2, (120, 30)); n('trem', 0, 'D4 Eb4 A4', 3, 88); swell('trem', 0, 3.4, (120, 40, 0))
at(155.2, 72); pad('slow', 0, 2, 'D2 A2 D3', 50, (0, 80))
# the climb
at(156.5, 120); CL2 = ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']; clock(0, 9, CL2, 64); clock(0, 9, [up(c, 1) for c in CL2], 44, 'harp'); clock(0, 9, [up(c, -1) for c in CL2], 58)
for k in range(5): n('bass', 2 * k, ['D2', 'Bb1', 'G1', 'A1', 'A1'][k], 1.9, 66); n('timp', 2 * k, ['D2', 'D2', 'G2', 'A2', 'A2'][k], .5, 50 + 6 * k)
theme('horn', 1, 68, 0, [('D4', 1.5), ('E4', .5), ('F4', 1), ('A4', 1), ('Bb4', 1.5), ('A4', .5), ('C#5', 2)]); swell('horn', 0, 9, (60, 120)); pad('trem', 5, 4, 'E4 A4 C#5', 60, (10, 115))
at(161.05, 72); n('harp', 0, 'A3', 1, 60); [n('harp', .1 + j * .1, s, 1, 56 + j * 2) for j, s in enumerate('C#4 E4 A4 C#5 E5 A5 C#6 E6 A6'.split())]
at(162.05, 72); pad('strings', 0, 3.4, 'D3 A3 D4 F#4', 74, (110, 80, 40)); n('timp', 0, 'D2', 1, 74); n('bass', 0, 'D2', 2, 74); n('horn', 0, 'D3 A3', 2.6, 66); theme('violin', .5, 66, 0, [('F#5', .8), ('E5', .5), ('D5', 1.6)]); swell('violin', 0, 3.4, (70, 95, 30))
# home
at(164.9, 88)
for k, c in enumerate(['D3|A3 D4 F#4', 'G2|B3 D4 G4', 'A2|C#4 E4 G4', 'D3|A3 D4 F#4']):
    lo, hi = c.split('|'); n('harp', 3 * k, lo, 2, 58); n('harp', 3 * k + 1, hi, 1, 46); n('harp', 3 * k + 2, hi, 1, 44); pad('slow', 3 * k, 3, lo + ' ' + hi, 46, (50, 80, 55))
for b, s, d in [(0, 'F#5', 2), (2, 'A5', 1), (3, 'B5', 2), (5, 'A5', 1), (6, 'E5', 1), (7, 'F#5', 1), (8, 'G5', 1), (9, 'F#5', 1.5), (10.5, 'E5', .5), (11, 'D5', 1.2)]: n('box', b, s, d * 1.3, 62); n('violin', b, up(s, -1), d, 56)
swell('violin', 0, 12.3, (50, 95, 80, 40))
at(173.5, 96)
for b, s in [(0, 'D3'), (.5, 'F#3'), (1, 'A3'), (1.5, 'F#3'), (2, 'D3'), (2.5, 'F#3'), (3, 'A3'), (3.5, 'D4')]: n('pizz', b, s, .4, 58)
at(177.7, 96); n('bassoon', 0, 'D2', .5, 66); n('pizz', 0, 'D2 D3', .4, 66)
# the light
at(178.8, 72)
for b, c, d in [(0, 'D2 A2 F#3 D4', 2.7), (2.7, 'G2 D3 B3', 2.7), (5.4, 'A2 E3 C#4', 2.7), (8.1, 'B1 F#2 D3 B3', 2.7), (10.8, 'G1 D2 B2 G3', 2.8)]: n('slow', b, c, d * 1.03, 62, .02); n('bass', b, c.split()[0], d, 56)
swell('slow', 0, 13.5, (40, 80, 105, 100, 40)); theme('violin', .3, 72, 1, MAJ, .95); theme('cello', .3, 70, 0, MAJ[:11], .95); swell('violin', 0, 13.4, (45, 95, 110, 50)); swell('cello', 0, 13.4, (45, 95, 110, 40)); pad('choir', 6, 7, 'D4 F#4 A4', 52, (0, 95, 20)); [n('harp', j * .45, ['D3', 'A3', 'D4', 'F#4'][j % 4] if j < 6 else ['G3', 'B3', 'D4', 'G4'][j % 4] if j < 12 else ['A3', 'C#4', 'E4', 'A4'][j % 4] if j < 18 else ['B2', 'F#3', 'B3', 'D4'][j % 4] if j < 24 else ['G2', 'D3', 'G3', 'B3'][j % 4], 1, 48) for j in range(29)]
# gold
at(190.0, 66); pad('bass', 1.6, 6, 'D1 D2', 60, (0, 80, 60)); pad('trem', 1.8, 6, 'D3 Eb3', 44, (0, 60, 70)); theme('cello', 2.2, 66, -1, [('A4', 1.5), ('G#4', .5), ('F4', 1), ('D4', 1), ('C#4', 1.6)]); swell('cello', 2, 8, (40, 95, 50))
for i in range(6): at(193.35 + i * .19); n('bell', 0, ['D5', 'F5', 'G#5', 'A5', 'C#6', 'D6'][i], 1.4, 40); n('timp', 0, 'D2', .3, 44 + 4 * i)
at(196.4, 66); pad('slow', 0, 5.4, 'D2 Ab2 D3 F3', 58, (20, 80, 115)); pad('bone', 2.2, 3.3, 'D2 Ab2', 62, (0, 115)); pad('choir', 2.6, 3, 'D3 Eb3 A3', 64, (0, 120)); pad('organ', 1, 4.6, 'D1 D2', 56, (0, 110)); [n('timp', 3.2 + j * .25, 'D2', .3, 40 + 7 * j) for j in range(9)]
at(201.5, 66); hit(114, ch='D3 Ab3 Eb4'); n('choir', 0, 'D3 Ab3 Eb4', 3.4, 96); swell('choir', 0, 4, (120, 60, 0)); n('trem', 0, 'D5 Eb5', 3.4, 70); swell('trem', 0, 4, (110, 40, 0)); n('box', 1.6, 'D6', 2, 48); n('box', 2.6, 'Ab5', 2, 46)
# the next bottle, and a circus going slightly wrong
at(205.75, 72); n('box', .3, 'D5', 1.5, 54); n('box', 1, 'F5', 1.5, 52); n('box', 1.8, 'A5', 1.5, 52); pad('viola', 0, 6.4, 'D4 A4', 44, (0, 70, 100)); pad('trem', 2.6, 3.9, 'D4 G#4', 44, (0, 110)); [n('timp', 4.5 + j * .2, 'A2', .2, 34 + j * 6) for j in range(10)]
at(211.25, 170); waltz(0, 15.9, ['D2|F3 A3', 'D2|F3 Ab3', 'G2|Bb3 D4', 'A2|C#4 G4'], 68, True)
for b, s, d in [(0, 'A4', 1), (1, 'Bb4', 1), (2, 'A4', 1), (3, 'Ab4', 1), (4, 'F4', 1), (5, 'D4', 1), (6, 'G4', 1), (7, 'Bb4', 1), (8, 'D5', 1), (9, 'C#5', 2), (11, 'A4', 1), (12, 'F4', 1), (13, 'Ab4', 1), (14, 'D5', 2)]: n('accord', b, s + ' ' + up(s, 1), d * .95, 66); n('clar', b, up(s, 1), d * .85, 62); n('box', b, up(s, 1), d, 50)
at(217.95, 72); hit(108); n('bell', 0, 'D4', 5, 84); n('choir', 0, 'D4 F4 A4 D5', 3.3, 88); swell('choir', 0, 3.6, (120, 80, 30)); [n('harp', -.5 + j * .07, s, 2, 50 + j * 3) for j, s in enumerate('D3 A3 D4 F4 A4 D5 F5 A5'.split())]
# end card
at(221.0, 72)
for i, s, v in [('slow', 'D2 A2 D3 F3 A3 D4', 84), ('choir', 'D4 F4 A4', 70), ('bass', 'D1 D2', 84), ('organ', 'D2 A2 D3', 58), ('bell', 'D4', 66)]: n(i, 0, s, 6.4, v, .004); swell(i, 0, 7, (95, 90, 55, 0)) if i != 'bell' else None
for b, s in [(1, 'D5'), (2, 'E5'), (2.6, 'F5'), (3.4, 'A5'), (4.6, 'D6')]: n('box', b, s, 3, 56)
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
    tr += var(4000) + b'\xff\x2f\0'; f = f'{OUT}/{i}.mid'; open(f, 'wb').write(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 500) + b'MTrk' + struct.pack('>I', len(tr)) + tr)
    r = subprocess.run(['fluidsynth', '-ni', '-q', '-R', '0', '-C', '0', '-g', '.5', '-r', '48000', '-F', f'{OUT}/{i}.wav', SF, f], capture_output=True, text=True); return i, r.returncode, len(EV[i]), r.stderr[-200:]
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(midi, [i for i in PROG if EV[i]]): print(*r)
