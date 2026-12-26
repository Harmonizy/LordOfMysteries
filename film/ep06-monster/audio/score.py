"""Score of the Monster film, good side. score.py OUT_DIR. Nyx's tune keeps starting one beat early (she knows before the bar does): crooked in E minor, whole in G major once somebody believes her."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
NYX = [('B4', .5), ('E5', 1), ('D#5', .5), ('E5', 1), ('B4', .5), ('G4', 1.5), ('F#4', .5), ('C5', 1.5), ('B4', 2)]
WARM = [('B4', .5), ('E5', 1), ('D5', .5), ('E5', 1), ('B4', .5), ('G4', 1.5), ('A4', .5), ('C5', 1.5), ('B4', 1), ('D5', 1.5), ('G5', 2.5)]
EM = ['E3 G3 B3', 'E3 G3 B3', 'A2 C3 E3', 'B2 D#3 F#3']; BAD = ['E3 G3 Bb3', 'F3 A3 C4', 'E3 G3 Bb3', 'Eb3 F#3 A3']; GM = ['G2 B2 D3', 'E3 G3 B3', 'C3 E3 G3', 'D3 F#3 A3']
def walk(b0, b1, ch=EM, v=54, i='bassoon'):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n(i, b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
def slam(s, v=96, ch='E3 Bb3 F4'): at(s, 72); hit(v, ch=ch)
def tw(s, q, v=62): at(s, 72); n('celesta', 0, q, 1.4, v)
# hook: thanks and dodges
at(.15, 112); walk(0, 5.6); theme('clar', 0, 68, 0, NYX[:6]); tw(1.95, 'E6 B6'); at(3.55, 72); n('harp', 0, 'E5 G5 B5', .3, 60); slam(4.4, 74)
at(5.0, 112); walk(0, 3.6); theme('clar', 0, 62, 0, NYX[:5]); at(7.0, 72); n('bassoon', 0, 'E2', .4, 78); n('bassoon', .4, 'Eb2', .9, 78)
at(8.3, 84); pad('strings', 0, 6, 'E3 B3 G4', 46, (20, 90, 60)); theme('violin', .5, 62, 0, NYX, .9); clock(0, 5.5, EM, 40)
slam(12.5, 88, 'E3 B3 E4'); n('bell', 0, 'E4', 4, 76); at(12.6, 72); [n('harp', j * .08, s, 2, 62) for j, s in enumerate('E3 B3 E4 G4 B4 E5 G5 B5'.split())]
# the potion
at(15.7, 72); pad('slow', 0, 14, 'E2 B2 G3', 44, (20, 80, 50)); [n('harp', b * .5, ['E4', 'B4', 'F#5', 'G5', 'B5', 'G5'][b % 6], 1, 46) for b in range(26)]; theme('box', 1, 56, 0, NYX, 1.1)
tw(21.1, 'G5 B5'); tw(22.6, 'A5 C6'); tw(24.0, 'B5 E6', 68); tw(25.1, 'G6 B6 E7', 56)
at(27.3, 126); waltz(0, 3, ['G2|B3 D4'], 62); at(27.3, 72); n('celesta', 0, 'D6 G6', 1, 66); at(28.8, 72); n('bassoon', 0, 'Bb2', .4, 78); n('bassoon', .5, 'A2', .4, 74); n('bassoon', 1, 'E2', 1, 78); [(at(28.85 + i * .22, 72), n('pizz', 0, q, .3, 76)) for i, q in enumerate(('E4', 'A4', 'D5'))]
# two powers and the holes
at(31.2, 63); pad('choir', 0, 4.6, 'E3 B3 F#4', 50, (15, 90, 50)); pad('trem', 0, 4.6, 'E4 F#4', 36, (0, 80, 60)); theme('celesta', .4, 52, 1, NYX[:5]); at(35.6, 104); clock(0, 7, EM, 52); tw(35.65, 'E5 B5'); tw(37.2, 'F#5 C6'); at(39.7, 104); clock(0, 4.2, BAD, 56, 'harp'); n('bassoon', 1, 'E2', .5, 66); n('bassoon', 2, 'Eb2', .5, 66); n('bassoon', 3, 'D2', 1, 66)
# office, then the vision
at(42.3, 116); walk(0, 5.4, v=52); at(45.2, 58); pad('trem', 0, 1.3, 'E4 F4', 60, (10, 120)); slam(46.55, 84); at(46.6, 58); pad('choir', 0, 5, 'E3 Bb3 F4', 58, (90, 40, 90)); pad('bass', 0, 6.8, 'E1', 54, (90, 60, 110)); clock(0, 7, BAD, 42, 'harp')
slam(49.25, 78); slam(50.25, 66, 'E3 G3 Bb3'); at(50.4, 60); theme('box', 0, 54, 0, [('E5', .7), ('D#5', .7), ('B4', 1.4)]); at(51.6, 72); n('bell', 0, 'E4', 4, 80)
at(54.4, 60); pad('slow', 0, 5.4, 'E2 B2 G3', 44, (30, 70, 40)); [n('timp', b, 'E2', .4, 52) for b in range(5)]; at(56.2, 72); n('celesta', 0, 'E6', .5, 60); n('celesta', .6, 'B5', 1.4, 60)
at(60.0, 116); walk(0, 4); slam(62.1, 90, 'E3 G3 B3'); at(62.9, 72); n('bassoon', 0, 'A2', .4, 70); n('bassoon', .5, 'G2', .4, 68); n('bassoon', 1, 'E2', .9, 72)
at(64.4, 58); pad('slow', 0, 4.6, 'E2 B2 G3', 50, (20, 90, 30)); theme('violin', .3, 66, 0, [('B4', 1), ('G4', 1), ('F#4', .8), ('E4', 1.6)]); swell('violin', .3, 4.5, (50, 105, 30))
# the board: thinking
at(69.2, 118); clock(0, 13, EM, 56); theme('clar', .5, 60, -1, NYX, 1.05); [tw(s, q, 58) for s, q in ((70.6, 'E5'), (72.4, 'G5'), (72.7, 'B5'), (73.3, 'E6'), (74.6, 'G5 B5 E6'))]; at(71.5, 72); n('bassoon', 0, 'Eb2', .6, 70)
at(75.8, 100); walk(0, 10.6, GM, 50, 'bassoon'); theme('clar', 0, 64, 0, WARM[:9], 1); tw(79.4, 'G5 D6'); at(80.2, 60); pad('trem', 0, 2, 'E4 F4', 40, (0, 100))
# running, listening to the body
at(82.4, 138); clock(0, 11, EM, 64); [n('timp', b, 'E2' if b % 4 == 0 else 'B2', .3, 58) for b in range(0, 11, 2)]; pad('strings', 0, 8, 'E3 B3 E4 G4', 62, (70, 112, 80)); theme('horn', 0, 74, 0, NYX, .95); at(86.0, 72); [n('harp', i * .06, q, .3, 66) for i, q in enumerate('B5 G5 E5 B4 G4 E4'.split())]; at(86.35, 72); n('pizz', 0, 'E3 B3', .4, 88)
at(87.3, 60); pad('violin', 0, .8, 'E6', 40, (20, 80)); at(88.1, 92); pad('trem', 0, 2.6, 'E3 Bb3', 58, (60, 120, 20)); n('timp', 0, 'E2', 2, 80); at(91.0, 60); n('celesta', 0, 'E6', 2, 50)
at(91.6, 60); pad('choir', 0, 3, 'E3 B3 F#4 G4', 48, (10, 90, 60)); [n('timp', b * .9, 'E2', .4, 48) for b in range(4)]; at(93.1, 72); n('celesta', 0, 'B5 E6 G6', 2, 58)
at(94.7, 72); n('horn', 0, 'E3 B3', 3, 66); pad('slow', 0, 4, 'E2 B2 E3', 50, (30, 90, 60)); n('bell', 0, 'E4', 4, 62)
# the kitchen and what waits under it
at(98.3, 112); waltz(0, 6, ['G2|B3 D4', 'C3|E4 G4'], 56); theme('accord', 0, 56, 0, WARM[:6], .8); at(101.8, 76); pad('bass', 0, 5.2, 'E1', 60, (30, 120)); pad('trem', 0, 5.2, 'E3 F3', 50, (10, 120)); [n('timp', b * .5, 'E2', .3, 48 + 4 * b) for b in range(10)]
at(106.0, 126); walk(0, 4.3, v=58); at(108.2, 72); [n('clar', i * .22, q, .16, 72) for i, q in enumerate(('E5', 'D5', 'C5', 'B4'))]; n('bassoon', 0, 'E2', .3, 76); n('bassoon', .5, 'E2', .3, 76)
at(109.4, 126); walk(0, 4.6, GM, 54); at(111.6, 72); hit(66, ch='E3 G3 Bb3'); [n('bassoon', i * .5, q, .4, 76) for i, q in enumerate(('Bb2', 'A2', 'E2'))]
# too deep
at(114.0, 54); pad('bass', 0, 3.8, 'E1', 56, (10, 110)); pad('choir', .8, 3, 'E3 F3 Bb3', 50, (0, 110)); theme('box', .2, 46, 0, NYX[:5], 1.1)
at(118.2, 52); pad('bass', 0, 6.8, 'E1', 64, (80, 60, 120)); clock(0, 5.6, BAD, 38, 'harp'); [(at(119.7 + i * .28, 72), n('celesta', 0, q, 1.4, 40 + 2 * i)) for i, q in enumerate(('E6', 'F6', 'Bb5', 'A5', 'Eb6', 'E6', 'F6', 'Bb6'))]; slam(122.8, 106, 'E3 Bb3 F4'); at(122.8, 60); pad('organ', 0, 3.1, 'E2 Bb2 F3', 74, (110, 90, 120)); pad('choir', 0, 3.1, 'E4 F4 Bb4 B4', 74, (110, 80, 122)); pad('trem', 0, 3.1, 'E5 F5', 54, (90, 120))
at(126.1, 60); pad('violin', 0, 2.4, 'B5', 34, (0, 60, 30)); [n('timp', b * .8, 'E2', .3, 50) for b in range(4)]; at(128.9, 72); n('celesta', 0, 'E6', .5, 62); n('celesta', .55, 'B5', .5, 62); n('celesta', 1.1, 'E6', 1, 62)
# the idea; the telegram; the money
at(131.5, 80); pad('strings', 0, 5.6, 'E3 B3 G4', 48, (20, 80, 110)); theme('clar', 0, 58, 0, NYX[:4]); at(134.0, 72); [n('harp', j * .07, s, 1.4, 62) for j, s in enumerate('G4 B4 D5 G5 B5 D6'.split())]; n('celesta', .45, 'G6 D7', 1.6, 62)
at(135.9, 132); clock(0, 15, GM, 60); [n('bassoon', b, ['G2', 'E2', 'C2', 'D2'][b // 2 % 4], .4, 62) for b in range(0, 15, 2)]; theme('clar', 1, 66, 0, WARM, 1); slam(141.85, 74, 'G3 B3 D4')
at(143.3, 126); waltz(0, 9.4, ['G2|B3 D4', 'C3|E4 G4', 'D3|F#4 A4', 'G2|B3 D4'], 58); theme('box', 0, 60, 0, WARM[:9], .9); tw(143.4, 'G5 D6'); tw(146.8, 'B5 G6')
at(148.5, 168); clock(0, 7.4, GM, 70); [n('timp', b, 'G2', .3, 66) for b in range(8)]; theme('horn', 0, 74, 0, WARM[:6], .8); theme('clar', 0, 74, 1, WARM[:6], .8); at(151.2, 126); walk(0, 3, GM, 58); at(152.6, 72); [n('harp', i * .05, q, .3, 66) for i, q in enumerate('D6 B5 G5 D5 B4 G4'.split())]; at(153.2, 92); theme('accord', 0, 56, 0, WARM[:4], .8)
# one missing
[(at(155.9 + i * .5, 72), n('pizz', 0, q, .3, 82), n('celesta', 0, up(q, 1), .6, 56)) for i, q in enumerate(('G4', 'B4', 'D5'))]; at(157.5, 60); pad('trem', 0, 1.5, 'E4 F4', 62, (50, 120)); slam(157.5, 78)
at(159.0, 144); clock(0, 7, BAD, 64); [n('timp', b, 'E2', .3, 64) for b in range(7)]; pad('strings', 0, 7, 'E3 Bb3 E4', 58, (60, 115)); at(161.0, 60); n('box', 0, 'E5', .6, 56); n('box', .4, 'D#5', 1, 56)
at(162.0, 150); clock(0, 9, BAD, 68); [n('timp', b, 'E2' if b % 3 == 0 else 'Bb2', .3, 66) for b in range(9)]; pad('strings', 0, 8.6, 'E3 G3 Bb3 E4', 66, (90, 120, 60)); theme('horn', 0, 78, 0, NYX[:7], .9)
# fear shows the way: cold on the left, warm on the right
at(165.7, 58); pad('bass', 0, 3.8, 'E1', 50, (60, 100, 30)); [n('timp', b * .62, 'E2', .3, 56) for b in range(7)]; pad('trem', 2.4, 1.5, 'E4 F4 Bb4', 58, (10, 122, 20)); at(169.7, 63); pad('slow', 0, 3, 'G2 D3 B3 G4', 58, (20, 105, 80)); theme('violin', .1, 66, 0, WARM[:4], .8); tw(169.8, 'G5 B5 D6')
at(172.6, 150); clock(0, 7.6, EM, 68); [n('timp', b, 'E2', .3, 68) for b in range(8)]; pad('strings', 0, 7.6, 'E3 B3 E4 G4', 68, (80, 120)); theme('horn', 0, 80, 0, NYX[:6], .9)
at(176.75, 60); n('bell', 0, 'E4', 3, 84); n('timp', 0, 'E2', 1, 70); slam(177.95, 122, 'E3 Bb3 E4'); at(177.95, 60); pad('trem', 0, 2.6, 'E3 F3', 60, (122, 30)); n('organ', 0, 'E1 E2 B2', 2.4, 84)
# under the umbrella: near silence, one bell of a tune
at(181.5, 56); pad('violin', 0, 4, 'B5', 32, (0, 60, 40)); theme('box', 1.8, 50, 0, [('B4', .5), ('E5', 1), ('D5', .8)])
at(185.8, 56); pad('slow', 0, 7, 'E2 B2 G3', 46, (20, 80, 50)); [tw(s, q, 54) for s, q in ((186.0, 'E5'), (188.0, 'D#5'), (189.1, 'B4'))]; theme('cello', 1, 62, -1, NYX[:6], 1.1)
at(193.7, 63); pad('strings', 0, 4.2, 'G2 D3 B3 G4', 62, (20, 110, 80)); theme('horn', .4, 66, 0, [('D4', 1), ('G4', 1), ('B4', 2)]); [n('harp', j * .1 + .3, s, 2, 58) for j, s in enumerate('G3 D4 G4 B4 D5 G5'.split())]
at(201.6, 72); n('pizz', 0, 'D4', .3, 74); n('pizz', .35, 'G4', .3, 74); n('bassoon', .7, 'G2', .6, 76); at(202.7, 116); walk(0, 1.8, GM, 54)
# not afraid; the first time someone believed
at(204.0, 60); pad('slow', 0, 7.8, 'E2 B2 G3 D4', 46, (20, 80, 90)); theme('box', .5, 52, 0, WARM[:5], 1); at(207.8, 60)
for b, c, d in [(0, 'G2 D3 B3 G4', 2), (2, 'C2 G2 E3 G4', 2.2)]: n('slow', b, c, d, 64, .02); n('bass', b, c.split()[0], d, 56)
swell('slow', 0, 4.2, (50, 112, 50)); theme('violin', .1, 74, 0, WARM[:7], .72); swell('violin', 0, 4.2, (60, 114, 60))
# the scales
at(212.0, 118); clock(0, 22, GM, 56); theme('clar', 1, 60, 0, WARM, 1); [tw(s, q, 62) for s, q in ((214.55, 'G5'), (215.5, 'B5'), (216.75, 'D6 G6'))]; [(at(s, 72), n('bassoon', 0, q, .5, 78)) for s, q in ((219.0, 'Bb2'), (219.95, 'A2'), (221.25, 'E2'))]
at(223.3, 104); walk(0, 7.4, EM, 54); theme('clar', 0, 66, 0, NYX, .9); at(225.6, 60); pad('trem', 0, 1.6, 'E4 F4', 50, (60, 110, 0)); at(227.0, 72); n('celesta', 0, 'E6 B6', 1.4, 64)
# the next bottle: cogs
at(227.7, 120); [n('harpsi', b * .5, ['E4', 'B3', 'G4', 'B3', 'F#4', 'B3'][b % 6], .3, 60) for b in range(47)]; clock(0, 23.5, EM, 50); theme('horn', 4, 58, 0, NYX, 1.2); pad('choir', 10, 13, 'E3 B3 E4', 50, (10, 100, 60)); slam(237.2, 84, 'E3 B3 E4'); n('bell', 0, 'E4', 4, 72)
# red moon, a fire, and she only watches
at(240.1, 58); theme('box', 0, 50, 0, WARM[:4], .9); at(241.9, 60); pad('trem', 0, 1.6, 'E4 F4', 54, (10, 120)); at(243.5, 52); pad('bass', 0, 5, 'E1', 64, (70, 110)); pad('choir', 0, 5, 'E3 Bb3 F4', 58, (30, 115)); theme('clar', .3, 60, -1, [('B4', .5), ('E5', 1), ('Eb5', .5), ('E5', 1), ('Bb4', 1.4)], .9)
at(249.2, 72); hit(96, ch='E3 B3 G4')
for i, s, v in [('slow', 'E2 B2 E3 G3 B3', 78), ('choir', 'E4 G4 B4', 64), ('bass', 'E1 E2', 80), ('bell', 'E4', 70)]:
    n(i, 0, s, 4.2, v, .004)
    if i != 'bell': swell(i, 0, 4.6, (95, 80, 0))
render(sys.argv[1])
