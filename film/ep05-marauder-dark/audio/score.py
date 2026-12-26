"""Score of the dark Marauder film. score.py OUT_DIR. Mira's tune in D minor sours as she does; the old man's watch is still a music box in D major; two little bells close it."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
MIRA = [('A4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5), ('G#4', .5), ('A4', 1.5), ('D5', .5), ('C#5', .5), ('A4', .5), ('F4', .5), ('E4', 2)]
SOUR = [('A4', .5), ('Bb4', .5), ('Ab4', .5), ('F4', .5), ('G4', .5), ('Ab4', 1.5), ('Eb5', .5), ('D5', .5), ('Ab4', .5), ('F4', .5), ('Eb4', 2)]
WIFE = [('F#5', 1), ('A5', 1), ('D6', 1), ('C#6', 1.5), ('B5', .5), ('A5', 1), ('G5', 1), ('F#5', 1), ('E5', 1), ('F#5', 3)]
HE = ['D3 F3 A3', 'D3 F3 A3', 'G2 Bb2 D3', 'A2 C#3 E3']; BAD = ['D3 F3 Ab3', 'Eb3 G3 Bb3', 'D3 F3 Ab3', 'Db3 E3 G3']
def sneak(b0, b1, ch=HE, v=54):
    clock(b0, b1, ch, v); b = b0
    while b < b1 - .5: n('bassoon', b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
# her shadow works while she smiles
at(.2, 84); sneak(0, 11.4, v=46); theme('clar', .5, 58, 0, MIRA); pad('trem', 6, 6, 'D4 Eb4', 38, (0, 60, 115))
for s, q in [(2.4, 'D5'), (3.8, 'F5'), (5.1, 'G#5'), (6.4, 'A5')]: at(s, 72); n('harp', 0, q, 1, 66); n('celesta', .05, up(q, 1), 1, 50)
at(7.3, 60); n('timp', 0, 'D2', 1.4, 86); pad('choir', 0, 1.7, 'D3 Ab3 Eb4', 58, (40, 110, 80))
at(9.1); hit(88); n('bell', 0, 'D4', 4, 74); at(10.0, 72); [n('harp', j * .09, s, 2, 62) for j, s in enumerate('A3 D4 F4 Ab4 D5 F5 Ab5 D6'.split())]; at(10.75, 72); hit(74, ch='D3 Ab3 Eb4')
# the tooth, tomorrow
at(12.2, 63); pad('slow', 0, 9, 'D2 A2 F3', 42, (20, 70, 50)); theme('box', 1.2, 48, 0, [('F5', 1), ('A5', 1), ('Ab5', 2)]); at(13.3, 72); n('celesta', 0, 'D6 A6', 2, 58); at(17.0, 63); theme('clar', 0, 52, 0, MIRA[:6], .9)
# five more: a comic waltz
at(21.3, 132); waltz(0, 27, ['D2|F3 A3', 'G2|Bb3 D4', 'A2|C#4 G4', 'D2|F3 A3'], 54, True)
for s, q in [(25.4, 'D5'), (26.95, 'E5'), (28.45, 'F5'), (29.75, 'G#5'), (31.05, 'A5')]: at(s, 72); n('celesta', 0, q, 1, 70); n('pizz', 0, up(q, -1), .4, 84)
at(32.2, 72); n('bassoon', 0, 'Bb2', .4, 72); n('bassoon', .5, 'A2', .9, 72); at(34.0, 72); n('pizz', 0, 'D5', .3, 70); n('pizz', .6, 'Ab4', .3, 70); n('bassoon', 1.4, 'D2', .5, 74)
# the potion's temper
at(36.2, 104); clock(0, 14, ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3'], 52); theme('horn', 1, 58, 0, [('D4', 1), ('F4', 1), ('A4', 2), ('G4', 1), ('F4', 1), ('E4', 3)]); at(40.9, 72); n('celesta', 0, 'A5 D6', 1.5, 60)
at(44.1, 104); clock(0, 6.5, BAD, 60); pad('trem', 0, 4, 'D4 Ab4', 48, (20, 120)); pad('bone', 2.6, 2.6, 'D2 Ab2', 66, (40, 120)); at(46.15); hit(98, ch='D3 Ab3 Eb4')
# the sum
at(48.5, 80); [n('harp', b * .5, ['D4', 'A4', 'E5', 'F5'][b % 4], 1, 46) for b in range(12)]; pad('slow', 0, 6, 'D2 A2 F3', 40, (20, 70, 50)); at(53.3, 72); n('celesta', 0, 'D5 A5', 1, 66); n('celesta', .3, 'E5 B5', 1, 66)
at(54.9, 92); [n('pizz', a * .25, s, .4, 60 + 3 * a) for a, s in enumerate('D4 F4 A4 D5 F5 A5 D6 F6'.split())]; pad('strings', 0, 5, 'D3 A3 D4 F#4', 56, (30, 100, 60)); theme('clar', 1.5, 56, 0, MAJ[:4], .8)
# three excuses, each harder
at(58.7, 100); pad('trem', 0, 2.4, 'D4 F4', 36, (10, 80))
for s, c, v in [(60.3, 'D3 F3 A3', 62), (62.2, 'Eb3 G3 Bb3', 76), (64.5, 'D3 Ab3 Eb4', 96)]: at(s); hit(v, ch=c); at(s, 116); clock(1, 3.4, [c], 56)
# she enjoys it: the tune as a strut
at(67.1, 116); clock(0, 21, HE, 62); [n('bassoon', b, ['D2', 'A2', 'G2', 'A2'][b // 2 % 4], .4, 64) for b in range(0, 21, 2)]; theme('clar', 1, 74, 0, MIRA + MIRA[:8], .98); theme('violin', 11, 60, 1, MIRA[:8], .98); pad('strings', 8, 13, 'D3 F3 A3', 46, (20, 105))
at(71.0, 72); n('harp', 0, 'D5 A5', 1, 66); at(72.8, 72); n('harp', 0, 'E5 B5', 1, 66); at(74.9, 72); n('harp', 0, 'F5 C6', 1, 70)
# no faces left
at(78.1, 58); pad('choir', 0, 6, 'D3 Ab3 D4', 62, (20, 100, 60)); clock(0, 6, BAD, 46, 'harp'); theme('clar', .5, 54, -1, SOUR[:7], 1.1); [n('timp', b, 'D2', .5, 58) for b in range(6)]
# the count, and three ticks
at(84.7, 108); clock(0, 7.6, BAD, 52); pad('trem', 4, 4.2, 'D4 Eb4', 42, (0, 110)); at(91.4, 60); theme('box', 0, 64, 0, WIFE[:4], .95); pad('bass', 0, 5.6, 'D1', 50, (0, 80, 40)); at(94.4, 60); pad('trem', 0, 2.8, 'D4 G#4', 40, (0, 80))
# no price, but worth: the box over a falling bass
at(97.8, 58); pad('slow', 0, 8, 'D2 A2 F#3', 48, (20, 90, 100, 60)); theme('box', 1.6, 54, 0, WIFE[:5], .8); theme('cello', 3.6, 72, -1, [('F#4', 1), ('F4', 1), ('E4', 1), ('Eb4', 1), ('D4', 1.4)]); swell('cello', 3.6, 8.4, (60, 112, 40))
# the wrong man
at(106.4, 88); clock(0, 7, ['D3 F3 A3', 'D3 F3 Ab3'], 48); theme('horn', 0, 62, 0, [('D4', 1.5), ('F4', .5), ('A4', 2), ('Ab4', 2)]); at(107.6, 72); n('timp', 0, 'D2', 1, 72); at(111.9, 58); pad('strings', 0, 3.6, 'D3 Ab3 D4 F4', 58, (20, 110, 40))
at(115.6, 112); sneak(0, 8.2, BAD, 56); at(120.15); hit(100, ch='D3 Ab3 Eb4'); at(120.8, 72); n('bassoon', 0, 'D2', 1.4, 76)
# stealing it back: the same tune, in earnest
at(123.1, 126); clock(0, 25, ['D3 F3 A3', 'Bb2 D3 F3', 'F3 A3 C4', 'C3 E3 G3'], 62); [n('timp', b, 'D2' if b % 4 == 0 else 'A2', .3, 54) for b in range(0, 25, 2)]; [pad('strings', b, 6.2, c, 64, (70, 112, 80)) for b, c in [(0, 'D3 A3 D4 F4'), (6, 'Bb2 F3 D4'), (12, 'F3 A3 C4 F4'), (18, 'C3 G3 E4')]]; theme('horn', 2, 76, 0, TH[:8], 1); theme('violin', 14, 74, 1, TH[7:], 1); [n('harp', b, ['D5', 'F5', 'A5', 'D6'][b % 4], .6, 50) for b in range(25)]
# do not ask
at(135.4, 92); n('pizz', 0, 'D3', .4, 66); at(136.85, 72); n('celesta', 0, 'D6 F#6 A6', 2, 74); n('bell', 0, 'D5', 3, 60); at(138.0, 72); n('bassoon', 0, 'A2', .4, 70); n('bassoon', .5, 'G#2', .4, 68); n('bassoon', 1, 'D2', 1, 74)
# two names
at(140.7, 56); pad('slow', 0, 8.2, 'D2 A2 F3', 50, (20, 85, 100, 30)); theme('violin', .6, 62, 0, [('A4', 1.5), ('D5', 1.5), ('C#5', 1), ('A4', 2.6)]); swell('violin', .6, 7.2, (50, 105, 30)); at(146.8, 60); n('box', 0, 'A5', 1, 56); n('box', .7, 'F5', 2, 56)
# the pillow; the apology
at(149.9, 60); pad('viola', 0, 3.8, 'D4 F4', 40, (10, 70, 30)); theme('box', .4, 46, 0, WIFE[:3]); at(153.9, 92); clock(0, 9, ['D3 F#3 A3', 'G2 B2 D3', 'A2 C#3 E3', 'D3 F#3 A3'], 48); theme('clar', 1, 58, 0, MAJ[:5], .9); at(158.6, 72); n('celesta', 0, 'D5 F#5 A5', 1.4, 60); at(159.8, 60); pad('trem', 0, 2.6, 'D4 Eb4', 40, (0, 90))
# not theft
at(162.4, 60); pad('bass', 0, 6.8, 'D1', 52, (10, 80, 110)); theme('clar', .5, 56, -1, SOUR, .8); pad('choir', 3, 3.8, 'D3 F3 Ab3', 54, (0, 105)); at(165.6, 60); n('celesta', 0, 'Ab5 D6', 2, 54)
# one pair of hands
at(169.5, 63)
for b, c, d in [(0, 'D2 A2 F#3 D4', 2.6), (2.6, 'Bb1 F2 D3 Bb3', 2.6), (5.2, 'G1 D2 Bb2 G3', 2.6), (7.8, 'A1 E2 C#3 A3', 2.6)]: n('slow', b, c, d * 1.03, 60, .02); n('bass', b, c.split()[0], d, 54)
swell('slow', 0, 10.4, (40, 95, 112, 30)); theme('cello', .2, 72, 0, TH[:8], .88); swell('cello', 0, 10, (60, 112, 40)); at(174.5, 72); n('bell', 0, 'D4', 4, 66)
# the bells
at(179.7, 63); pad('slow', 0, 7.4, 'D2 A2', 38, (20, 65, 20)); theme('box', .5, 50, 0, [('F5', 1), ('A5', 1), ('D6', 1), ('C#6', 2)])
# gone: nearly silence
at(188.0, 60); pad('violin', 0, 4, 'A5', 34, (0, 60, 40)); at(191.8, 60); n('harp', 0, 'D4', 2, 54); n('harp', .9, 'Eb4', 2, 54); at(194.8, 60); n('timp', 0, 'D2', 1.6, 90); pad('choir', 0, 2.3, 'D3 Eb3 Ab3', 60, (110, 30))
# the excuses run on by themselves; the next bottle
at(197.4, 120); sneak(0, 8.4, HE, 56); theme('clar', 0, 70, 0, MIRA[:8], .95); [(at(s, 72), n('celesta', 0, q, .8, 62)) for s, q in [(198.1, 'D5'), (198.9, 'F5'), (199.7, 'A5'), (200.5, 'C#6')]]
at(201.85, 72); hit(104); n('bell', 0, 'D4', 5, 80); n('choir', 0, 'D4 F4 A4 D5', 3, 80); swell('choir', 0, 3.2, (118, 80, 20)); at(202.9, 116); sneak(0, 6.4, v=60); theme('accord', 0, 60, 0, SOUR[:8], .9); theme('clar', 0, 66, 1, SOUR[:8], .9)
at(206.55, 72)
for i, s, v in [('slow', 'D2 A2 D3 F3 A3 D4', 82), ('choir', 'D4 F4 A4', 68), ('bass', 'D1 D2', 82), ('organ', 'D2 A2 D3', 54), ('bell', 'D4', 66)]:
    n(i, 0, s, 7.2, v, .004)
    if i != 'bell': swell(i, 0, 7.8, (95, 90, 55, 0))
[n('box', b, s, 3, 56) for b, s in [(1, 'F5'), (2, 'A5'), (3, 'D6'), (4.6, 'C#6'), (5.4, 'D6')]]
render(sys.argv[1])
