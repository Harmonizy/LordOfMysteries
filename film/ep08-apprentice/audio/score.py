"""Score of the Apprentice film, good side. score.py OUT_DIR. Finn's tune starts with three knocks on one note, then opens upward like a door. The circus plays it as a waltz; alone in the cellar it is only the three knocks; the last time, somebody finishes it with him."""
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
# a gentleman, a newspaper, a wall
knocks((.95, 1.25, 1.55), v=74); at(2.3, 108); walk(0, 5.4, G, 44); theme('clar', 0, 50, 0, SHY, .9); gliss(4.8, UPG, 56); at(6.1, 72); n('celesta', 0, 'G5 D6', 1.6, 62)
at(7.6, 116); walk(0, 9, G, 56); theme('clar', .6, 64, 0, FINN[:8]); tw(10.6, 'B5 G6')
# the circus
at(12.3, 138); waltz(0, 14.4, W, 58); theme('accord', 0, 62, 0, FINN, 1.1); at(14.5, 138); theme('violin', 0, 54, 0, FINN, 1.1)
at(18.9, 72); pad('slow', 0, 5.2, 'G2 D3 B3', 46, (20, 80, 40)); theme('box', .3, 60, 0, SHY, .95)
# the card; the wall that lets him through
slam(23.6, 84, 'G3 B3 D4'); at(24.4, 60); pad('choir', 0, 3.0, 'G3 D4 B4', 48, (30, 84, 60)); n('bell', 0, 'G4', 3.5, 62)
at(27.5, 60); pad('bass', 0, 7, 'G1', 48, (20, 80, 40)); pad('choir', 0, 4.2, 'G3 D4 A4', 46, (30, 96, 30)); theme('celesta', .4, 56, 0, FINN[:8], .8); gliss(29.4, UPG, 60); [tw(32.5 + i * .26, q, 62) for i, q in enumerate(('D5', 'F#5', 'A5', 'D6', 'G6'))]
at(34.6, 124); walk(0, 22, G, 56); theme('clar', 0, 62, 0, FINN, .95); [(gliss(s, 'D4 G4 B4 D5', 62)) for s in (36.4, 39.4, 42.5)]; at(43.8, 72); [n('bassoon', i * .3, q, .28, 76) for i, q in enumerate(('D3', 'C3', 'B2', 'G2'))]
# promises, each a note higher
at(46.1, 108); clock(0, 14, G, 48); theme('violin', 0, 58, 0, FINN, .9); [tw(s, q, 58) for s, q in ((49.9, 'D5'), (50.3, 'E5'), (50.7, 'F#5'), (51.4, 'G5'), (52.9, 'A5'))]
at(54.0, 84); pad('slow', 0, 6, 'C3 G3 E4', 46, (20, 86, 40)); theme('box', .2, 62, 1, SHY, .85)
# one to thirty-seven
at(58.6, 116); walk(0, 8.6, G, 50); theme('clar', 0, 56, 0, SHY, .9); at(63.2, 126); clock(0, 5, G, 58, 'harp'); [n('pizz', b * .5, ['D4', 'E4', 'F#4', 'G4', 'A4', 'B4', 'C5', 'D5'][b % 8], .3, 60) for b in range(9)]; at(65.75, 72); n('bassoon', 0, 'D3', .5, 72); n('bassoon', .55, 'D3', .8, 66)
# the glove
at(67.5, 58); pad('slow', 0, 4.0, 'E2 B2 G3', 44, (20, 70, 30)); theme('box', .2, 46, 0, SHY, .8); at(71.5, 60); pad('violin', 0, 3.1, 'B5', 34, (0, 80, 40)); slam(71.45, 52, 'E3 G3 B3'); at(73.1, 60); n('cello', 0, 'E3', 1.6, 66)
# clue
at(74.8, 100); clock(0, 16, EM, 52); pad('bass', 0, 16, 'E1', 40, (20, 60, 90)); theme('harpsi', .5, 54, 0, LOST[:5], .9); [tw(s, q, 52) for s, q in ((76.7, 'E5'), (78.7, 'G5'), (80.2, 'B5'))]; at(81.2, 72); hit(54, ch='E3 G3 B3')
# three tons
at(84.9, 96); clock(0, 4.6, EM, 48); at(86.4, 60); pad('trem', 0, 1.9, 'E4 F4', 48, (10, 118)); slam(88.45, 118, 'D3 F3 Ab3'); at(89, 58); pad('bass', 0, 2.1, 'D1', 56, (100, 40)); at(91.2, 88); clock(0, 7, DM, 44); theme('accord', 0, 48, 0, LOST[:5], .8); at(94.2, 60); pad('violin', 0, 2.0, 'D6', 36, (0, 90, 60)); heart(94.6, 3, .6, 50)
slam(96.55, 92); at(96.6, 60); pad('trem', 0, 2.1, 'D4 Eb4 A4', 52, (100, 60))
# rubble
at(98.9, 58); pad('bass', 0, 5.8, 'D1', 50, (20, 80, 40)); pad('slow', 0, 5.8, 'D2 A2 F3', 44, (30, 80, 40)); knocks((99.9, 100.4, 100.9), 'D3', 66, 'pizz'); at(101.5, 72); [n('celesta', i * .1, q, .5, 44) for i, q in enumerate(('G5', 'F5', 'D5', 'Bb4'))]
at(104.8, 108); clock(0, 7, G, 52); theme('clar', 0, 56, 0, SHY, .85); gliss(107.0, UPG, 54); at(108.7, 72); n('bassoon', 0, 'Bb2', .5, 78); n('bassoon', .6, 'A2', .5, 78); n('bassoon', 1.2, 'D2', 1.4, 80)
# the way round
at(112.9, 112); clock(0, 23, EM, 56); theme('harpsi', 0, 56, 0, LOST[:5], .9); at(120.2, 112); theme('strings', 0, 58, 0, FINN[:8], .9); pad('strings', 0, 9.2, 'D3 F#3 A3', 46, (20, 110)); tw(123.2, 'D6 G6')
# a straight line
at(125.5, 160); clock(0, 22, G, 68); [n('timp', b, 'G2' if b % 2 == 0 else 'D2', .3, 56) for b in range(20)]; theme('strings', 1, 72, 0, FINN, 1); theme('horn', 1, 60, 0, FINN, 1); theme('clar', 13, 68, 1, SHY, .8); at(132.4, 72); hit(66, ch='G3 B3 D4'); [n('bassoon', .5 + i * .3, q, .25, 78) for i, q in enumerate(('D3', 'B2', 'G2'))]
# somebody answers
at(134.6, 58); pad('violin', 0, 5.8, 'D6', 30, (0, 70, 60)); knocks((136.25, 136.55, 136.85), 'D4', 66, 'cello'); knocks((138.1, 138.45, 138.8), 'D5', 72, 'box'); at(139.0, 60); pad('slow', 0, 2.2, 'G2 D3 B3', 48, (10, 90, 60))
at(141.0, 60); pad('slow', 0, 6.4, 'C3 G3 E4', 46, (30, 80, 50)); theme('box', .2, 50, 0, SHY, .95); at(147.7, 60); pad('slow', 0, 3.6, 'G2 D3 B3', 48, (30, 84, 50)); theme('violin', .6, 58, 0, HOME[:5], .8)
# her hand stays
at(151.5, 72); pad('strings', 0, 3.6, 'G3 B3 D4', 48, (30, 96, 60)); theme('celesta', 0, 54, 0, SHY[:4], .9); slam(154.65, 62, 'E3 G3 Bb3'); at(155.0, 56); pad('trem', 0, 5.6, 'E3 F3', 40, (30, 90, 40)); theme('cello', .3, 62, -1, LOST, .75)
# the trunk
at(161.4, 120); walk(0, 12.4, G, 56); theme('clar', 0, 62, 0, FINN, .85); gliss(163.0, UPG, 56); at(167.7, 144); [n('pizz', b * .5, 'D4', .2, 70) for b in range(3)]; slam(168.2, 96, 'E3 G3 Bb3'); at(168.7, 72); [n('bassoon', i * .4, q, .36, 78) for i, q in enumerate(('D3', 'C#3', 'C3', 'B2'))]
# he does not leave
at(171.5, 56); pad('bass', 0, 9, 'D1', 50, (30, 80, 60)); pad('slow', 0, 9.2, 'D3 A3 F4', 46, (20, 96, 60)); theme('violin', .3, 58, 0, LOST, .85); at(177.8, 58); theme('horn', 0, 60, 0, SHY[:4], .8); swell('horn', 0, 3.4, (50, 96, 40))
# solid, solid, solid, hollow
knocks((184.4, 185.15, 185.95), 'D3', 70, 'pizz'); at(181.5, 58); pad('violin', 0, 5.1, 'A5', 32, (0, 90, 10)); at(186.84, 72); n('box', 0, 'D5 G5', 2, 78); n('bell', 0, 'G4', 3, 56); at(188, 104); clock(0, 8, G, 54); pad('strings', 0, 8.2, 'G3 B3 D4', 50, (20, 112)); theme('harpsi', 0, 48, 0, SHY, .8)
at(192.9, 60); pad('trem', 0, 2.2, 'D4 A4', 48, (20, 118)); slam(195.1, 86, 'G3 B3 D4'); at(195.1, 60); pad('strings', 0, 3.3, 'G3 D4 B4 G5', 62, (110, 80)); pad('organ', 0, 3.2, 'G2 D3 G3', 52, (100, 60)); theme('horn', 0, 74, 0, HOME[:5], .7)
# out of the bakery
at(198.6, 60); pad('trem', 0, 1.35, 'D4 F#4', 50, (20, 122)); slam(199.98, 112, 'G3 B3 D4'); at(200.1, 146); waltz(0, 19, W, 64); theme('accord', 0, 68, 0, FINN, 1.05); theme('violin', 0, 60, 1, FINN, 1.05)
at(208.1, 104); walk(0, 7, G, 50); theme('bassoon', 0, 66, -1, SHY, .8); tw(211.4, 'G5 B5')
at(212.5, 116); walk(0, 11, G, 54); theme('clar', 0, 60, 0, FINN, .8); at(218.0, 60); pad('trem', 0, 1.35, 'D4 A4', 50, (10, 118)); gliss(218.3, UPG, 62); slam(219.45, 74, 'G3 B3 D4'); at(220.5, 72); n('box', 0, 'G6', 1, 60)
# he counts
at(222.2, 60); pad('slow', 0, 7.2, 'C3 G3 E4', 46, (30, 84, 30)); theme('box', .4, 54, 0, SHY, .95); at(229.6, 60); pad('violin', 0, 2.0, 'G5', 32, (0, 60, 50)); at(231.4, 66); pad('strings', 0, 3.7, 'G3 D4 B4', 54, (20, 112, 60)); theme('violin', 0, 68, 0, HOME, .62); theme('celesta', 0, 54, 1, HOME, .62)
# the sum
at(234.9, 116); clock(0, 11, G, 52); theme('clar', 1, 58, 0, FINN, .9); [tw(s, q, 60) for s, q in ((237.1, 'G5'), (238.9, 'B5'))]; at(240.6, 96); clock(0, 9.6, EM, 48); [(at(s, 72), n('bassoon', 0, q, .7, 78), n('timp', 0, 'D2', .5, 54)) for s, q in ((241.9, 'Bb2'), (243.3, 'A2'), (245.1, 'D2'))]; at(246.8, 72); pad('strings', 0, 4.2, 'G3 B3 D4', 52, (30, 100, 50)); theme('violin', 0, 62, 0, HOME[:7], .8)
# the next bottle
at(250.6, 120); [n('harpsi', b * .5, ['G4', 'D4', 'Bb4', 'D4', 'A4', 'D4'][b % 6], .3, 58) for b in range(16)]; at(253.6, 60); pad('trem', 0, 1.3, 'D4 Eb4', 46, (10, 118)); slam(254.95, 92, 'G3 Bb3 D4'); at(255.6, 150); waltz(0, 8.4, ['G2|Bb3 D4', 'D3|F#4 C5', 'G2|Bb3 D4', 'Eb3|G4 Bb4'], 60, True); [tw(257.2 + i * .13, q, 56) for i, q in enumerate(('G5', 'Bb5', 'D6', 'F#6', 'G6'))]; slam(259.5, 84, 'G3 Bb3 D4'); n('bell', 0, 'G4', 4, 64)
# one second
at(262.4, 54); pad('bass', 0, 7, 'D1', 52, (30, 90, 40)); pad('choir', 0, 6.8, 'D3 Eb3 A3', 44, (10, 96, 20)); theme('box', .3, 46, 0, LOST[:5], .95); at(268.0, 60); n('timp', 0, 'D2', .5, 60); n('timp', 1, 'D2', .5, 40)
# end card
at(270.4, 60); pad('slow', 0, 6.4, 'E2 B2 G3', 46, (20, 74, 50)); theme('box', .8, 54, 0, SHY, .95); at(276.4, 72); hit(80, ch='G3 B3 D4')
for i, s, v in [('slow', 'G2 D3 G3 B3 D4', 74), ('choir', 'G4 B4 D5', 58), ('bass', 'G1 G2', 74), ('bell', 'G4', 68)]:
    n(i, 0, s, 3.3, v, .004)
    if i != 'bell': swell(i, 0, 3.5, (95, 75, 0))
render(sys.argv[1])
