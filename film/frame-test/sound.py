"""Sound for the test clip, synthesised: wind, wheel ticks, the shimmer in the eye, the pot. sound.py OUT.wav"""
import sys, numpy as np; from scipy.io import wavfile
from scipy.signal import butter, sosfilt
R = 48000; n = R * 10; t = np.arange(n) / R; q = np.random.default_rng(7); o = np.zeros(n)
bp = lambda x, a, b: sosfilt(butter(2, (a, b), 'band', fs=R, output='sos'), x)
def put(x, at, g):
    i = int(at * R); m = min(len(x), n - i); o[i:i + m] += g * x[:m]
o += bp(q.standard_normal(n), 120, 600) * .10 * (1 + .5 * np.sin(t * .9))
def ring(f, d, dur): u = np.arange(int(dur * R)) / R; return sum(a * np.sin(6.2832 * k * f * u) * np.exp(-u * d * k ** .6) for k, a in [(1, 1), (2.76, .5), (5.4, .25), (8.9, .12)])
for k in list(np.arange(.2, 2.4, .5)) + list(np.arange(5.0, 9.9, .5)): put(ring(1900, 90, .1), k, .07)
put(ring(330, 5, 1.6), 2.4, .10)
for i, f in enumerate([1318, 1760, 2093]): put(ring(f, 3, 1.8), 2.42 + i * .05, .035); put(ring(f * .75, 3, 1.8), 7.92 + i * .05, .03)
u = np.arange(int(.42 * R)) / R; put(bp(q.standard_normal(len(u)), 500, 2600) * (u / .42) ** 2, 4.30, .35)
u = np.arange(int(1.2 * R)) / R; put(np.sin(6.2832 * 70 * u) * np.exp(-u * 22) + bp(q.standard_normal(len(u)), 300, 5000) * np.exp(-u * 26) * 2, 4.72, .5)
for i in range(26): put(ring(900 + 3200 * q.random(), 26 + 40 * q.random(), .3), 4.73 + .6 * q.random() ** 2, .05 * q.random() + .015)
o *= np.minimum(1, np.minimum(t / .3, (10 - t) / .5)); wavfile.write(sys.argv[1], R, (32767 * np.stack([o, np.roll(o, 260)], 1) * .7 / np.abs(o).max()).astype("i2"))
