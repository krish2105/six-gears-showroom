"""What is under a pixel of a match.mjs picture?  python probe.py 'camera;looks at;lens;shape' x,y [x,y…]   (x, y in a 1000-wide picture)  prints part, material and place"""
import sys, numpy as np, os; H = os.path.dirname(os.path.abspath(__file__)); a = sys.argv[1].split(';'); at, to = [np.array([float(q) for q in p.split(',')]) for p in a[:2]]; fov = float(a[2]); hh = 1000 * float(a[3])
web = lambda P: np.stack([P[:, 0] + 1.3255, P[:, 2], -P[:, 1]], -1); parts = []
for f in ('car', 'detail'):
    Z = np.load(f'{H}/build/{f}.npz')
    for k in Z.files:
        if k.endswith('|V') and not k.startswith(('New', 'Old')): parts.append((f + ':' + k[:-2], web(Z[k].reshape(len(Z[k]) if Z[k].ndim > 1 else -1, 6 if Z[k].ndim < 2 else Z[k].shape[1])[:, :3].astype(float)), Z[k[:-1] + 'I'].reshape(-1, 3)))
f = (to - at) / np.linalg.norm(to - at); r = np.cross(f, [0, 1., 0]); r /= np.linalg.norm(r); u = np.cross(r, f); s = np.tan(np.radians(fov) / 2)
print('x range', min(p[1][:, 0].min() for p in parts), max(p[1][:, 0].max() for p in parts))
for q in sys.argv[2:]:
    x, y = [float(v) for v in q.split(',')]; d = f + r * (x / 1000 * 2 - 1) * s * 1000 / hh + u * (1 - y / hh * 2) * s; hits = []
    for n, P, I in parts:
        A, B, C = P[I[:, 0]], P[I[:, 1]], P[I[:, 2]]; e1, e2 = B - A, C - A; h = np.cross(d, e2); det = (e1 * h).sum(1); det = np.where(np.abs(det) < 1e-14, 1e-14, det); t0 = at - A; uu = (t0 * h).sum(1) / det; qv = np.cross(t0, e1); v = (qv @ d) / det; t = (e2 * qv).sum(1) / det; ok = (uu >= 0) & (v >= 0) & (uu + v <= 1) & (t > .05)
        if ok.any(): i = np.nonzero(ok)[0][t[ok].argmin()]; hits.append((t[i], n, 'front' if det[i] > 0 else 'BACK', (at + d * t[i]).round(3)))
    print(q, *[f'\n    {h[0]:.2f} {h[1]} {h[2]} {h[3]}' for h in sorted(hits, key=lambda h: h[0])[:5]])
