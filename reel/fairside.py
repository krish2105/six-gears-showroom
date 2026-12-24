"""Third step of the clean reflections: along the doors, wings and rear quarters a pressed panel turns slowly and evenly. Hand-traced photos left small ripples there; this fits long, calm curves instead.
python fairside.py      reads and rewrites renders/cache/fair.npz (keeps the old one as fair-before.npz)"""
import os; os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
import numpy as np, shutil
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'renders', 'cache'); src, old = os.path.join(CACHE, 'fair.npz'), os.path.join(CACHE, 'fair-before.npz')
import sys
if 'again' not in sys.argv: shutil.copy(src, old)                     # 'again' starts from the kept file instead of a fresh fairfit.py result
z = np.load(os.path.join(CACHE, 'points.npz')); F = dict(np.load(old)); cut = np.cumsum(z['size'])[:-1]; names = [str(n) for n in z['names']]; V, G = np.split(z['V'].astype(float), cut), np.split(z['G'], cut)
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); ease = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
BIG = {}; SIDE = [n for n in ('Wing', 'Rear_Door', 'Front_Door', 'Body_Side', 'Fuel_Flap', 'Bumper', 'Rear_Bumper') if n in names]; I = {n: i for i, n in enumerate(names)}
def pts(n): i = I[n]; v = V[i] * 1.; s = np.where(v[:, 1] > 0, -1., 1.); q = F[n].astype(float) * np.stack([s * 0 + 1, s, s * 0 + 1], 1); v[:, 1] *= s; return v, q, s, ~G[i]
P = {n: pts(n) for n in SIDE}
X = np.concatenate([P[n][0][P[n][3]] for n in SIDE]); N = np.concatenate([P[n][1][P[n][3]] for n in SIDE]); k = (N[:, 1] < -.72) & (X[:, 1] < -.6); X, N = X[k], N[k]; q = np.floor(X / .012).astype(int); _, u = np.unique(q, axis=0, return_index=True); X, N = X[u], N[u]
a, b = -N[:, 0] / N[:, 1], -N[:, 2] / N[:, 1]                                                                # how much the panel faces backwards / upwards, as slopes
LINES = [(-.0275, .305), (-.042, .385), (-.066, .790), (-.050, .955)]                                         # sill, lower crease, shoulder crease, window line: height = slope * x + height at the front axle
def level(x, h):
    L = [m * x + c for m, c in LINES]; v = np.zeros_like(x)
    for i in range(3): v += np.clip((h - L[i]) / (L[i + 1] - L[i]), 0, 1)
    return v
def bs(u, n):
    m = n - 3; t = np.clip(u, 0, 1) * m; j = np.clip(np.floor(t), 0, m - 1).astype(int); x = t - j; w = [(1 - x) ** 3 / 6, (3 * x ** 3 - 6 * x ** 2 + 4) / 6, (-3 * x ** 3 + 3 * x ** 2 + 3 * x + 1) / 6, x ** 3 / 6]; B = np.zeros((len(x), n))
    for i in range(4): B[np.arange(len(x)), j + i] = w[i]
    return B
def fit(sel, val, basis, reg, rounds=6, tol=.035):
    A = basis(X[sel]); y = val[sel]; w = np.ones(len(y)); R = np.eye(A.shape[1]) * reg
    for _ in range(rounds): c = np.linalg.solve((A * w[:, None]).T @ A + R, (A * w[:, None]).T @ y); r = np.abs(y - A @ c); w = 1 / (1 + (r / tol) ** 2)
    print('  left over: middle %.2f deg, 90%% %.2f deg' % tuple(np.degrees(np.percentile(r, [50, 90])))); return lambda p: basis(p) @ c
