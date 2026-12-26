"""Score of the dark-side film. score.py OUT_DIR. The good film's theme comes back lower, slower and with a wrong note in it."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
SOUR = [('D4', 1.5), ('E4', .5), ('F4', 1), ('Ab4', 1), ('Bb4', 1.5), ('Ab4', .5), ('Eb4', 2), ('F4', 1.5), ('Eb4', .5), ('D4', 3)]
# six bars of gold land; a question
for i in range(6): at(.5 + i * .38); n('bell', 0, ['D4', 'F4', 'Ab4', 'A4', 'C#5', 'D5'][i], 1.6, 46 + 3 * i); n('timp', 0, 'D2', .3, 52 + 5 * i)
at(2.9, 66); pad('bass', 0, 4, 'D1 D2', 60, (20, 90, 60)); pad('slow', 0, 4.1, 'D2 A2 D3 F3', 56, (20, 85, 60)); theme('cello', .3, 66, -1, SOUR[:4]); swell('cello', 0, 4.2, (50, 100, 60))
at(6.5, 66); pad('slow', 0, 6, 'Bb1 F2 D3', 54, (50, 80, 40)); theme('box', .3, 58, 1, TH[:7], .85); pad('trem', 3, 3.2, 'D4 G#4', 38, (0, 80, 100))
# the card turns over, and turns upside down
at(12.3); hit(88); n('bell', 0, 'D4', 5, 78); pad('choir', 0, 2, 'D4 F4 A4', 66, (90, 100)); pad('choir', 2, 2.4, 'D4 F4 Ab4', 66, (100, 40)); pad('organ', 1.3, 3, 'D2 Ab2 D3', 54, (50, 100, 20))
for j, s in enumerate('D6 A5 F5 D5 Ab4 F4 D4 Ab3'.split()): n('harp', 1.4 + j * .1, s, 2, 60 - j)
# scales: a penny against the rent. Small dry works
at(16.0, 92); CH = ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3']; clock(0, 17.4, CH, 54); [n('bassoon', b, ['D2', 'Bb1', 'G1', 'A1'][b // 2 % 4], .5, 58) for b in range(0, 17, 2)]
theme('clar', 2, 60, 0, [('A4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5), ('D4', 1.5), ('F4', .5), ('E4', 1), ('C#4', 2)], 1, .85)
for i, s in enumerate('D5 E5 F5 G#5 A5'.split()): at(20.8 + .33 * i); n('celesta', 0, s, 1, 60); n('timp', 0, 'A2', .3, 34 + 4 * i)
at(23.65, 72); n('box', 0, 'F#5 A5', 2, 60); at(25.7, 72); n('bassoon', 0, 'Eb3', .5, 72); n('bassoon', .45, 'D3', .6, 72); at(26.2, 72); n('timp', 0, 'D2', 1, 92); n('piano', 0, 'D1 D2', 2, 78)
# the mirror: "it was only that once"
at(27.6, 60); pad('slow', 0, 4.4, 'G1 D2 Bb2', 52, (20, 75, 60)); theme('piano', .3, 52, 0, SOUR[:6], .7); pad('viola', 2, 2.4, 'D4 F4', 44, (0, 70, 90))
# a sheet without a name
at(32.0, 80); clock(0, 9.2, ['D2 A2 D3', 'D2 Ab2 D3'], 56); pad('trem', 0, 9.2, 'D4 F4', 40, (0, 60, 90)); theme('bassoon', 1, 66, -1, SOUR[:8], .9); [n('timp', b, 'D2', .5, 40) for b in (0, 4, 8)]
# rules struck out one by one
at(39.0, 72); pad('bass', 0, 8.4, 'D1', 56, (30, 80, 100)); pad('choir', 0, 8.4, 'D4 Eb4', 48, (0, 60, 100))
for s, q in [(40.6, 'A3'), (41.35, 'Ab3'), (42.1, 'G3')]: at(s); n('timp', 0, 'D2', .6, 80); n('piano', 0, q + ' ' + up(q, -1), 1.4, 72); n('pizz', 0, q, .4, 74)
at(43.0, 72); pad('trem', 0, 3.6, 'Eb4 A4', 48, (20, 110)); n('horn', 1.2, 'D3 Ab3', 2.4, 62)
# the pendulum answers both ways
at(46.0, 66); pad('slow', 0, 11, 'D2 A2 D3', 46, (40, 70, 60, 50)); [n('harp', b / 2, ['D3', 'A3', 'D4', 'F4'][b % 4] if b < 14 else ['F4', 'D4', 'Ab3', 'D3'][b % 4], 1, 50) for b in range(22)]; theme('box', 1, 54, 1, TH[:5]); theme('box', 7.4, 52, 1, SOUR[3:7]); n('celesta', 4, 'D6 F#6', 2, 48); n('celesta', 7.3, 'D6 F6', 2, 48); n('celesta', 10, 'D6 Ab6', 2, 50)
# the cane: a joke that is not funny
at(56.3, 96); clock(0, 9.4, ['D3 A3 D4', 'D3 F3 Ab3'], 54); theme('clar', 1, 60, 0, SOUR[:6], .8); at(62.35, 72); n('trem', 0, 'D5 Eb5', 1.05, 54); swell('trem', 0, 1.05, (40, 120))
at(63.25, 72); n('timp', 0, 'D2', 1, 104); n('bone', 0, 'D2 Ab2', .7, 84); n('piano', 0, 'D1 Ab1', 2, 84)
at(64.7, 150); waltz(0, 7, ['D2|F3 Ab3', 'G2|Bb3 Db4'], 60, True); pad('bass', 3, 4.6, 'D1 Eb1', 56, (0, 110))
# into the dream
at(67.75, 60); pad('slow', 0, 9, 'D2 A2 F3', 48, (20, 80, 90, 50)); pad('choir', 1.5, 7.6, 'D4 E4 Ab4', 58, (0, 110, 80, 40)); theme('box', .3, 50, 1, TH[:4]); pad('trem', 2, 7, 'D5 Eb5', 34, (0, 70, 60, 20)); [n('harp', 1.8 + j * .1, s, 1.4, 48 + j) for j, s in enumerate('D6 A5 F5 D5 A4 F4 D4 A3 F3 D3'.split())]
for s, q in [(71.0, 'D5 G#5'), (73.5, 'C#5 G5'), (75.0, 'Bb4 E5')]: at(s, 60); n('bell', 0, q.split()[0], 4, 54); n('celesta', 0, q, 2, 62)
# gold in front of the mirror
at(77.0, 72); clock(0, 4.6, ['D3 F3 A3', 'D3 F3 Ab3'], 44, 'harp'); pad('viola', 0, 5, 'D4 F4', 44, (20, 70, 50)); at(80.9, 72); pad('strings', 0, 3.2, 'D3 Ab3 D4 F4', 60, (10, 110, 60)); theme('violin', .2, 58, 1, [('D4', .8), ('Eb4', .8), ('D4', 1.4)]); n('timp', 2.2, 'D2', 1, 60)
# the cold, which he smiles away
at(84.75, 60); pad('violin', 0, 5, 'D6 Eb6', 44, (100, 50, 80, 20)); pad('trem', 0, 5, 'A5 Bb5', 40, (110, 40, 90, 10)); n('piano', 0, 'D1', 3, 70); [n('timp', b, 'D2', .5, 40 + 3 * j) for j, b in enumerate((1, 1.3, 2, 2.3, 3, 3.3, 4, 4.3))]; pad('choir', 1, 4, 'D3 Eb3 A3', 60, (0, 110, 40)); pad('bass', 1, 4, 'D1 Eb1', 66, (10, 115, 30))
at(89.8, 72); n('box', 0, 'F#5', 1.6, 58); n('box', .6, 'D5', 1.6, 54); pad('slow', 0, 2.6, 'D2 A2 F#3', 44, (0, 70, 50))
# tails, tails, tails
at(92.0, 100); clock(0, 14, ['D3 A3 D4', 'D3 Ab3 D4'], 48, 'harp'); pad('trem', 0, 14, 'D4 G#4', 38, (10, 60, 90, 110))
for i, s in enumerate((95.0, 97.0, 98.9)): at(s, 72); n('timp', 0, 'D2', .8, 78 + 8 * i); n('piano', 0, ['D2 A2', 'D2 Ab2', 'D1 Eb1 D2'][i], 1.6, 74 + 7 * i); n('bell', 0, ['A4', 'Ab4', 'D4'][i], 2, 46 + 5 * i)
at(100.5, 72); n('bassoon', 0, 'F2', .6, 60); n('bassoon', .7, 'D2', 1, 60)
# he stands up
at(102.5, 60); pad('organ', 0, 6.2, 'D1 D2 Ab2', 60, (10, 90, 115)); pad('bass', 0, 6.2, 'D1', 70, (30, 115)); pad('slow', .5, 5.6, 'D2 Ab2 Eb3', 58, (0, 110)); [n('timp', b * .5, 'D2', .4, 36 + 5 * b) for b in range(12)]; pad('bone', 3.2, 2.8, 'D2 Ab2', 66, (20, 120))
# Spirit Vision: a man with no colour
at(108.85, 60); n('piano', 0, 'D1 D2', 4, 84); pad('choir', 0, 6.4, 'D4 A4 E5', 60, (30, 105, 90, 60)); pad('choir', 2.8, 3.6, 'Eb4 Ab4', 62, (0, 120)); pad('slow', 0, 6.4, 'D2 A2 E3', 52, (30, 90, 70)); [n('harp', .2 + j * .2, 'D4 A4 E5 A5'.split()[j % 4], 1, 48 - j) for j in range(14)]; pad('bass', 2.8, 3.6, 'D1 Eb1', 74, (0, 125)); at(113.7, 60); n('timp', 0, 'D2', 2, 104); n('bone', 0, 'D2 Ab2', 1.6, 80); n('trem', 0, 'D5 Eb5', 1.6, 64); swell('trem', 0, 1.6, (120, 60))
# whispers: his own words
at(115.3, 66); pad('trem', 0, 9.9, 'D4 Eb4', 48, (30, 60, 80, 125)); pad('violin', 2, 7.8, 'A5 Bb5', 42, (0, 60, 115)); [n('timp', b * .5, 'D2', .3, 44 + 2 * b) for b in range(18)]; pad('bone', 6, 3.9, 'D2 Eb2', 66, (0, 122)); pad('choir', 4, 5.9, 'D3 Eb3 Ab3', 66, (0, 122)); theme('box', .5, 50, 1, SOUR[:6]); at(119.75, 72); n('piano', 0, 'D1 Eb1 A5 Bb5', 2, 86); at(121.9, 72); n('timp', 0, 'D2', 1, 108); n('horn', 0, 'D3 Ab3 Eb4', 2.6, 84)
# the candle is out (nothing), then one right question
at(125.3, 60); pad('bass', 0, 2.4, 'D1', 54, (0, 70, 50)); at(127.8, 60); pad('bass', 0, 7, 'D1 D2', 52, (40, 70, 95)); theme('box', .4, 58, 1, TH[:3]); [n('harp', 1.6 + j * .5, ['D3', 'A3', 'D4', 'F4'][j % 4], 1, 46 + 2 * j) for j in range(8)]; theme('cello', 2, 66, -1, TH[:4], .8); swell('cello', 2, 6, (30, 105))
at(132.4, 60); pad('strings', 0, 2.5, 'D3 A3 D4 F#4', 70, (20, 122)); pad('choir', .8, 1.7, 'D4 F#4 A4', 66, (0, 120)); [n('harp', j * .11, s, 1.4, 56 + 2 * j) for j, s in enumerate('D3 A3 D4 F#4 A4 D5 F#5 A5 D6'.split())]; n('timp', 1, 'D2', 1, 88)
# 134.8 to 137.6: held silence. Dawn
at(137.6, 60); pad('slow', 0, 8.6, 'D2 A2 F#3', 44, (0, 70, 60, 40)); theme('violin', .4, 56, 0, [('F#5', 2), ('E5', 1), ('D5', 2.6)]); swell('violin', 0, 6, (20, 80, 20)); at(144.5, 60); n('piano', 0, 'D1 Eb1', 2, 56); pad('trem', 0, 1.7, 'D5 Eb5', 38, (0, 90, 40))
# whoever picks the question
at(146.25, 66)
for b, c, d in [(0, 'D2 A2 F3 D4', 2.7), (2.7, 'Bb1 F2 D3 Bb3', 2.7), (5.4, 'G1 D2 Bb2 G3', 2.7), (8.1, 'A1 E2 C#3 A3', 2.9)]: n('slow', b, c, d * 1.03, 62, .02); n('bass', b, c.split()[0], d, 58)
swell('slow', 0, 11, (40, 95, 105, 60)); theme('cello', .2, 74, 0, TH[:11], .84); swell('cello', 0, 11, (60, 105, 115, 60)); pad('choir', 5, 6, 'D4 F4 A4', 54, (0, 100, 40)); at(153.6, 66); n('bell', 0, 'D4', 5, 74); n('timp', 0, 'D2', 1.4, 76)
# a knock, and a smile
at(156.4, 60); pad('viola', 0, 2.2, 'D4 F4', 40, (0, 60, 40)); at(159.4, 60); pad('trem', 0, 2.3, 'D4 G#4', 44, (20, 110)); [n('timp', .1 + j * .27, 'D2', .2, 44 + 4 * j) for j in range(8)]; at(161.75, 88); n('box', 0, 'F#5', 1, 66); n('box', .33, 'A5', 1, 66); n('box', .66, 'D6', 1.4, 68); n('bassoon', 1, 'Ab2', .8, 64)
# next bottle and its card
at(163.1, 72); [n('box', .2 + .6 * j, s, 1.5, 56) for j, s in enumerate('D5 F5 Ab5'.split())]; pad('trem', 1.6, 3.4, 'D4 G#4', 44, (0, 115)); [n('timp', 2.6 + j * .2, 'A2', .2, 34 + j * 6) for j in range(11)]
at(167.25, 72); hit(108, ch='D3 F3 Ab3'); n('bell', 0, 'D4', 5, 84); n('choir', 0, 'D4 F4 Ab4 D5', 3.2, 86); swell('choir', 0, 3.4, (120, 80, 20)); at(168.3, 176); waltz(0, 11.6, ['D2|F3 A3', 'D2|F3 Ab3', 'G2|Bb3 D4', 'A2|C#4 G4'], 60, True); [n('accord', b, s + ' ' + up(s, 1), d * .95, 60) for b, s, d in [(0, 'A4', 2), (2, 'Bb4', 1), (3, 'Ab4', 2), (5, 'F4', 1), (6, 'G4', 1), (7, 'Bb4', 1), (8, 'D5', 1), (9, 'C#5', 2.4)]]
# end card
at(172.25, 72)
for i, s, v in [('slow', 'D2 A2 D3 F3 A3 D4', 84), ('choir', 'D4 F4 A4', 70), ('bass', 'D1 D2', 84), ('organ', 'D2 A2 D3', 58), ('bell', 'D4', 66)]:
    n(i, 0, s, 7.4, v, .004)
    if i != 'bell': swell(i, 0, 8, (95, 90, 55, 0))
[n('box', b, s, 3, 56) for b, s in [(1, 'D5'), (2, 'E5'), (2.6, 'F5'), (3.4, 'Ab5'), (4.8, 'D6')]]
render(sys.argv[1])
