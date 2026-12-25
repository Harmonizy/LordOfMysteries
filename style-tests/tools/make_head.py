"""Sculpts the stylised gentleman (our own design) from distance fields and writes compact meshes to ../models.
Usage: python3 make_head.py   (needs numpy and scikit-image)"""
import numpy as np, struct, os
from skimage.measure import marching_cubes
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models')
V = lambda *a: np.array(a, dtype=np.float32)

def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def ell(P, c, r):
    q = [(P[i] - c[i]) for i in range(3)]
    k0 = np.sqrt(sum((q[i] / r[i]) ** 2 for i in range(3))); k1 = np.sqrt(sum((q[i] / r[i] ** 2) ** 2 for i in range(3))) + 1e-6
    return k0 * (k0 - 1) / k1
def cap(P, a, b, ra, rb):
    a, b = V(*a), V(*b); d = b - a; t = np.clip(sum((P[i] - a[i]) * d[i] for i in range(3)) / (d @ d), 0, 1)
    return np.sqrt(sum((P[i] - a[i] - d[i] * t) ** 2 for i in range(3))) - (ra + (rb - ra) * t)
def curve(P, pts, r0, r1):
    d = None; n = len(pts) - 1
    for i in range(n):
        c = cap(P, pts[i], pts[i + 1], r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n); d = c if d is None else smin(d, c, .02)
    return d

STY = {  # proportions per look
    'hero':  dict(jaw=(.53, .66, .60), cheek=.15, nose=1.0, eye=(.185, .085), er=.22, ex=.31, lip=1.0, chin=.17, skull=.82, tilt=.03),
    'anime': dict(jaw=(.50, .66, .56), cheek=.12, nose=.55, eye=(.235, .165), er=.30, ex=.35, lip=.45, chin=.13, skull=.86, tilt=.02),
    'clay':  dict(jaw=(.66, .62, .64), cheek=.24, nose=1.3, eye=(.20, .17), er=.27, ex=.33, lip=1.25, chin=.22, skull=.88, tilt=.0),
}
def head(P, s, eyes=True):
    x, y, z = P; M = (np.abs(x), y, z); ex = s['ex']; er = s['er']; n = s['nose']
    d = ell(P, (0, .32, -.1), (s['skull'], .92, .98))
    d = smin(d, ell(P, (0, -.42, .2), s['jaw']), .30)
    d = smin(d, ell(M, (.40, -.12, .52), (s['cheek'] + .08, s['cheek'] + .04, .2)), .18)
    d = smin(d, ell(P, (0, -.93, .50), (s['chin'], s['chin'] * .85, s['chin'])), .16)
    d = smin(d, cap(M, (.60, -.42, .0), (.30, -.86, .36), .10, .10), .20)
    d = smax(d, -ell(M, (ex, .10, 1.05), (.24, .15, .24)), .10)
    d = smin(d, ell(M, (ex, .31, .74), (.27, .06, .13)), .10)
    d = smin(d, cap(P, (0, .22, .80), (0, -.19, .80 + .30 * n), .055 + .02 * n, .06 + .045 * n), .09)
    d = smin(d, ell(M, (.09 * n, -.25, .84 + .14 * n), (.07 * n, .06, .08)), .05)
    d = smax(d, -ell(M, (.05 * n, -.305, .86 + .16 * n), (.028 * n, .035, .05)), .02)
    L = s['lip']
    up = smin(cap(M, (.21, -.555, .745), (.05, -.515, .855), .018, .05 * L), cap(M, (.05, -.515, .855), (0, -.53, .855), .05 * L, .045 * L), .03)
    lo = cap(M, (.17, -.585, .74), (0, -.625, .835), .02, .065 * L)
    d = smin(d, up, .035); d = smin(d, lo, .035)
    d = smax(d, -cap(M, (.235, -.555, .79), (0, -.568, .91), .012, .016), .02)
    d = smin(d, cap(P, (0, -.6, -.18), (0, -2.0, -.30), .40, .43), .16)
    d = smin(d, ell(M, (.845, .02, -.10), (.055, .23, .15)), .05); d = smax(d, -ell(M, (.905, .04, -.06), (.045, .15, .085)), .03)
    if eyes:
        ez = .84 - er; ball = np.sqrt((M[0] - ex) ** 2 + (y - .10) ** 2 + (z - ez) ** 2)
        d = smin(d, ball - er - .028, .05)
        w, h = s['eye']; u = (M[0] - ex) / w; lid = np.abs(y - .10 - s['tilt'] * u) - h * (1 - np.clip(np.abs(u), 0, 2) ** 2.2)
        cut = np.maximum(lid, .50 - z); d = smax(d, -cut, .018); d = np.maximum(d, -(ball - er + .004))
    return d