handle = np.zeros(len(X), bool)
for cx, cz in ((-2.37, .935), (-1.395, .885)): handle |= (np.abs(X[:, 0] - cx) < .15) & (np.abs(X[:, 2] - cz) < .075)
# ---- the doors: one curve from front to back, one cross-section that changes slowly
door = (X[:, 0] > -2.45) & (X[:, 0] < -.42) & (X[:, 2] > .33) & (X[:, 2] < 1.06) & ~handle; T = lambda x: (x + 1.43) / 1.0
def door_a(p): t, v = T(p[:, 0]), level(p[:, 0], p[:, 2]) / 3; return np.stack([f * g for f in (t * 0 + 1, t, t * t, t ** 3) for g in (v * 0 + 1, v)], -1)
def door_b(p): t, v = T(p[:, 0]), level(p[:, 0], p[:, 2]) / 3; B = bs(v, 34); return np.concatenate([B, B * t[:, None], B * (t * t)[:, None]], 1)
arch = (X[:, 0] < -1.95) & (np.hypot(X[:, 0] + 2.651, X[:, 2] - .33) < .47); print('doors'); Da, Db = fit(door & ~arch, a, door_a, 1e-3), fit(door & ~arch, b, door_b, .02)
# ---- everything else on the side: forwards / backwards slope evened out over a hand's breadth or two; the up / down slope keeps its creases
def calm(p, val, n0, sx, sz, tol, whole=True):
    if whole:                                                        # shared out over the processor cores
        import multiprocessing as mp; BIG['a'] = (p, val, n0, sx, sz, tol); o = np.lexsort((np.floor(p[:, 2] / .12), np.floor(p[:, 0] / .12))); parts = np.array_split(o, 24); out = np.empty(len(p))
        with mp.get_context('fork').Pool(8) as pool:
            for g, r in zip(parts, pool.imap(piece, parts)): out[g] = r
        return out
    from math import ceil; out = np.empty(len(p)); cell = np.floor(p[:, [0, 2]] / .12).astype(int); key = cell[:, 0] * 1000 + cell[:, 1]; o = np.argsort(key)
    for g in np.split(o, np.nonzero(np.diff(key[o]))[0] + 1):
        c = p[g].mean(0); j = np.nonzero((np.abs(X[:, 0] - c[0]) < 3 * sx + .1) & (np.abs(X[:, 2] - c[2]) < 3 * sz + .1))[0]
        for h in np.array_split(g, ceil(len(g) / 400)):
            dx, dz = X[j][None, :, 0] - p[h][:, None, 0], X[j][None, :, 2] - p[h][:, None, 2]; dz = dz + .055 * dx; w = np.exp(-(dx / sx) ** 2 / 2 - (dz / sz) ** 2 / 2); B = np.stack([np.ones_like(dx), dx / sx, dz / sz, (dx / sx) ** 2], -1); y = val[j]; ww = w * np.exp(-((y[None] - n0[h][:, None]) / (2 * tol)) ** 2) + 1e-9
            for _ in range(3): A = np.einsum('mk,mka,mkb->mab', ww, B, B) + np.eye(4) * 1e-4 * ww.sum(1)[:, None, None]; co = np.linalg.solve(A, np.einsum('mk,mka,k->ma', ww, B, y)[..., None])[..., 0]; r = np.einsum('mka,ma->mk', B, co) - y[None]; ww = w * np.exp(-(r / tol) ** 2) + 1e-9
            out[h] = co[:, 0]
    return out
def piece(g): p, val, n0, *k = BIG['a']; return calm(p[g], val, n0[g], *k, whole=False)


tot = []
for n in SIDE:
    v, q, s, ok = P[n]; e = np.nonzero(ok & (q[:, 1] < -.62) & (v[:, 1] < -.55) & (v[:, 2] < 1.12))[0]
    if not len(e): continue
    p, m = v[e], q[e]; a0, b0 = -m[:, 0] / m[:, 1], -m[:, 2] / m[:, 1]; front = n in ('Bumper',) ; wing = n == 'Wing'; a1 = calm(p, a, a0, *((.08, .12, .12) if front else (.24, .17, .30) if wing else (.15, .13, .16))); b1 = calm(p, b, b0, .30 if wing else .20, .026 if wing else .020, .07 if wing else .05); lim = lambda d, t: d * (1 - ease(t, 2 * t, np.abs(d)))      # rolled edges and flares are meant to turn: leave big differences alone
    a1, b1 = a0 + lim(a1 - a0, .26 if n == 'Wing' else .14), b0 + lim(b1 - b0, .09 if n == 'Wing' else .05)
    if n in ('Front_Door', 'Rear_Door', 'Body_Side', 'Fuel_Flap', 'Wing'):
        w = ease(-2.36, -2.06, p[:, 0]) * (1 - ease(-.52, -.12, p[:, 0])) * ease(.40, .50, np.hypot(p[:, 0] + 2.651, p[:, 2] - .33)) * ease(.355, .40, np.hypot(p[:, 0], p[:, 2] - .33)) * (p[:, 2] > -.0275 * p[:, 0] + .300); wa = w * (1 - ease(.12, .24, np.abs(Da(p) - a1))); wb = w * (1 - ease(.06, .12, np.abs(Db(p) - b1))); a1, b1 = a1 + (Da(p) - a1) * wa, b1 + (Db(p) - b1) * wb
    r = unit(np.stack([a1, -np.ones(len(e)), b1], -1)); tot.append(np.degrees(np.arccos(np.clip((r * unit(m)).sum(1), -1, 1)))); q[e] = r; F[n] = (q * np.stack([s * 0 + 1, s, s * 0 + 1], 1)).astype(np.float32)
t = np.concatenate(tot); print('directions changed by: middle %.2f deg, 95%% under %.2f deg' % (np.median(t), np.percentile(t, 95))); np.savez(src, **F)
