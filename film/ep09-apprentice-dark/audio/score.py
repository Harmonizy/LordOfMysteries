"""Score of the Apprentice film, dark side. score.py OUT_DIR. The same tune as the good side, but it never gets to its last note: he has always left before the end. The three knocks open the film as a joke and close it as a question."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
FINN = [('D5', .5), ('D5', .5), ('D5', 1), ('G5', 1), ('F#5', .5), ('E5', .5), ('D5', 1), ('B4', 1), ('C5', .5), ('D5', .5), ('E5', 1), ('D5', 2)]
SHY = [('D5', .5), ('D5', .5), ('D5', 1), ('G5', 1), ('F#5', .5), ('E5', .5), ('D5', 2)]
LOST = [('D5', .5), ('D5', .5), ('D5', 1), ('Bb5', 1.5), ('A5', .5), ('F5', 1), ('D5', 2)]
HOME = [('D5', .5), ('D5', .5), ('D5', 1), ('G5', 1), ('A5', .5), ('B5', 1.5), ('A5', .5), ('G5', .5), ('E5', 1), ('G5', 3)]
G = ['G2 B2 D3', 'C3 E3 G3', 'D3 F#3 A3', 'G2 B2 D3']; EM = ['E3 G3 B3', 'C3 E3 G3', 'A2 C3 E3', 'D3 F#3 A3']; DM = ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']
W = ['G2|B3 D4', 'D3|F#4 A4', 'G2|B3 D4', 'C3|E4 G4']
def walk(b0, b1, ch=G, v=54, i='bassoon'):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n(i, b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
def slam(s, v=96, ch='D3 F3 A3'): at(s, 72); hit(v, ch=ch)
def tw(s, q, v=62): at(s, 72); n('celesta', 0, q, 1.4, v)
def knocks(ts, q='D5', v=70, i='box'):
    for s in ts: at(s, 72); n(i, 0, q, .5, v)
def heart(s, k, g=.8, v=52): at(s, 60); [n('timp', b * g, 'D2', .4, v) for b in range(k)]
def gliss(s, qs, v=64): at(s, 72); [n('harp', j * .05, q, 1.6, v) for j, q in enumerate(qs.split())]
UPG = 'G3 B3 D4 G4 B4 D5 G5 B5'
CUTOFF = [('D5', .5), ('D5', .5), ('D5', 1), ('G5', 1), ('F#5', .5), ('E5', .5)]
def out(s, v=60): at(s, 72); [n('harp', j * .05, q, 1.2, v - j) for j, q in enumerate('G5 D5 Bb4 G4 D4'.split())]
# who broke the plate
slam(.35, 70, 'D3 F3 Ab3'); at(1.6, 60); [n('pizz', b * .6, q, .3, 62) for b, q in enumerate(('D3', 'F3', 'A3', 'D3'))]; at(4.0, 60); n('bassoon', 0, 'D3', .5, 72); n('bassoon', .6, 'A2', .9, 70); out(5.0, 58)
at(6.8, 116); walk(0, 4, G, 56); theme('clar', 0, 62, 0, CUTOFF, .85); out(9.1, 66); at(9.6, 72); [n('bassoon', i * .25, q, .22, 74) for i, q in enumerate(('D3', 'C3', 'B2'))]
# one second, remembered
at(11.7, 56); pad('slow', 0, 9.4, 'G2 D3 Bb3', 46, (20, 86, 30)); pad('choir', 2, 7, 'D4 A4', 38, (10, 80, 20)); theme('box', .4, 54, 0, LOST[:5], .8); at(18.0, 60); n('timp', 0, 'D2', .5, 58); n('timp', 1.2, 'D2', .5, 48); n('timp', 2.4, 'D2', .5, 40)
# the card turns over
slam(21.8, 84, 'G3 B3 D4'); at(22.7, 60); pad('choir', 0, 1.6, 'G3 D4 B4', 46, (30, 80, 60)); slam(24.7, 92, 'D3 F3 Ab3'); at(24.8, 60); pad('choir', 0, 2.2, 'D3 Ab3 D4', 50, (60, 84, 20)); n('bell', 0, 'D4', 3, 60)
# a pie, a ginger beer, a bill
at(27.1, 122); walk(0, 17, G, 56); theme('accord', 0, 60, 0, FINN, .95); [tw(s, q, 60) for s, q in ((29.5, 'D5'), (31.1, 'G5'), (33.0, 'B5'))]; at(36.2, 60); pad('trem', 0, 1.1, 'D4 Eb4', 44, (10, 112)); out(37.3, 68)
at(39.5, 104); clock(0, 7, DM, 52); theme('bassoon', 0, 66, -1, LOST[:5], .8); slam(41.1, 74, 'D3 F3 Ab3'); at(42.3, 72); [n('bassoon', i * .38, q, .34, 78) for i, q in enumerate(('D3', 'C#3', 'C3', 'B2'))]
# only one goes through
at(44.7, 108); clock(0, 10, G, 52); theme('clar', 0, 56, 0, CUTOFF, .9); gliss(46.1, UPG, 54); at(50.0, 84); clock(0, 5, DM, 48); theme('cello', 0, 60, -1, LOST[:5], .8); at(52.2, 72); n('bassoon', 0, 'D2', .8, 80); n('timp', 0, 'D2', .6, 60)
# a habit: the same four bars, the same exit
at(54.3, 132); walk(0, 20, G, 58); [theme('clar', b, 62, 0, CUTOFF[:4], .8) for b in (0, 6, 12)]; out(56.4, 62); out(58.6, 64); out(61.9, 68)
at(63.8, 100); pad('slow', 0, 4, 'E2 B2 G3', 44, (20, 80, 60)); theme('box', .2, 54, 0, CUTOFF, .85); at(66.6, 150); walk(0, 6, G, 60); [n('pizz', b * .5, q, .2, 64) for b, q in enumerate(('G4', 'A4', 'B4', 'C5', 'D5', 'E5', 'F#5', 'G5'))]
# the cage
at(69.5, 112); walk(0, 7.6, G, 54); theme('clar', 0, 58, 0, SHY, .9); slam(73.65, 96, 'E3 G3 Bb3'); at(74.3, 60); pad('trem', 0, 3.8, 'E4 F4', 40, (30, 100)); at(77.9, 150); [n('pizz', b * .5, q, .2, 66) for b, q in enumerate(('E4', 'F4', 'G4', 'A4', 'Bb4', 'C5'))]; out(79.6, 62)
# what he opens stays open
at(80.8, 72); [n('celesta', i * .28, q, .9, 52) for i, q in enumerate(('D6', 'B5', 'G5', 'D5', 'B4', 'G4'))]; at(83.3, 84); clock(0, 6.4, EM, 50); pad('bass', 0, 6.4, 'E1', 44, (20, 80, 40)); n('bell', .1, 'E4', 3, 54); slam(87.6, 66, 'E3 G3 Bb3')
# hide and seek, again
at(89.4, 138); waltz(0, 19, W, 56); theme('accord', 0, 60, 0, FINN, 1.05); theme('violin', 6, 54, 0, SHY, 1.05)
at(98.0, 126); clock(0, 5, G, 56, 'harp'); [n('pizz', b * .32, ['D4', 'E4', 'F#4', 'G4', 'A4', 'B4', 'C5', 'D5'][b % 8], .25, 62) for b in range(12)]; at(100.6, 72); n('bassoon', 0, 'D3', .5, 76); n('bassoon', .55, 'D3', .7, 72); out(102.1, 66)
# she waits
at(103.6, 58); pad('slow', 0, 8.6, 'C3 G3 E4', 44, (20, 78, 40)); theme('box', .4, 50, 0, SHY, 1.05); at(106.5, 60); [n('harpsi', b, 'G4' if b % 2 else 'D4', .2, 46) for b in range(4)]; at(110.6, 60); theme('celesta', 0, 46, 0, SHY[:4], .8)
# the lion goes for a walk
at(113.0, 60); [n('bassoon', i * 1.1, 'D2', .8, 70) for i in range(1)]; slam(114.2, 60, 'D3 F3 A3'); at(114.6, 104); walk(0, 6, G, 58, 'cello'); theme('bassoon', 0, 74, -1, FINN[:8], .7); at(117.95, 168); clock(0, 9, DM, 70); theme('strings', 0, 72, 0, LOST, .8); [n('timp', b, 'D2', .3, 62) for b in range(8)]; slam(121.95, 86, 'D3 F3 Ab3'); at(122.95, 176); [n('pizz', b * .5, q, .2, 72) for b, q in enumerate(('D5', 'C5', 'Bb4', 'A4', 'G4', 'F4', 'E4', 'D4', 'C4', 'Bb3', 'A3'))]; at(124.9, 72); n('bassoon', 0, 'D2', .6, 76)
# five o'clock
at(125.8, 60); [n('bell', i * .62, 'G4', 1.4, 56) for i in range(3)]; slam(127.15, 58, 'E3 G3 Bb3'); at(127.4, 132); clock(0, 5, EM, 58); gliss(129.0, UPG, 58); at(130.9, 72); pad('strings', 0, 3.4, 'G3 B3 D4', 50, (40, 96, 40)); theme('violin', 0, 62, 0, SHY, .8)
at(134.2, 54); pad('bass', 0, 4.0, 'D1', 56, (20, 100, 60)); pad('trem', 0, 3.8, 'D3 Eb3', 44, (0, 110, 40)); slam(136.35, 62, 'D3 F3 Ab3')
# a plan, or an exit
heart(138.6, 6, .9, 56); at(138.6, 56); pad('trem', 0, 5.0, 'D3 Ab3', 40, (30, 60, 60)); theme('cello', 2.2, 58, -1, LOST[:5], .8); at(143.8, 60); pad('violin', 0, 4.0, 'D6', 34, (0, 96, 50)); at(146.2, 60); n('harp', 0, 'G3', 1, 52); n('harp', .6, 'Bb3', 1, 52); n('harp', 1.2, 'D4', 1, 54)
at(148.1, 52); pad('slow', 0, 4.9, 'D2 A2 F3', 50, (30, 90, 40)); pad('choir', 0, 4.9, 'D4 F4 A4', 44, (10, 96, 10)); theme('violin', .3, 60, 0, LOST, .72); at(151.5, 72); [n('celesta', i * .22, q, .9, 50) for i, q in enumerate(('A5', 'F5', 'D5', 'Bb4', 'A4'))]
# I do not know
at(153.8, 66); clock(0, 9.5, DM, 42); pad('bass', 0, 10, 'D1', 44, (20, 80, 60)); theme('clar', 3.8, 44, 0, CUTOFF[:4], .8); at(162.2, 60); n('bassoon', 0, 'D3', .5, 62); n('bassoon', .55, 'C#3', .8, 60)
at(163.6, 60); pad('violin', 0, 2.8, 'D6', 30, (0, 80, 0)); knocks((166.45, 166.8, 167.15), 'D4', 72, 'cello'); knocks((167.75, 168.0, 168.25), 'D3', 62, 'pizz')
# one sandwich
at(168.8, 60); pad('slow', 0, 4.0, 'D3 F3 A3', 46, (30, 80, 60)); at(172.7, 88); [n('timp', b, 'G2' if b % 2 == 0 else 'D2', .3, 52) for b in range(6)]; theme('horn', 0, 66, 0, SHY, .8)
at(177.1, 80); [n('pizz', b * .5, q, .2, 58) for b, q in enumerate(('D4', 'Eb4', 'D4'))]; slam(179.2, 110, 'D3 F3 Ab3'); at(179.5, 176); clock(0, 7, DM, 74); [n('timp', b * .5, 'D2', .2, 70) for b in range(12)]; theme('strings', 0, 76, 0, LOST[:5], .7)
# out
at(182.1, 60); pad('strings', 0, 4.6, 'G3 Bb3 D4', 50, (60, 90, 40)); theme('horn', .6, 58, 0, SHY, .8); at(187.55, 72); n('bassoon', 0, 'D2', .7, 82); n('bassoon', .75, 'D3', .4, 60)
at(189.2, 54); pad('slow', 0, 5.6, 'C3 G3 Eb4', 46, (20, 86, 40)); theme('box', .3, 52, 0, LOST, .85)
# somebody left a door open
at(195.4, 96); clock(0, 8, EM, 48); theme('harpsi', 0, 50, 0, LOST[:5], .9); at(200.6, 60); pad('trem', 0, 2.2, 'E4 F4', 48, (20, 118)); slam(202.75, 62, 'E3 G3 Bb3'); at(203.2, 72); [n('celesta', i * .22, q, .9, 50) for i, q in enumerate(('D6', 'B5', 'G5', 'E5', 'Bb4'))]
# a room without a door
at(206.1, 50); pad('choir', 0, 10, 'D3 A3 E4', 44, (10, 90, 10)); pad('bass', 0, 10, 'D1', 46, (30, 80, 30)); theme('box', .5, 48, 0, LOST, 1.05); at(213.6, 54); theme('violin', 0, 48, 0, LOST[3:], .9); at(216.9, 60); n('bell', 0, 'D4', 2, 46)
# the sum
at(218.8, 116); clock(0, 10, G, 52); theme('clar', 1, 58, 0, FINN[:8], .9); [tw(s, q, 60) for s, q in ((221.5, 'G5'), (222.8, 'B5'))]; at(224.4, 96); clock(0, 9, EM, 48); [out(224.8 + i * .75, 48) for i in range(4)]; [(at(s, 72), n('bassoon', 0, q, .7, 78), n('timp', 0, 'D2', .5, 54)) for s, q in ((226.0, 'Bb2'), (228.2, 'A2'))]; at(230.2, 66); pad('strings', 0, 4.4, 'G3 B3 D4', 52, (30, 104, 50)); theme('violin', 0, 60, 0, HOME[:7], .85); slam(233.15, 56, 'G3 B3 D4')
# the next bottle, the next stage
at(235.2, 120); [n('harpsi', b * .5, ['G4', 'D4', 'Bb4', 'D4', 'A4', 'D4'][b % 6], .3, 58) for b in range(14)]; at(237.9, 60); pad('trem', 0, 1.4, 'D4 Eb4', 46, (10, 118)); slam(239.5, 92, 'G3 Bb3 D4'); n('bell', 0, 'G4', 3, 60); at(242.1, 150); waltz(0, 11, ['G2|Bb3 D4', 'D3|F#4 C5', 'G2|Bb3 D4', 'Eb3|G4 Bb4'], 60, True); slam(243.75, 86, 'G3 Bb3 D4'); [tw(243.9 + i * .1, q, 56) for i, q in enumerate(('G5', 'Bb5', 'D6', 'F#6', 'G6'))]
# a real door
at(247.4, 58); pad('slow', 0, 7.2, 'C3 G3 E4', 44, (20, 84, 40)); theme('box', .4, 50, 0, SHY, .95); at(252.6, 60); pad('violin', 0, 2.5, 'G5', 32, (0, 80, 10))
knocks((255.25, 255.65, 256.05), 'D5', 72, 'box'); at(256.8, 56); pad('slow', 0, 5, 'G2 D3 Bb3', 46, (10, 80, 10)); theme('violin', .8, 48, 0, [('G5', 1), ('F#5', .5), ('E5', .5), ('D5', 2)], .9)
# end card: the tune, one note short
at(262.7, 60); pad('slow', 0, 5.6, 'E2 B2 G3', 46, (20, 74, 50)); theme('box', .5, 54, 0, CUTOFF, .95); at(265.45, 72); n('timp', 0, 'D2', .6, 56); at(268.4, 72); hit(76, ch='D3 F3 A3')
for i, s, v in [('slow', 'D2 A2 D3 F3 A3', 72), ('choir', 'D4 F4 A4', 56), ('bass', 'D1 D2', 72), ('bell', 'D4', 66)]:
    n(i, 0, s, 3.3, v, .004)
    if i != 'bell': swell(i, 0, 3.4, (95, 75, 0))
render(sys.argv[1])
