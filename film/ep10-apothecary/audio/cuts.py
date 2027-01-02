"""Where each paragraph sits in the voice file and in the film: [from, to, film time]. Take offsets: 0, 94.276, 169.430."""
import json, os
A = 94.275938; B = A + 75.154292
P = {'hook': (0, 6.1, .9), 'rant': (6.6, 15.98, 7.5), 'name': (16.38, 26.1, 17.5), 'potion': (26.32, 37.68, 27.8), 'power': (38.15, 51.05, 39.8), 'rule': (51.48, 59.5, 53.4), 'hattie': (59.68, 64.8, 62.4), 'room': (65.22, 76.68, 68.2), 'sight': (77.18, 84.24, 80.3), 'loop': (84.66, 94.27, 88.1),
     'ledger': (A, A + 7.06, 98.3), 'weak1': (A + 7.52, A + 11.28, 105.9), 'eli': (A + 11.78, A + 24.48, 110.5), 'listen': (A + 24.7, A + 34.5, 123.6), 'pierce': (A + 35.06, A + 45.1, 134.3), 'watch': (A + 45.46, A + 52.76, 145.0), 'wrong': (A + 52.98, A + 59.18, 152.9), 'quiet': (A + 59.79, A + 65.1, 160.3), 'silent': (A + 65.51, A + 66.4, 167.4), 'dead': (A + 66.9, A + 75.15, 170.0),
     'twist': (B, B + 14.9, 179.2), 'wall': (B + 15.45, B + 17.24, 195.2), 'act': (B + 17.6, B + 25.62, 198.2), 'arsenic': (B + 26.08, B + 41.52, 207.2), 'harrow': (B + 41.72, B + 52.9, 223.4), 'heard': (B + 53.51, B + 61.14, 235.1), 'well': (B + 61.66, B + 73.32, 243.6), 'sum': (B + 73.57, B + 93.9, 256.1), 'next': (B + 94.4, B + 105.37, 277.2), 'dark': (B + 105.73, B + 110.4, 289.2)}
H = os.path.dirname(os.path.abspath(__file__)); S = [s['id'] for s in json.load(open(H + '/script.json'))]; assert list(P) == S; t = 0
for k, (a, b, f) in P.items(): assert b > a and f >= t, k; t = f + b - a
json.dump({k: [round(x, 3) for x in v] for k, v in P.items()}, open(H + '/cuts.json', 'w')); print('last word at', round(t, 2))
