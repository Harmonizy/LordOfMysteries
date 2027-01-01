"""Score of the Marauder film. score.py OUT_DIR. A tiptoe heist in D minor: plucked strings, clarinet, celesta; the old man's watch is a music box in D major."""
import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../lib')); from orchestra import *
MIRA = [('A4', .5), ('Bb4', .5), ('A4', .5), ('F4', .5), ('G#4', .5), ('A4', 1.5), ('D5', .5), ('C#5', .5), ('A4', .5), ('F4', .5), ('E4', 2)]
WIFE = [('F#5', 1), ('A5', 1), ('D6', 1), ('C#6', 1.5), ('B5', .5), ('A5', 1), ('G5', 1), ('F#5', 1), ('E5', 1), ('F#5', 3)]
HE = ['D3 F3 A3', 'D3 F3 A3', 'G2 Bb2 D3', 'A2 C#3 E3']
def sneak(b0, b1, ch=HE, v=54):
    clock(b0, b1, ch, v); b, k = b0, 0
    while b < b1 - .5: n('bassoon', b, ch[int((b - b0) // 2) % len(ch)].split()[0], .4, v + 2); b += 2
# the walk-past, the dark, the riches, the worthless watch
at(.3, 104); sneak(0, 6.3); theme('clar', 1, 64, 0, MIRA[:6]); at(2.0, 72); n('harp', 0, 'D5', 1, 60); n('celesta', .1, 'A5 D6', 1.4, 62)
at(4.0, 60); pad('trem', 0, 1.7, 'D4 A4', 44, (20, 90)); pad('choir', 1.5, 2.2, 'D4 F4 A4', 58, (0, 95, 50)); [n('celesta', 1.6 + j * .16, s, .8, 50) for j, s in enumerate('D5 F5 A5 D6 F6 D6 A5 F5'.split())]
at(7.75, 88); pad('strings', 0, 2.7, 'D3 A3 D4 F4', 68, (60, 115)); theme('horn', 0, 66, 0, [('D4', .75), ('F4', .25), ('A4', 1.6)]); at(9.75, 72); n('bassoon', 0, 'F2', .4, 74); n('bassoon', .5, 'E2', .4, 70); n('bassoon', 1, 'D2', 1.2, 70); at(11.2, 72); n('box', 0, 'F#5 A5', 2.2, 60)
at(13.1); hit(86); n('bell', 0, 'D4', 4, 74); [n('harp', .9 + j * .1, s, 2, 60 - j) for j, s in enumerate('D6 A5 F5 D5 A4 F4 D4 A3'.split())]
# Mira; the bitter blue potion; four ingredients
at(15.6, 104); sneak(0, 8.4); theme('clar', .3, 66, 0, MIRA); pad('viola', 0, 8.4, 'F4 A4', 40, (20, 70, 40))
at(20.5, 72); pad('slow', 0, 5.6, 'D2 A2 F3', 50, (20, 80, 60)); [n('harp', j * .5, ['D4', 'A4', 'E5', 'F5'][j % 4], 1, 48) for j in range(10)]; at(25.8, 72); n('bassoon', 0, 'Eb3', .4, 76); n('bassoon', .4, 'D3', .3, 72); n('trem', 0, 'D5 Eb5', 1, 50)
at(27.2, 84); clock(0, 12.6, ['D3 F3 A3', 'C3 E3 G3', 'Bb2 D3 F3', 'A2 C#3 E3'], 50, 'harp')
for s, q in [(28.35, 'D5 A5'), (29.65, 'E5 B5'), (31.5, 'Bb4 E5'), (34.0, 'C#5 G5')]: at(s, 72); n('celesta', 0, q, 1.6, 64); n('bell', 0, q.split()[0], 2, 46)
# nine nails
at(36.55, 126); waltz(0, 12, ['D2|F3 A3', 'G2|Bb3 D4', 'A2|C#4 G4', 'D2|F3 A3'], 58, True); theme('clar', 0, 66, 1, [('A4', 1), ('A4', .5), ('G#4', .5), ('A4', 1), ('Bb4', 1), ('A4', .5), ('G4', .5), ('F4', 1), ('E4', 1), ('F4', .5), ('G4', .5), ('E4', 1), ('D4', 2)], 1, .7)
# the client: her watch
at(42.6, 63); pad('slow', 0, 8, 'D2 A2 F#3', 46, (20, 75, 60, 40)); theme('box', .3, 58, 0, WIFE[:6]); theme('cello', 3, 58, -1, [('F#4', 1.5), ('E4', .5), ('D4', 2.4)]); swell('cello', 3, 8, (40, 95, 40)); at(48.7, 72); [n('celesta', j * .2, s, .6, 48) for j, s in enumerate('A5 B5 C#6 D6 E6'.split())]
at(51.0, 80); n('bassoon', 0, 'D3', .4, 70); n('bassoon', .5, 'Ab2', .4, 70); n('bassoon', 1, 'D3', .4, 70); n('bassoon', 1.5, 'Eb3', 1, 72); at(53.5, 66); pad('trem', 0, 4, 'D4 Ab4', 44, (10, 80, 50)); n('box', .6, 'F#5', 1.5, 54); n('timp', 1.4, 'D2', 1, 60)
# why not just walk in
at(57.85, 112); clock(0, 12, ['D3 A3 D4', 'D3 F3 A3'], 60); [n('timp', b, 'D2', .4, 64) for b in range(0, 12, 2)]; theme('horn', 0, 62, 0, [('D4', 1), ('D4', .5), ('E4', .5), ('F4', 1), ('A4', 1.5), ('F4', .5), ('D4', 1.6)]); at(64.2, 72); pad('bass', 0, 3, 'D1 Ab1', 58, (0, 110)); at(66.95, 72); hit(104)
# three nights
at(69.0, 76); pad('slow', 0, 9, 'D2 A2 D3', 42, (20, 70, 60)); clock(0, 9, ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3'], 42, 'harp'); theme('clar', 1, 54, 0, TH[:6], .9); pad('choir', 0, 9, 'D4 A4', 36, (0, 60, 30))
at(76.3, 100); sneak(0, 9.8, v=50); [(at(s, 72), n('celesta', 0, q, 1, 58)) for s, q in [(76.6, 'D5'), (76.85, 'F5'), (77.1, 'A5'), (78.4, 'G#4 D5'), (80.5, 'A5 E5')]]
# hands
at(83.0, 100); pad('trem', 0, 4.8, 'D4 F4', 40, (20, 105)); clock(0, 4.8, ['D3 F3 A3'], 48)
for s, q in [(86.1, 'D4 A4 D5'), (86.6, 'F4 C5 F5'), (87.1, 'A4 E5 A5')]: at(s, 72); n('harp', 0, q, 1, 84); n('pizz', 0, q, .4, 88); n('celesta', 0, up(q, 1), .8, 60)
at(88.05, 100); n('bassoon', 0, 'D3', .4, 66); n('bassoon', .75, 'C#3', .4, 64); n('bassoon', 1.5, 'C3', .4, 62); n('bassoon', 2.25, 'B2', 1, 60)
# eyes
at(90.6, 60); pad('bass', 0, 4.2, 'D1', 52, (0, 80, 60)); pad('violin', 1, 3.2, 'A5 Bb5', 36, (0, 70)); at(94.7, 60); pad('strings', 0, 5.4, 'D3 A3 D4 E4', 56, (20, 105, 70, 30)); [n('harp', j * .1, s, 1.4, 54) for j, s in enumerate('D3 A3 D4 E4 A4 D5 E5 A5'.split())]; n('celesta', 2.6, 'D6 E6', 2, 52); [n('celesta', 3.4 + j * .22, 'A6', .3, 40) for j in range(3)]
# the sense, and the compass that cannot say where
at(100.3, 60); pad('choir', 0, 5.2, 'D4 A4 E5', 54, (10, 100, 50)); [n('bell', b, q, 2.4, 50) for b, q in [(.6, 'D4'), (1.9, 'A4'), (3.2, 'E5')]]; [n('harp', .6 + j * .3, ['D4', 'A4', 'E5', 'A5'][j % 4], 1, 48) for j in range(14)]
at(105.8, 108); [n('pizz', b, q, .4, 66) for b, q in zip((0, 1.2, 2.4, 3.4, 4.4, 5.2, 5.9, 6.4), 'D4 G#4 C#4 G4 Bb3 E4 F#4 C5'.split())]; pad('trem', 4, 5.6, 'D4 Eb4 A4', 42, (0, 100)); n('bassoon', 4.7, 'Ab2', 1, 62)
# everything shouts at once
at(111.3, 116); clock(0, 7, ['D3 Ab3 D4', 'Eb3 A3 Eb4'], 56); [n('celesta', b * .5, ['D6', 'Eb6', 'A5', 'Ab6', 'F6', 'B5'][b % 6], .4, 44 + b) for b in range(14)]; pad('trem', 0, 7, 'D5 Eb5 A5', 46, (10, 122)); at(114.9, 116); [n('harpsi', j * .25, ['D4 Eb4', 'A4 Bb4', 'F5 E5', 'C5 B4'][j % 4], .3, 74) for j in range(16)]; [n('bone', j, ['D3 Ab3', 'Eb3 A3'][j % 2], .5, 66) for j in range(4)]
# the tooth
at(117.5, 88); sneak(0, 5.2, ['D3 F3 A3', 'D3 F3 Ab3'], 46); at(121.5, 72); n('bell', 0, 'D5', 3, 74); n('celesta', 0, 'D6 F#6 A6', 2, 74); at(123.3, 72); n('bassoon', 0, 'Bb2', .5, 72); n('bassoon', .6, 'A2', .5, 70); n('bassoon', 1.2, 'Ab2', .5, 68); n('bassoon', 1.8, 'G2', 1.3, 66)
# the silent watch: the music box comes back when the noise goes
at(126.3, 60); pad('trem', 0, 3.4, 'D5 A5', 36, (80, 0)); at(129.9, 63); theme('box', 0, 60, 0, WIFE[:3]); pad('slow', 0, 3.2, 'D2 A2 F#3', 44, (0, 75))
at(133.1, 60); pad('slow', 0, 4.4, 'D2 A2 D3', 44, (60, 30, 90)); at(135.3, 60); n('harp', 0, 'D4 A4 D5', 2, 64)
# the swap: only a pulse under the coins
at(138.0, 96); clock(0, 14.6, ['D3 A3 D4', 'D3 F3 A3'], 42); pad('viola', 0, 15, 'D4 F4', 36, (10, 60, 90))
for s, q in [(141.2, 'D5'), (142.2, 'E5'), (143.2, 'F5'), (146.5, 'G#5')]: at(s, 72); n('celesta', 0, q, 1.4, 62)
at(147.3, 72); pad('trem', 0, 2.4, 'D4 G#4', 48, (20, 120))
# he wakes
at(149.4); hit(100, ch='D3 Ab3 Eb4'); at(150.6, 60); pad('trem', 0, 3.5, 'D5 Eb5', 50, (60, 80, 125)); pad('bone', .5, 3, 'D2 Ab2', 60, (10, 115)); [n('timp', b * .33, 'D2', .25, 50 + 3 * b) for b in range(11)]
# click, click: nothing. Then why
at(154.75, 72); n('bassoon', 0, 'D3', .3, 66); at(155.6, 60); pad('slow', 0, 2.8, 'D2 A2', 44, (20, 70)); at(158.35, 104); hit(74); sneak(0, 8.3, v=58); theme('clar', 0, 70, 0, MIRA)
at(163.4, 76); pad('strings', 0, 7.8, 'D3 A3 D4 F4', 60, (30, 105, 110, 60)); theme('cello', 0, 74, 0, TH[:8], .9); swell('cello', 0, 8, (60, 110, 80)); [n('harp', 1 + j * .7, ['D4', 'F4', 'A4', 'D5', 'E5', 'F5'][j], 1, 62) for j in range(6)]; n('timp', 6.2, 'D2', 1, 60)
# paid
at(170.0, 92); [n('celesta', j * .5, s, .8, 54) for j, s in enumerate('D5 F#5 A5 D6'.split())]; clock(3, 12, ['D3 F#3 A3', 'G2 B2 D3', 'A2 C#3 E3', 'D3 F#3 A3'], 46); theme('clar', 4, 58, 0, MAJ[:6], .8); [n('timp', 5 + i * .46, 'A2', .2, 32 + 3 * i) for i in range(6)]
# the lid
at(178.5, 60); pad('slow', 0, 2, 'A1 E2 G3', 40, (0, 60)); at(180.6, 60); theme('box', 0, 64, 0, WIFE); pad('slow', 0, 9, 'D2 A2 F#3 D4', 52, (20, 90, 105, 80, 30)); pad('violin', 3, 6.2, 'F#4 A4', 46, (0, 95, 40)); theme('cello', 5.2, 70, -1, [('D5', 1), ('C#5', .5), ('B4', .5), ('A4', 1.8)]); swell('cello', 5, 9.2, (50, 110, 20))
# the scales
at(190.0, 92); clock(0, 25, ['D3 F3 A3', 'Bb2 D3 F3', 'G2 Bb2 D3', 'A2 C#3 E3'], 50); [n('bassoon', b, ['D2', 'Bb1', 'G1', 'A1'][b // 2 % 4], .5, 54) for b in range(0, 25, 2)]
for s, q in [(192.75, 'D5 A5'), (193.6, 'F5 C6'), (195.1, 'A5 E6')]: at(s, 72); n('celesta', 0, q, 1.2, 66); n('harp', 0, q, 1, 60)
for s, q in [(197.65, 'D3 Ab2'), (199.35, 'C3 Gb2'), (201.75, 'Bb2 E2')]: at(s, 72); n('bassoon', 0, q, .9, 72); n('timp', 0, 'A2', .5, 60)
at(205.0, 72); pad('strings', 0, 5, 'D3 A3 D4 F#4', 62, (10, 110, 60)); at(206.85, 72); n('bell', 0, 'D4', 4, 70); n('timp', 0, 'D2', 1, 78); [n('harp', j * .1, s, 1.6, 62) for j, s in enumerate('D3 A3 D4 F#4 A4 D5 F#5 A5'.split())]
# whose is it
at(209.6, 66)
for b, c, d in [(0, 'D2 A2 F3 D4', 2.6), (2.6, 'Bb1 F2 D3 Bb3', 2.6), (5.2, 'D2 A2 F#3 D4', 3.4)]: n('slow', b, c, d * 1.03, 60, .02); n('bass', b, c.split()[0], d, 56)
swell('slow', 0, 8.8, (40, 95, 110, 40)); theme('cello', .2, 72, 0, TH[:6] + [('F#4', 2.4)], .86); swell('cello', 0, 8.4, (60, 110, 50)); at(214.4, 66); theme('box', 0, 56, 0, WIFE[:4], .8)
# the tooth in her pouch
at(217.9, 60); pad('bass', 0, 10.4, 'D1', 54, (0, 70, 90, 115)); theme('box', .6, 50, 0, [('F#5', 1), ('A5', 1)]); at(221.1, 60); n('bell', 0, 'Ab4', 4, 66); n('celesta', 0, 'D6 Ab6', 2, 62); pad('trem', 0, 7, 'D4 Eb4', 40, (0, 70, 115)); theme('clar', 1, 50, -1, [('A4', .8), ('Bb4', .8), ('A4', .8), ('F4', .8), ('G#4', 1.8)]); at(225.55, 60); n('timp', 0, 'D2', 1.6, 96); n('piano', 0, 'D1 Eb1 D2', 3, 82); pad('choir', 0, 2.8, 'D3 Eb3 Ab3', 66, (110, 60)); n('horn', 0, 'D3 Ab3', 2.2, 76)
# the next bottle, and its card
at(229.0, 72); [n('harp', b * .5, ['D4', 'F4', 'A4', 'E5'][b % 4], 1, 46) for b in range(10)]; pad('slow', 0, 5, 'D2 A2 F3', 42, (20, 70, 50)); at(233.9, 72); n('celesta', 0, 'D5 A5 E6', 2, 62); pad('trem', .4, 2.4, 'D4 G#4', 44, (0, 115)); [n('timp', 1.2 + j * .16, 'A2', .2, 38 + j * 6) for j in range(9)]
at(236.35, 72); hit(104); n('bell', 0, 'D4', 5, 80); n('choir', 0, 'D4 F4 A4 D5', 3, 80); swell('choir', 0, 3.2, (118, 80, 20)); at(237.4, 116); sneak(0, 6.2, v=60); theme('clar', 0, 72, 1, MIRA[:8], .9); theme('accord', 0, 50, 0, MIRA[:8], .9)
# end card
at(240.75, 72)
for i, s, v in [('slow', 'D2 A2 D3 F3 A3 D4', 82), ('choir', 'D4 F4 A4', 68), ('bass', 'D1 D2', 82), ('organ', 'D2 A2 D3', 54), ('bell', 'D4', 66)]:
    n(i, 0, s, 7.2, v, .004)
    if i != 'bell': swell(i, 0, 7.8, (95, 90, 55, 0))
[n('box', b, s, 3, 56) for b, s in [(1, 'F#5'), (2, 'A5'), (3, 'D6'), (4.6, 'C#6'), (5.4, 'D6')]]
render(sys.argv[1])
