"""Where each paragraph sits in the voice file and in the film: [from, to, film time]. Take offsets: 0, 90.958, 169.273."""
import json, os
A, B = 90.958, 90.958 + 78.315
P = {'hook': (0, 6.32, .9), 'permit': (6.66, 10.6, 8.0), 'name': (10.72, 21.2, 12.87), 'potion': (21.76, 31.8, 24.21), 'locks': (32.02, 42.7, 34.87), 'promise': (43.16, 55.0, 46.31), 'count': (55.44, 63.32, 58.89), 'glove': (63.52, 70.02, 67.77), 'clue': (70.56, 79.84, 75.21), 'safe': (80.24, 90.86, 85.19),
     'water': (A, A + 1.75, 96.6), 'rubble': (A + 2.2, A + 15.42, 99.3), 'method': (A + 15.88, A + 27.76, 113.18), 'run': (A + 28.08, A + 36.12, 125.78), 'answer': (A + 36.66, A + 41.42, 135.01), 'found': (A + 41.54, A + 47.36, 141.39), 'lie': (A + 47.78, A + 50.66, 147.98), 'hand': (A + 51.08, A + 60.28, 151.88), 'trunk': (A + 60.56, A + 69.54, 161.76), 'stay': (A + 69.9, A + 78.3, 171.9),
     'tap': (B, B + 10.26, 182.0), 'real': (B + 10.9, B + 15.26, 193.4), 'flood': (B + 15.78, B + 24.2, 199.18), 'ward': (B + 24.32, B + 28.04, 208.32), 'sandwich': (B + 28.44, B + 37.06, 212.89), 'bye': (B + 37.66, B + 49.2, 222.61), 'sum': (B + 49.36, B + 64.2, 235.41), 'next': (B + 64.62, B + 74.92, 251.12), 'dark': (B + 74.98, B + 81.7, 262.7)}
S = [s['id'] for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json')))]; assert list(P) == S; t = 0
for k, (a, b, f) in P.items(): assert b > a and f >= t, k; t = f + b - a
json.dump({k: [round(x, 3) for x in v] for k, v in P.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cuts.json'), 'w')); print('last word at', round(t, 2))
