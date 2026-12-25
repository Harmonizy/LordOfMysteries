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

def semi_head(P):
    """Semi-real anime proportions: broad smooth cranium, tapered jaw, tiny nose; eyes, brows and mouth are painted on."""
    x, y, z = P; M = (np.abs(x), y, z)
    d = ell(P, (0, .34, -.08), (.86, .92, .95)); d = smin(d, ell(P, (0, -.34, .20), (.57, .60, .60)), .30)
    d = smin(d, cap(M, (.52, -.34, .10), (.05, -.94, .50), .10, .08), .22)
    d = smin(d, ell(M, (.36, -.22, .56), (.22, .20, .18)), .22)
    d = smax(d, -ell(M, (.36, .03, 1.02), (.27, .17, .17)), .14)
    d = smin(d, cap(P, (0, .06, .80), (0, -.24, .935), .022, .030), .11); d = smin(d, ell(P, (0, -.25, .945), (.036, .03, .04)), .06)
    d = smin(d, cap(M, (.0, -.52, .765), (.09, -.53, .745), .022, .012), .08); d = smin(d, cap(M, (.0, -.60, .745), (.06, -.595, .73), .03, .015), .08)
    d = smin(d, cap(P, (0, -.55, -.16), (0, -2.0, -.26), .30, .34), .14)
    d = smin(d, ell(M, (.84, -.04, -.08), (.05, .20, .13)), .04); return smax(d, -ell(M, (.91, -.03, -.04), (.04, .13, .075)), .03)
def semi_hair(P):
    x, y, z = P; a = np.arctan2(x, -(z + .14)); d = ell(P, (0, .38, -.14), (.96, 1.0, 1.03)) - .03 * np.abs(np.sin(a * 9 + 1.2 * np.sin(y * 3)))
    d = smax(d, -np.maximum(.10 - z, y - .66), .05); d = smax(d, -(y + .30), .05); r = np.random.RandomState(2); L = []
    def lock(p, r0, k=.014): L.append((p, r0, k))
    tips = [(-.80, -.30, .30), (-.62, -.02, .72), (-.40, .20, .96), (-.24, .02, 1.05), (-.02, .24, 1.05), (.20, .16, 1.05), (.44, .26, .93), (.62, .06, .74), (.82, -.26, .32)]
    roots = [(-.80, .72, .34), (-.62, .80, .56), (-.42, .84, .70), (-.22, .86, .78), (-.06, .86, .80), (.10, .86, .80), (.32, .84, .74), (.56, .80, .58), (.78, .72, .36)]
    for a0, b0 in zip(roots, tips): m = tuple((a0[i] + b0[i]) / 2 + (0, .05, .13)[i] for i in range(3)); lock([a0, m, b0], .17)
    for sg in (-1, 1):
        lock([(sg * .90, .55, .16), (sg * .97, .05, .24), (sg * .84, -.52, .30)], .13); lock([(sg * .92, .45, -.02), (sg * 1.0, -.1, .06), (sg * .92, -.42, .10)], .13)
    for i in range(11):
        t = -1.35 + 2.7 * i / 10; s0, c0 = np.sin(t), -np.cos(t); q = .10 * r.rand(); lock([(s0 * .86, .1, c0 * .92 - .1), (s0 * .84, -.35, c0 * .92 - .12), (s0 * (.72 + q), -.78 - q, c0 * .80 - .14)], .17)
    for p, r0, k in L:
        p = [V(*v) for v in p]; Q = [(1 - u) ** 2 * p[0] + 2 * u * (1 - u) * p[1] + u * u * p[2] for u in np.linspace(0, 1, 9)]; c = None
        for i in range(8): e = cap(P, Q[i], Q[i + 1], r0 * (1 - i / 8) ** .75 + .004, r0 * (1 - (i + 1) / 8) ** .75 + .004); c = e if c is None else np.minimum(c, e)
        d = smin(d, c, k)
    return d
def write(name, f, lo, hi, h):
    ax = [np.arange(lo[i], hi[i] + h, h, dtype=np.float32) for i in range(3)]; P = np.meshgrid(*ax, indexing='ij'); d = f(P)
    v, t, _, _ = marching_cubes(d, 0, spacing=(h, h, h)); v = v + np.array(lo)
    # keep only the big connected pieces is not needed: fields are closed
    q = np.round(v / 4 * 32767).astype('<i2'); wide = len(v) > 65535
    with open(os.path.join(OUT, name + '.bin'), 'wb') as o: o.write(struct.pack('<II', len(v), t.size)); o.write(q.tobytes()); o.write(b'\0' * (-(q.nbytes) % 4)); o.write(t.astype('<u4' if wide else '<u2').tobytes())
    print(name, len(v), t.size // 3)
os.makedirs(OUT, exist_ok=True)
B = ((-1.05, -1.75, -1.25), (1.05, 1.35, 1.35)); C = ((-1.25, -1.05, -1.45), (1.25, 1.5, 1.35))
write('head', semi_head, *B, .027); write('hair', semi_hair, *C, .030)
write('head-low', semi_head, *B, .15); write('hair-low', semi_hair, *C, .14)
