"""Where each paragraph sits in the voice file and in the film: [from, to, film time]. Take offsets: 0, 84.114, 157.257."""
import json, os
A, B = 84.114, 157.257
P = {'hook': (0, 4.85, .9), 'exit': (5.68, 9.93, 6.9), 'second': (10.6, 19.92, 12.0), 'card': (20.53, 24.76, 22.3), 'bar': (25.0, 36.56, 27.4), 'joss': (37.1, 41.37, 39.8), 'rule': (41.97, 50.8, 44.9), 'habit': (51.17, 59.77, 54.6), 'easy': (60.3, 65.08, 64.0), 'cage': (65.57, 75.9, 69.8), 'lock': (76.28, 83.95, 81.0),
     'seek': (A, A + 7.86, 89.6), 'twelve': (A + 8.59, A + 13.3, 98.3), 'wait': (A + 14.15, A + 22.52, 104.0), 'lion': (A + 23.17, A + 35.03, 113.4), 'found': (A + 35.26, A + 42.79, 126.2), 'iron': (A + 43.31, A + 45.7, 134.7), 'plan': (A + 46.33, A + 55.02, 138.9), 'gone': (A + 55.63, A + 59.71, 148.6), 'ask': (A + 60.12, A + 69.08, 154.1), 'knock': (A + 69.53, A + 72.84, 163.9),
     'ward': (B, B + 6.97, 169.0), 'out': (B + 7.66, B + 13.82, 182.4), 'hundred': (B + 14.37, B + 18.83, 189.6), 'note': (B + 19.41, B + 26.26, 195.6), 'wall': (B + 26.56, B + 27.9, 203.2), 'room': (B + 28.46, B + 38.91, 206.6), 'sum': (B + 39.52, B + 55.05, 219.0), 'next': (B + 55.28, B + 66.4, 235.5), 'door': (B + 66.93, B + 73.3, 248.0), 'last': (B + 73.81, B + 77.23, 257.0)}
S = [s['id'] for s in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'script.json')))]; assert list(P) == S; t = 0
for k, (a, b, f) in P.items(): assert b > a and f >= t, k; t = f + b - a
json.dump({k: [round(x, 3) for x in v] for k, v in P.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cuts.json'), 'w')); print('last word at', round(t, 2))
