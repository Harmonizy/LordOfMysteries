"""Score of the Monster film, dark side. score.py OUT_DIR. The tune from the good side comes back wrong: it still starts a beat early, but each time it stops sooner, until only the clock under it is left. The warm version is heard once, when Pip gives back his pennies."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
NYX = [('B4', .5), ('E5', 1), ('D#5', .5), ('E5', 1), ('B4', .5), ('G4', 1.5), ('F#4', .5), ('C5', 1.5), ('B4', 2)]
SOUR = [('B4', .5), ('E5', 1), ('Eb5', .5), ('E5', 1), ('Bb4', .5), ('G4', 1.5), ('F4', .5), ('C5', 1.5), ('Bb4', 2)]
WARM = [('B4', .5), ('E5', 1), ('D5', .5), ('E5', 1), ('B4', .5), ('G4', 1.5), ('A4', .5), ('C5', 1.5), ('B4', 1), ('D5', 1.5), ('G5', 2.5)]
EM = ['E3 G3 B3', 'E3 G3 B3', 'A2 C3 E3', 'B2 D#3 F#3']; BAD = ['E3 G3 Bb3', 'F3 A3 C4', 'E3 G3 Bb3', 'Eb3 F#3 A3']; GM = ['G2 B2 D3', 'E3 G3 B3', 'C3 E3 G3', 'D3 F#3 A3']
def walk(b0, b1, ch=EM, v=54, i='bassoon'):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n(i, b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
def slam(s, v=96, ch='E3 Bb3 F4'): at(s, 72); hit(v, ch=ch)
def tw(s, q, v=62): at(s, 72); n('celesta', 0, q, 1.4, v)
def heart(s, k, g=.8, v=52): at(s, 60); [n('timp', b * g, 'E2', .4, v) for b in range(k)]
# everyone runs; she does not
at(.1, 150); clock(0, 10.4, BAD, 66); [n('timp', b, 'E2' if b % 3 else 'Bb2', .3, 66) for b in range(10)]; pad('strings', 0, 10.4, 'E3 G3 Bb3 E4', 64, (80, 118, 20)); at(4.4, 60); pad('violin', 0, 4.4, 'B5', 36, (10, 70, 30)); theme('box', .4, 54, 0, SOUR[:5], 1); heart(4.6, 5, .9)
at(9.2, 104); walk(0, 6.2, GM, 50); theme('clar', 0, 60, 0, WARM[:5], .9)
slam(13.1, 84, 'E3 B3 E4'); at(14.55, 60); pad('trem', 0, 1.0, 'E4 F4', 50, (10, 120)); slam(15.4, 98, 'E3 Bb3 F4'); n('bell', 0, 'E4', 4, 78); at(15.5, 60); pad('choir', 0, 3, 'E3 Bb3 F4', 54, (90, 60, 0))
# the debt
at(18.8, 112); walk(0, 7, v=52); theme('clar', 0, 58, 0, NYX[:5]); slam(22.7, 74, 'E3 G3 Bb3'); at(23.2, 72); [n('bassoon', i * .5, q, .4, 74) for i, q in enumerate(('A2', 'G2', 'E2'))]
at(25.3, 126); waltz(0, 6, ['G2|B3 D4', 'D3|F#4 A4'], 56); at(28.2, 72); n('bassoon', 0, 'E2', .8, 78)
# the Evil Dragon Bar
at(29.2, 132); waltz(0, 11.4, ['E2|G3 B3', 'B2|D#4 F#4', 'E2|G3 B3', 'C3|E4 G4'], 60, True); theme('accord', 0, 62, 0, NYX, .9); tw(31.3, 'E5 B5')
at(34.4, 58); pad('choir', 0, 4.8, 'E3 B3 F#4', 48, (15, 80, 30)); pad('trem', 3.2, 1.7, 'E4 F4 Bb4', 56, (10, 118, 40)); theme('celesta', .3, 50, 1, NYX[:4]); heart(37.8, 3, .55, 62)
at(39.7, 138); walk(0, 15, GM, 58); theme('clar', 1, 68, 0, WARM, .95); slam(39.9, 66, 'G3 B3 D4'); tw(41.8, 'G5 D6'); tw(43.0, 'B5 G6'); at(44.1, 72); [n('harp', j * .06, s, 1.6, 66) for j, s in enumerate('G4 B4 D5 G5 B5 D6 G6'.split())]
# the voice that follows her
at(46.4, 56); pad('bass', 0, 7.6, 'E1', 54, (20, 90, 60)); pad('choir', .6, 4.2, 'E3 F3 Bb3', 46, (0, 96, 30)); theme('box', .6, 46, 0, SOUR, .9); at(51.6, 60); pad('violin', 0, 2.9, 'E6', 38, (0, 90, 0)); slam(53.0, 70)
# the rule
at(54.8, 63); pad('slow', 0, 4.4, 'G2 D3 B3', 48, (20, 90, 40)); theme('celesta', .2, 52, 0, WARM[:5]); at(59.2, 56); pad('bass', 0, 2.6, 'E1', 60, (20, 120)); pad('trem', 0, 2.4, 'E3 F3', 52, (0, 118))
at(61.5, 66); clock(0, 5, BAD, 46, 'harp'); slam(66.25, 104, 'E3 Bb3 F4'); at(66.3, 60); pad('violin', 0, 1.8, 'B5 C6', 40, (100, 20))
# selling it
at(68.1, 118); walk(0, 6.6, GM, 52); at(71.6, 126); waltz(0, 9.6, ['G2|B3 D4', 'C3|E4 G4', 'D3|F#4 A4', 'G2|B3 D4'], 58); theme('box', 0, 58, 0, WARM[:8], .9); tw(75.0, 'G5 D6')
at(76.4, 126); walk(0, 9.6, EM, 56); at(78.1, 72); hit(68, ch='E3 G3 Bb3'); at(79.7, 72); n('bassoon', 0, 'E2', .3, 78); n('bassoon', .5, 'E2', .3, 78)
at(81.1, 120); [n('pizz', b * .5, ['E4', 'F4', 'E4', 'Eb4'][b % 4], .3, 66) for b in range(8)]; at(83.2, 112); walk(0, 4, EM, 54); at(85.4, 72); [n('clar', i * .07, q, .08, 74) for i, q in enumerate('E6 D6 C6 B5 A5 G5 F5 E5'.split())]; slam(85.98, 108, 'E3 Bb3 F4')
at(87.8, 120); walk(0, 4, EM, 50); at(90.0, 72); n('bassoon', 0, 'Bb2', .5, 78); n('bassoon', .6, 'A2', .5, 78); n('bassoon', 1.2, 'E2', 1, 80)
# too much looking
at(92.2, 112); clock(0, 10.8, EM, 54); theme('clar', 0, 60, 0, NYX[:7]); at(96.0, 132); clock(0, 4.4, BAD, 60); at(98.0, 148); clock(0, 11, BAD, 62, 'harp'); theme('box', 0, 54, 1, SOUR, .8); theme('celesta', .5, 48, 0, SOUR, .8); pad('trem', 4, 7, 'E4 F4', 48, (0, 116))
# trance
at(102.6, 52); pad('bass', 0, 5.6, 'E1', 56, (50, 90, 60)); pad('choir', 0, 5.6, 'E3 F3 Bb3', 48, (10, 90, 60)); theme('box', .5, 48, 0, SOUR[:7], 1.1); heart(103, 7, .85, 44)
at(109.2, 104); walk(0, 3.4, GM, 40); at(111.4, 60); pad('violin', 0, 3.6, 'B5', 38, (0, 80, 40)); theme('cello', .2, 60, -1, SOUR[:6], .8); swell('cello', 0, 3.6, (60, 100, 30))
# it comes back
slam(115.2, 88); at(115.3, 58); pad('choir', 0, 11, 'E3 Bb3 F4', 58, (90, 50, 110)); pad('bass', 0, 11, 'E1', 58, (90, 60, 120)); clock(0, 6.4, BAD, 42, 'harp'); slam(117.2, 64, 'E3 G3 Bb3'); slam(120.2, 72); slam(121.8, 104); at(121.8, 58); pad('trem', 0, 4, 'E4 F4', 50, (110, 30)); theme('clar', .6, 58, -1, SOUR[:5], .8)
# three days, three excuses: the same bar, lower every time
for s, q, v in ((126.3, 'E2', 52), (131.6, 'Eb2', 54), (135.2, 'D2', 56)): at(s, 72); n('bell', 0, 'E4', 3, 62); pad('slow', 0, 3.8, f'{q} B2 G3', 44, (20, 80, 30)); clock(.5, 4.2, BAD, 38, 'harp')
at(128.4, 104); walk(0, 5.2, GM, 44); theme('clar', 0, 54, 0, WARM[:4], .9)
at(135.3, 84); theme('accord', 0, 56, 0, SOUR, .55)
# trust
at(138.9, 60); pad('slow', 0, 7.2, 'G2 D3 B3', 48, (20, 84, 60)); theme('box', .4, 56, 0, WARM[:9], .9); at(145.6, 60); n('box', 0, 'B4', 1.4, 44); at(147.3, 60); pad('trem', 0, 2.1, 'E3 F3', 42, (0, 100)); n('celesta', .95, 'E6', 1, 58)
# 2.10
slam(149.5, 100, 'E3 Bb3 E4'); n('bell', 0, 'E4', 3, 86); at(150.4, 72); n('bell', 0, 'E4', 3, 80); slam(151.35, 112); at(151.4, 60); pad('organ', 0, 1.6, 'E2 Bb2 F3', 66, (110, 60)); pad('trem', 0, 1.6, 'E4 F4 Bb4', 60, (120, 50))
at(152.9, 56); pad('choir', 0, 3.8, 'E3 Bb3 F4', 54, (40, 90, 60)); theme('box', 0, 50, 0, SOUR[:6], .8); at(156.8, 60); pad('violin', 0, 2.5, 'E6', 40, (10, 90, 0)); heart(156.9, 5, .5, 58)
at(159.4, 60); pad('slow', 0, 5.6, 'E2 B2 G3', 46, (20, 60, 110)); pad('strings', 2.8, 2.9, 'E3 G3 B3 E4', 56, (0, 116)); [tw(162.35 + i * .32, q, 60) for i, q in enumerate(('E5', 'G5', 'B5', 'E6'))]
# too late
at(165.1, 152); clock(0, 4, EM, 70); [n('timp', b, 'E2', .3, 72) for b in range(4)]; pad('strings', 0, 4, 'E3 G3 B3 E4', 70, (90, 122)); theme('horn', 0, 82, 0, NYX[:4], .9)
at(166.7, 60); pad('slow', 0, 3.5, 'G2 D3 B3', 50, (30, 80, 40)); n('timp', .4, 'E2', .4, 50); tw(168.2, 'G5 B5'); at(170.3, 60); pad('trem', 0, 2.1, 'E4 F4 Bb4 B4', 60, (40, 122)); heart(170.3, 8, .27, 68)
at(172.4, 152); clock(0, 1.8, BAD, 72); slam(173.15, 122, 'E3 Bb3 F4'); at(173.15, 60); pad('organ', 0, 2.4, 'E2 Bb2 F3', 70, (118, 20)); pad('trem', 0, 2.6, 'E3 F3', 58, (122, 20)); at(175.4, 56); pad('violin', 0, 2.4, 'B5', 34, (0, 60, 40))
# hands
at(178.0, 58); pad('strings', 0, 4, 'E3 B3 G4', 52, (20, 100, 50)); theme('horn', .2, 62, 0, NYX[:5], .8); at(182.2, 54); pad('slow', 0, 3.7, 'E2 B2 G3', 44, (30, 70, 20)); theme('cello', .2, 64, -1, [('E5', 1), ('D5', .7), ('B4', 1.6)])
# he asks. almost nothing; then the only warm tune in the film
at(186.4, 56); pad('violin', 0, 5.4, 'B5', 28, (0, 50, 30)); at(189.8, 60); n('box', 0, 'B4', 1.4, 48)
[(at(194.4 + i * .52, 72), n('celesta', 0, q, 1.5, 54)) for i, q in enumerate(('B4', 'E5', 'D5', 'G5', 'B5'))]; at(197.6, 58); pad('slow', 0, 4.6, 'G2 D3 B3 G4', 48, (10, 100, 40)); theme('violin', .2, 66, 0, WARM[:5], .8); swell('violin', 0, 4.4, (40, 110, 20))
# the sum
at(202.4, 112); clock(0, 13, GM, 52); theme('clar', 1, 58, 0, NYX, .9); [tw(s, q, 60) for s, q in ((206.05, 'G5'), (206.85, 'B5'), (207.85, 'D6 G6'))]; at(209.4, 96); clock(0, 11.6, BAD, 48); [(at(s, 72), n('bassoon', 0, q, .7, 80), n('timp', 0, 'E2', .5, 58)) for s, q in ((211.8, 'Bb2'), (213.3, 'A2'), (214.5, 'E2'))]; at(216.7, 84); theme('accord', 0, 56, 0, SOUR, .8); slam(220.35, 88, 'E3 G3 Bb3')
# the next bottle: cogs, and no tune at all
at(223.7, 120); [n('harpsi', b * .5, ['E4', 'B3', 'G4', 'B3', 'F#4', 'B3'][b % 6], .3, 56) for b in range(26)]; clock(4.6, 32, EM, 46); slam(229.5, 82, 'E3 B3 E4'); n('bell', 0, 'E4', 4, 70); at(233.5, 58); theme('box', .2, 52, 0, WARM[:5], .8); at(236.8, 60); pad('trem', 0, 1.1, 'E4 F4', 44, (10, 110, 0))
# end card
at(239.9, 60); pad('slow', 0, 6.6, 'E2 B2 G3', 46, (20, 70, 50)); theme('box', 1, 50, 0, NYX[:5], 1); at(246.0, 72); hit(82, ch='E3 B3 G4')
for i, s, v in [('slow', 'E2 B2 E3 G3 B3', 74), ('choir', 'E4 G4 B4', 60), ('bass', 'E1 E2', 74), ('bell', 'E4', 68)]:
    n(i, 0, s, 3.3, v, .004)
    if i != 'bell': swell(i, 0, 3.5, (95, 75, 0))
render(sys.argv[1])