def hair(P, s):
    x, y, z = P; a = np.arctan2(x, -(z + .16)); rid = .035 * np.abs(np.sin(a * 13 + 1.5 * np.sin(y * 3))) + .02 * np.sin(a * 29 + y * 4)
    d = ell(P, (0, .36, -.17), (s['skull'] + .09, .98, 1.02)) - rid
    face = np.maximum(.10 + .30 * np.clip(y - .55, 0, 1) - z, y - .66)      # open the face
    d = smax(d, -np.maximum(.12 - z, y - .62), .06)
    d = smax(d, -(y + .62 + .10 * np.sin(a * 11)), .06)
    ears = ell((np.abs(x), y, z), (.88, .0, -.02), (.2, .27, .2)); d = smax(d, -ears, .05)
    r = np.random.RandomState(4)
    for i in range(15):                                                        # fringe, swept to one side
        u = -1 + 2 * i / 14; x0 = u * .80; z0 = -.10 + .98 * np.sqrt(max(0, 1 - (x0 / .95) ** 2 - .12)); L = .34 + .20 * r.rand() + (.18 if abs(u) > .75 else 0); sw = .16 + .1 * r.rand()
        pts = [(x0 * .9 - .06, .92, z0 * .90), (x0, .68, z0 + .05), (x0 + sw * .6, .68 - L * .55, z0 + .09 - .1 * abs(u)), (x0 + sw, .68 - L, z0 + .03 - .12 * abs(u))]
        d = smin(d, curve(P, pts, .10, .012), .035)
    for sg in (-1, 1):
        for j in range(3): d = smin(d, curve(P, [(sg * .86, .62, .18 - j * .1), (sg * .90, .2, .16 - j * .1), (sg * (.84 - .02 * j), -.22 - .06 * j, .16 - j * .09)], .09, .012), .03)
    return d
def write(name, f, lo, hi, h):
    ax = [np.arange(lo[i], hi[i] + h, h, dtype=np.float32) for i in range(3)]; P = np.meshgrid(*ax, indexing='ij'); d = f(P)
    v, t, _, _ = marching_cubes(d, 0, spacing=(h, h, h)); v = v + np.array(lo)
    # keep only the big connected pieces is not needed: fields are closed
    q = np.round(v / 4 * 32767).astype('<i2'); wide = len(v) > 65535
    with open(os.path.join(OUT, name + '.bin'), 'wb') as o: o.write(struct.pack('<II', len(v), t.size)); o.write(q.tobytes()); o.write(b'\0' * (-(q.nbytes) % 4)); o.write(t.astype('<u4' if wide else '<u2').tobytes())
    print(name, len(v), t.size // 3)
os.makedirs(OUT, exist_ok=True)
for k, s in STY.items():
    write('head-' + k, lambda P: head(P, s), (-1.05, -1.75, -1.25), (1.05, 1.35, 1.35), .027)
    write('hair-' + k, lambda P: hair(P, s), (-1.25, -.9, -1.45), (1.25, 1.5, 1.35), .034)
write('head-mask', lambda P: head(P, STY['hero'], False), (-1.05, -1.75, -1.25), (1.05, 1.35, 1.35), .027)
write('head-low', lambda P: head(P, STY['hero'], False), (-1.05, -1.75, -1.25), (1.05, 1.35, 1.35), .17)
write('hair-low', lambda P: hair(P, STY['hero']), (-1.25, -.9, -1.45), (1.25, 1.5, 1.35), .16)
