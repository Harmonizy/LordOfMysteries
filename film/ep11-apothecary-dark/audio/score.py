"""Score of the Apothecary film, dark side. score.py OUT_DIR. The same scolding tune as in the good side, now in the minor: she scolds loudest when she is most afraid, and a good nurse's tune becomes the lie. The night she only listens, it is silent; the warm turn that is left belongs to Eli's watch. When the watch stops, the music stops with it."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
HAZ = [('A4', .5), ('A4', .5), ('C5', .5), ('A4', .5), ('D5', 1), ('C5', .5), ('A4', .5), ('G4', .5), ('A4', .5), ('C5', 1), ('A4', .5), ('G4', .5), ('F4', 1), ('A4', 1), ('G4', .5), ('F4', 1.5)]
DRK = [('A4', .5), ('A4', .5), ('C5', .5), ('A4', .5), ('D5', 1), ('C5', .5), ('Ab4', .5), ('G4', .5), ('Ab4', .5), ('C5', 1), ('Ab4', .5), ('G4', .5), ('F4', 1), ('E4', 1), ('F4', .5), ('D4', 1.5)]
NAG = DRK[:7]
WARM = [('F4', 1), ('A4', 1), ('C5', 2), ('Bb4', 1), ('A4', 1), ('G4', 2), ('F4', 1), ('G4', 1), ('A4', 3)]
SAD = [('D4', 1), ('F4', 1), ('A4', 2), ('G#4', 1), ('A4', 1), ('F4', 2), ('E4', 1), ('D4', 3)]
F = ['F2 A2 C3', 'Bb2 D3 F3', 'C3 E3 G3', 'F2 A2 C3']; DM = ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']
def walk(b0, b1, ch=DM, v=54, i='bassoon'):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n(i, b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
def slam(s, v=96, ch='D3 F3 A3'): at(s, 72); hit(v, ch=ch)
def tw(s, q, v=60): at(s, 72); n('celesta', 0, q, 1.4, v)
def heart(s, k, g=.8, v=50): at(s, 60); [n('timp', b * g, 'D2', .4, v) for b in range(k)]
def gliss(s, qs, v=62): at(s, 72); [n('harp', j * .05, q, 1.6, v) for j, q in enumerate(qs.split())]
# a bottle with no label
at(.2, 60); pad('slow', 0, 9.2, 'D3 A3 F4', 40, (20, 80, 50)); pad('bass', 0, 9.2, 'D1', 42, (20, 70, 40)); theme('box', .6, 50, 0, NAG, .85); theme('bassoon', 5.2, 54, -1, NAG[:5], .7)
# behind their backs: nearly funny
at(9.9, 120); walk(0, 16.5, DM, 54); theme('clar', .4, 62, 0, DRK, .9); [(at(s, 72), n('pizz', 0, q, .4, 66)) for s, q in ((15.5, 'D5'), (15.9, 'A4'), (16.3, 'F4'))]
at(18.3, 120); walk(0, 12.4, DM, 54); theme('bassoon', .4, 64, -1, NAG + NAG, .9); [(at(s, 72), n('pizz', 0, q, .4, 66)) for s, q in ((21.7, 'E5'), (22.1, 'Bb4'), (22.5, 'G4'))]
at(24.6, 104); clock(0, 7.6, F, 48); theme('clar', 0, 58, 0, HAZ[:8], .85); slam(27.6, 56, 'D3 F3 Ab3')
# the card, upside down
at(29.5, 60); pad('choir', 0, 4.5, 'D3 Ab3 D4', 46, (30, 92, 40)); n('bell', .4, 'D4', 3.5, 58); pad('bass', 0, 4.5, 'D1', 46, (30, 80, 40))
# Eli
at(34.1, 66); pad('slow', 0, 14, 'D3 A3 F4', 42, (20, 84, 40)); theme('cello', .4, 58, -1, SAD, .8); theme('box', 9.2, 44, 0, SAD[:4], .8)
# the same story; she looks at the light
at(47.3, 72); pad('strings', 0, 4.6, 'F3 C4 A4', 42, (20, 84, 50)); theme('violin', .2, 54, 0, WARM[:5], .7); at(51.2, 60); pad('choir', 0, 4.0, 'D3 A3 E4', 42, (20, 84, 30)); tw(52.0, 'A5', 44); tw(53.6, 'E5', 42)
at(55.1, 60); theme('box', .1, 54, 1, WARM[:3], .5); at(57.5, 60); pad('slow', 0, 5.7, 'D3 F3 A3', 44, (20, 90, 20)); pad('violin', 1.5, 5.6, 'A5', 30, (0, 72, 40))
# the loudest scolding of her life
slam(63.3, 72); at(63.5, 132); walk(0, 15.4, DM, 58); theme('clar', .3, 68, 0, DRK, 1.0); slam(68.8, 90, 'D3 F3 Ab3'); at(70.7, 138); walk(0, 10.4, DM, 62); theme('strings', 0, 68, 0, NAG, 1.0); slam(70.9, 70); slam(72.0, 76); slam(73.8, 84, 'D3 F3 Ab3')
# the first lie
at(75.4, 56); pad('strings', 0, 2.9, 'F3 C4 A4', 44, (30, 84, 50)); theme('violin', .1, 52, 0, WARM[:3], .7); at(78.4, 56); pad('slow', 0, 4.3, 'D3 Ab3 F4', 42, (30, 86, 40)); theme('box', .6, 46, 0, NAG, .6)
# twelve recipes, twelve empty boxes
at(83.1, 88); clock(0, 15.4, DM, 50); theme('harpsi', .4, 54, 0, SAD, .9); [tw(s, q, 50) for s, q in ((86.6, 'D5'), (87.7, 'F5'), (88.8, 'A5'))]; at(93.6, 60); pad('slow', 0, 4.8, 'D3 Ab3 B3', 42, (20, 92, 50)); pad('bass', 0, 4.8, 'D1', 44, (20, 74, 40))
# it works; the light does not agree
at(98.4, 104); clock(0, 12.5, F, 52); theme('clar', 0, 60, 0, HAZ, .85); gliss(99.9, 'F4 A4 C5 F5', 50); at(105.6, 58); pad('choir', 0, 8.5, 'D3 A3 E4', 44, (30, 86, 40)); theme('box', .6, 46, 0, SAD, .78)
# the letter
at(114.4, 66); pad('strings', 0, 13, 'F3 C4 A4', 42, (20, 86, 50)); theme('violin', .4, 56, 0, WARM, .85); pad('trem', 10.2, 13.2, 'E4 F4', 32, (10, 82))
# one sentence
at(126.6, 56); pad('bass', 0, 8.6, 'D1', 44, (20, 78, 40)); pad('violin', 0, 3.4, 'A5', 30, (0, 72, 50)); theme('box', 2.3, 48, 0, NAG[:5], .6); slam(132.6, 62, 'D3 F3 Ab3'); at(133.0, 56); pad('slow', 0, 2.7, 'D3 F3 Ab3', 42, (40, 80, 20))
# the old books
at(135.9, 100); clock(0, 30, DM, 50); pad('bass', 0, 18, 'D1', 38, (20, 58, 60)); theme('harpsi', .6, 54, 0, SAD, .9); theme('bassoon', 15, 54, -1, SAD, .9); [tw(s, q, 50) for s, q in ((138.4, 'D5'), (142.0, 'F5'), (145.0, 'A5'), (148.9, 'D5'))]
# no clock in the room
at(154.4, 60); pad('bass', 0, 5.6, 'D1', 40, (20, 68, 20)); pad('violin', .5, 5.6, 'D6', 26, (0, 58, 20))
at(161.5, 56); pad('choir', 0, 9.2, 'D3 Eb3 A3', 44, (10, 84, 50)); pad('bass', 0, 9.2, 'D1', 48, (20, 78, 50)); heart(162.5, 8, 1.0, 46); at(165.4, 60); pad('trem', 0, 5.6, 'D4 Eb4 A4', 42, (10, 84, 20))
# Dr Pierce asks one thing
at(171.5, 66); pad('slow', 0, 9, 'D3 F3 A3', 42, (20, 82, 30)); theme('bassoon', .5, 56, -1, SAD[:6], .75); slam(179.0, 50)
# she opens her mouth: the tune starts, and cannot go on
at(180.5, 112); theme('clar', .4, 66, 0, NAG[:5], .9); at(183.1, 100); theme('clar', .2, 58, 0, NAG[:3], .8); at(185.0, 60); pad('violin', 0, 3, 'A5', 30, (0, 74, 20)); at(186.1, 60); n('clar', .1, 'A4', .5, 50)
# not one word
at(188.3, 54); pad('bass', 0, 11, 'D1', 38, (20, 66, 30)); pad('violin', 1, 5, 'A5', 26, (0, 60, 30)); at(194.0, 54); theme('cello', .3, 58, -1, SAD[:6], .7); slam(200.1, 46)
# this time she listens to the end: the watch's own tune, whole
at(200.9, 64); pad('strings', 0, 14, 'F3 C4 A4', 42, (20, 88, 50)); theme('box', .3, 54, 1, WARM, .75); theme('violin', 7, 58, 0, WARM, .78)
# she runs
slam(214.7, 96); at(214.8, 156); clock(0, 19, DM, 66); [n('timp', b, 'D2' if b % 2 == 0 else 'A2', .3, 56) for b in range(19)]; theme('strings', 0, 70, 0, DRK, 1.25); theme('horn', 8.5, 62, 0, NAG, 1.25)
at(222.45, 52); pad('violin', 0, 2.6, 'A5', 30, (10, 78, 40)); n('horn', .6, 'D4', 1.8, 44)
# a label at last
at(225.5, 72); pad('slow', 0, 10.4, 'Bb2 F3 D4', 42, (20, 86, 50)); theme('clar', 2.8, 56, 0, HAZ[:8], .75); theme('violin', 7, 54, 0, WARM[:3], .7)
# the chair, all night
at(234.5, 60); pad('strings', 0, 8.7, 'F3 C4 A4', 44, (30, 90, 40)); theme('violin', .3, 58, 0, WARM, .68); at(243.3, 54); pad('choir', 0, 4.6, 'D3 A3 E4', 40, (30, 74, 10)); theme('box', .3, 44, 1, WARM[:4], .42)
# (248.7: the watch stops, and everything with it)
at(252.0, 58); theme('box', .2, 50, 1, WARM, .62); pad('strings', 3.6, 9.6, 'F3 C4 A4', 44, (10, 98, 50)); at(258.4, 60); theme('violin', 0, 62, 0, WARM[:4], .7)
# the sum
at(262.3, 108); clock(0, 18, F, 52); theme('clar', .6, 58, 0, HAZ, .9); [tw(s, q, 56) for s, q in ((264.8, 'F5'), (267.2, 'A5'), (269.0, 'C6'), (270.3, 'F6'))]; at(272.8, 92); clock(0, 10, DM, 48); [(at(s, 72), n('bassoon', 0, q, .7, 72), n('timp', 0, 'D2', .5, 48)) for s, q in ((273.2, 'A2'), (276.4, 'D2'))]; at(279.5, 66); pad('strings', 0, 5.2, 'F3 C4 A4', 50, (30, 100, 40)); theme('violin', 0, 60, 0, WARM[:5], .68)
# the next bottle
at(284.7, 120); [n('harpsi', b * .5, ['D4', 'A3', 'F4', 'A3', 'E4', 'A3'][b % 6], .3, 54) for b in range(24)]; pad('bass', 0, 12, 'D1', 44, (30, 80, 50)); tw(286.9, 'D5 F5 A5', 56); slam(291.4, 90, 'D3 F3 A3'); n('bell', 0, 'D4', 4, 60); at(291.5, 60); pad('choir', 0, 5.2, 'D3 A3 F4', 48, (40, 96, 40)); theme('horn', .5, 58, 0, SAD[:5], .55)
# every bottle has a label
at(296.9, 60); pad('slow', 0, 7.0, 'F3 C4 A4', 42, (20, 84, 10)); theme('clar', .3, 54, 0, HAZ[:8], .6)
# end card
at(306.3, 60); pad('slow', 0, 5.6, 'D3 A3 F4', 44, (20, 78, 50)); theme('box', .4, 54, 0, NAG + [('G4', .5), ('D4', 2)], .8); at(312.0, 72); hit(76, ch='D3 F3 A3')
for i, s, v in [('slow', 'D2 A2 D3 F3 A3', 70), ('choir', 'D4 F4 A4', 54), ('bass', 'D1 D2', 72), ('bell', 'D4', 64)]:
    n(i, 0, s, 3.3, v, .004)
    if i != 'bell': swell(i, 0, 3.5, (95, 75, 0))
render(sys.argv[1])
