"""Score of the Apothecary film, good side. score.py OUT_DIR. Hazel's tune is a scolding one: short repeated notes that wag a finger, then one warm turn at the end. Alone in the night only the warm turn is left; when she finds the wall the scolding comes back, and at the end somebody is glad to hear it."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
HAZ = [('A4', .5), ('A4', .5), ('C5', .5), ('A4', .5), ('D5', 1), ('C5', .5), ('A4', .5), ('G4', .5), ('A4', .5), ('C5', 1), ('A4', .5), ('G4', .5), ('F4', 1), ('A4', 1), ('G4', .5), ('F4', 1.5)]
NAG = [('A4', .5), ('A4', .5), ('C5', .5), ('A4', .5), ('D5', 1), ('C5', .5), ('A4', .5)]
WARM = [('F4', 1), ('A4', 1), ('C5', 2), ('Bb4', 1), ('A4', 1), ('G4', 2), ('F4', 1), ('G4', 1), ('A4', 3)]
SAD = [('D4', 1), ('F4', 1), ('A4', 2), ('G#4', 1), ('A4', 1), ('F4', 2), ('E4', 1), ('D4', 3)]
F = ['F2 A2 C3', 'Bb2 D3 F3', 'C3 E3 G3', 'F2 A2 C3']; DM = ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']
W = ['F2|A3 C4', 'C3|E4 G4', 'Bb2|D4 F4', 'F2|A3 C4']
def walk(b0, b1, ch=F, v=54, i='bassoon'):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n(i, b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
def slam(s, v=96, ch='D3 F3 A3'): at(s, 72); hit(v, ch=ch)
def tw(s, q, v=60): at(s, 72); n('celesta', 0, q, 1.4, v)
def heart(s, k, g=.8, v=50): at(s, 60); [n('timp', b * g, 'D2', .4, v) for b in range(k)]
def gliss(s, qs, v=62): at(s, 72); [n('harp', j * .05, q, 1.6, v) for j, q in enumerate(qs.split())]
UPF = 'F3 A3 C4 F4 A4 C5 F5 A5'
# a queue in front of a green shop
at(.4, 104); clock(0, 10.5, F, 46); theme('clar', 0, 58, 0, HAZ, .78); tw(3.9, 'C6 A5', 54)
# what they all get
at(7.3, 132); walk(0, 21, F, 58); theme('clar', .5, 68, 0, HAZ, .95); theme('pizz', 17, 64, 1, NAG[:4], .8); slam(10.15, 62, 'F3 A3 C4'); slam(15.5, 60, 'F3 A3 C4')
at(17.2, 108); walk(0, 9, F, 50); theme('violin', 0, 58, 0, HAZ, .78); at(22.5, 96); clock(0, 7.6, DM, 48); theme('bassoon', 0, 62, -1, NAG, .9); slam(24.3, 58); slam(26.1, 64, 'F3 A3 C4')
# the card; seven colours
at(27.7, 60); pad('choir', 0, 3.3, 'F3 C4 A4', 48, (30, 86, 60)); n('bell', 0, 'F4', 3.5, 60); at(28.6, 60); gliss(28.6, UPF, 54)
at(31.3, 60); pad('slow', 0, 4.2, 'Bb2 F3 D4', 44, (20, 84, 50)); [tw(32.3 + i * .17, q, 58) for i, q in enumerate(('F5', 'G5', 'A5', 'C6', 'D6', 'F6', 'A6'))]; at(37.6, 72); [n('bassoon', i * .3, q, .28, 76) for i, q in enumerate(('C3', 'A2', 'F2'))]
# what the potion gives
at(39.5, 112); walk(0, 11.6, F, 54); theme('clar', 0, 62, 0, HAZ, .85); gliss(42.6, UPF, 52); gliss(44.3, UPF, 54); at(45.9, 60); pad('choir', 0, 6.8, 'D3 A3 F4', 44, (20, 88, 40)); theme('celesta', .3, 52, 1, WARM, .55)
# the rule
at(53.1, 126); walk(0, 11, F, 56); theme('clar', 0, 64, 0, NAG + NAG, .9); at(58.45, 60); pad('violin', 0, 3.2, 'A5', 32, (0, 74, 50)); at(60.3, 72); n('pizz', 0, 'D3', .5, 64); n('pizz', .9, 'D3', .5, 54)
# Hattie; the prettiest room
at(62.0, 76); pad('slow', 0, 7, 'D3 A3 F4', 44, (20, 82, 50)); theme('cello', .3, 58, -1, SAD[:5], .7)
at(67.9, 92); clock(0, 18, F, 48, 'harp'); theme('violin', 0, 56, 0, WARM, .8); pad('strings', 0, 12, 'F3 C4 A4', 40, (20, 80, 50)); at(73.2, 92); theme('harpsi', 0, 58, 1, NAG, .9); at(77.5, 60); pad('trem', 0, 2.4, 'E4 F4', 32, (10, 80))
at(80.1, 58); pad('choir', 0, 7.2, 'D3 F3 A3', 46, (20, 90, 40)); theme('box', .3, 50, 0, SAD, .75); pad('bass', 0, 7.2, 'D1', 44, (20, 80, 40))
# cured, sick, cured, sicker
for s, e, q, lo in ((87.9, 3.1, 0, 0), (92.85, 3, 1, 1)):
    at(s, 108); clock(0, e * 1.8, F, 50); theme('clar', 0, 58, q, NAG, .7); gliss(s + 1.95, 'F4 A4 C5 F5', 54)
at(90.95, 76); pad('slow', 0, 2.1, 'D3 G#3 B3', 50, (30, 90, 40)); n('bassoon', 0, 'D3', 1.6, 66); at(95.85, 72); pad('slow', 0, 2.1, 'C#3 G3 Bb3', 54, (30, 100, 50)); n('bassoon', 0, 'C#3', 1.6, 72); heart(96.2, 2, .9, 50)
at(98.1, 84); clock(0, 9.6, DM, 46); theme('box', .2, 54, 0, SAD, .85); [(at(s, 72), n('pizz', 0, q, .4, 62)) for s, q in ((102.65, 'D4'), (103.1, 'E4'), (103.55, 'F4'))]
# the paper theatre: what a Nine cannot do
at(105.6, 88); clock(0, 6, DM, 50); theme('harpsi', 0, 52, 0, SAD[:5], .7); [(at(106 + i * .32, 72), n('pizz', 0, q, .3, 60)) for i, q in enumerate(('A4', 'G4', 'F4', 'E4'))]
at(110.1, 72); pad('slow', 0, 15.6, 'Bb2 F3 D4', 42, (20, 80, 50)); theme('cello', .2, 58, -1, WARM, .8); theme('violin', 9, 54, 0, SAD[:6], .9); at(117.3, 60); n('timp', 0, 'D2', 1.2, 48); tw(119.8, 'A5', 48); tw(121.6, 'D6', 46)
at(123.5, 66); pad('slow', 0, 11, 'F3 C4 A4', 46, (30, 88, 50)); theme('violin', .2, 58, 0, WARM, .85); theme('clar', 7, 54, 0, WARM[:5], .7); tw(131.7, 'C6 A5', 52)
# Dr Pierce does not know
at(133.9, 72); pad('bass', 0, 7.2, 'D1', 46, (20, 74, 40)); pad('slow', 0, 7.2, 'D3 F3 A3', 42, (20, 80, 50)); theme('bassoon', .5, 56, -1, SAD, .75); at(140.1, 60); pad('violin', 0, 4.4, 'A5', 30, (0, 70, 50)); theme('box', 1.6, 44, 0, NAG[:5], .8)
# the watch
at(144.7, 66); pad('strings', 0, 8.6, 'F3 C4 A4', 42, (20, 84, 50)); theme('violin', .3, 54, 0, WARM, .78); tw(147.6, 'A5 C6', 46); at(151.0, 60); pad('bass', 0, 1.6, 'F1', 40, (30, 60))
at(152.7, 60); pad('slow', 0, 7.0, 'D3 A3 F4', 40, (20, 84, 40)); theme('box', .3, 46, 0, SAD, .68); at(158.1, 60); pad('trem', 0, 1.7, 'D4 Eb4', 38, (20, 92))
# why don't you scold
at(160.0, 52); pad('bass', 0, 5.5, 'D1', 42, (20, 70, 40)); pad('violin', 0, 5.5, 'A5', 28, (0, 66, 50)); theme('box', 3.2, 48, 0, NAG[:5], .75)
at(169.8, 54); pad('slow', 0, 7.8, 'D3 F3 A3', 44, (30, 88, 50)); theme('cello', .2, 62, -1, SAD, .7); slam(174.0, 54); slam(177.1, 66, 'D3 F3 Ab3')
# the only bright one
at(179.1, 56); pad('choir', 0, 14, 'D3 Eb3 A3', 44, (10, 74, 110)); pad('bass', 0, 14, 'D1', 50, (20, 70, 100)); heart(181.5, 11, 1.0, 46); at(183.8, 60); pad('violin', 0, 6.4, 'D6', 32, (0, 60, 90)); at(188.4, 60); pad('trem', 0, 5.6, 'D4 Eb4 A4', 50, (10, 60, 120)); slam(194.2, 92, 'D3 F3 Ab3')
at(194.9, 60); pad('trem', 0, 2.7, 'E4 F4 B4', 46, (20, 122))
# she does not reach for a bottle
slam(197.75, 104, 'F3 A3 C4'); at(197.9, 152); clock(0, 21, F, 66); [n('timp', b, 'F2' if b % 2 == 0 else 'C2', .3, 56) for b in range(21)]; theme('strings', 0, 70, 0, HAZ, 1.2); theme('horn', 5, 64, 0, HAZ[:8], 1.3); at(202.6, 60); pad('trem', 0, .7, 'C4 G4', 50, (30, 120)); slam(203.3, 92, 'F3 A3 C4'); slam(205.4, 110, 'F3 A3 C4')
# clue
at(207.0, 100); clock(0, 26, DM, 52); pad('bass', 0, 15.6, 'D1', 40, (20, 60, 80)); theme('harpsi', .5, 54, 0, SAD, .85); [tw(s, q, 52) for s, q in ((210.2, 'D5'), (211.9, 'F5'), (217.5, 'A5'))]; slam(221.0, 70)
# Mrs Harrow
at(223.2, 116); walk(0, 9.4, DM, 54); theme('bassoon', 0, 68, 0, NAG + NAG, .9); at(228.1, 60); pad('slow', 0, 6.6, 'D3 A3 F4', 44, (20, 86, 40)); theme('clar', 1.4, 56, 0, SAD[:4], .7); at(231.8, 60); pad('violin', 0, 2.8, 'A5', 32, (0, 80, 60))
at(234.9, 58); pad('choir', 0, 3.6, 'D3 F3 A3', 44, (20, 84, 40)); slam(237.7, 44); at(239.1, 72); pad('strings', 0, 5.2, 'F3 C4 A4', 50, (30, 110, 60)); theme('violin', 0, 64, 0, WARM, .58); theme('celesta', 2.6, 52, 1, WARM[:4], .5)
# sixpence, and a long scolding
at(243.4, 120); walk(0, 23, F, 56); theme('clar', 3.6, 64, 0, HAZ, 1.05); theme('violin', 11, 60, 0, HAZ, 1.0); at(252.2, 66); pad('strings', 0, 3.4, 'F3 C4 A4', 52, (30, 100, 50)); theme('box', .1, 56, 1, WARM[:5], .5)
# the sum
at(255.8, 112); clock(0, 14, F, 52); theme('clar', .6, 60, 0, HAZ, .9); [tw(s, q, 58) for s, q in ((257.8, 'F5'), (259.9, 'A5'), (261.5, 'C6'), (262.8, 'F6'))]; at(263.6, 92); clock(0, 10, DM, 48); [(at(s, 72), n('bassoon', 0, q, .7, 74), n('timp', 0, 'D2', .5, 50)) for s, q in ((265.0, 'A2'), (267.6, 'D2'))]; at(270.7, 72); pad('strings', 0, 7, 'F3 C4 A4', 52, (30, 104, 50)); theme('violin', 0, 62, 0, WARM, .62)
# the next bottle
at(277.0, 120); [n('harpsi', b * .5, ['D4', 'A3', 'F4', 'A3', 'E4', 'A3'][b % 6], .3, 56) for b in range(24)]; pad('bass', 0, 12, 'D1', 44, (30, 80, 50)); tw(278.9, 'D5 F5 A5', 58); at(280.3, 60); pad('trem', 0, 2.7, 'D5 Eb5', 34, (10, 100)); slam(283.3, 92, 'D3 F3 A3'); n('bell', 0, 'D4', 4, 62); at(283.5, 60); pad('choir', 0, 5, 'D3 A3 F4', 48, (40, 96, 40)); theme('horn', .5, 60, 0, SAD[:5], .55)
# one bottle she never talks about
at(288.9, 54); pad('bass', 0, 5.8, 'D1', 50, (30, 90, 40)); pad('choir', 0, 5.8, 'D3 Eb3 A3', 42, (10, 92, 20)); theme('box', .2, 48, 0, SAD[:6], .6); at(293.7, 60); n('timp', 0, 'D2', .5, 60); n('timp', 1, 'D2', .5, 42)
# end card
at(295.5, 62); pad('slow', 0, 6.2, 'D3 A3 F4', 44, (20, 76, 50)); theme('box', .6, 54, 0, NAG + [('G4', .5), ('F4', 2)], .8); at(301.4, 72); hit(78, ch='F3 A3 C4')
for i, s, v in [('slow', 'F2 C3 F3 A3 C4', 72), ('choir', 'F4 A4 C5', 56), ('bass', 'F1 F2', 72), ('bell', 'F4', 66)]:
    n(i, 0, s, 3.3, v, .004)
    if i != 'bell': swell(i, 0, 3.5, (95, 75, 0))
render(sys.argv[1])
