"""Fit one smooth 3D curve to each edge that was traced in two or more photos."""
import json, sys
import numpy as np
from multiprocessing import Pool
from solve import project, SIZE, SIG
from lm import least_squares
from trace import curves, CENTRE, T, ONLY_A

import os
S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'solved.json'))); CAM = {k: np.array(v) for k, v in S['cams'].items()}


def basis(n, m):
    """Cubic B-spline values, n control points, m samples, ends pinned."""
    t = np.concatenate([[0] * 3, np.linspace(0, 1, n - 2), [1] * 3]); u = np.linspace(0, 1, m) * (1 - 1e-9)
    B = np.array([(t[i] <= u) & (u < t[i + 1]) for i in range(len(t) - 1)], float)
    for d in range(1, 4):
        N = np.zeros((len(t) - 1 - d, m))
        for i in range(len(N)):
            if t[i + d] > t[i]: N[i] += (u - t[i]) / (t[i + d] - t[i]) * B[i]
            if t[i + d + 1] > t[i + 1]: N[i] += (t[i + d + 1] - u) / (t[i + d + 1] - t[i + 1]) * B[i + 1]
        B = N
    return B.T


def to_line(Q, L):
    """Signed-free offset from each point of Q to the polyline L."""
    a, b = L[:-1], L[1:]; d = b - a; t = np.clip(((Q[:, None] - a) * d).sum(-1) / np.maximum((d * d).sum(-1), 1e-9), 0, 1)
    v = Q[:, None] - (a + t[..., None] * d); k = (v * v).sum(-1).argmin(1)
    return v[np.arange(len(Q)), k]


ENDS = {  # known 3D points at the two ends of a curve (None: only where it ends in photo A)
    'bonnet_side': ('bonnet_rear', 'bonnet_lamp'), 'bonnet_front': (None, 'bonnet_lamp'), 'lamp_top': ('lamp_outer', 'bonnet_lamp'), 'lamp_outer': ('lamp_outer', 'lamp_bottom'),
    'lamp_inner': ('bonnet_inner', 'lamp_tip'), 'lamp_under': ('lamp_tip', 'lamp_bottom'), 'wing_crease': ('crease_door', None), 'arrow_up': ('arrow_top', 'arrow_tip'),
    'arrow_down': ('arrow_low', 'arrow_tip'), 'bumper_wing': ('lamp_outer', 'bumper_arch'), 'grille_low': (None, 'chrome_low')}


def fit(item):
    name, seen = item; n = {'arch': 9, 'flare': 9, 'bonnet_side': 8, 'bonnet_front': 8, 'lamp_outer': 8, 'nose_crease': 8, 'lip_top': 8, 'mask_top': 8}.get(name, 6)
    if name in ('arrow_up', 'arrow_down', 'lamp_inner', 'bumper_wing', 'lamp_under'): n = 5
    fine = basis(n, 80); mid = name in CENTRE; p3 = {k: np.array(v) for k, v in S['points'].items()}
    lo, hi = ENDS.get(name, (None, None)); c = CAM['A']
    from solve import rot
    R = rot(c[3:6]); f = np.exp(c[6]) * SIZE['A'][0]
    if mid:
        t = np.linspace(0, 1, n)[:, None]; end = p3[hi] if hi else np.array([.45, -.72, .60 if name == 'nose_crease' else .3])
        X0 = np.concatenate([.9 - (.9 - end[0]) * t ** 3, end[1] * t ** .8, (.77 if name == 'bonnet_front' else end[2]) + 0 * t], 1); X0[-1] = end
    else:
        a = seen['A']; q = a[np.linspace(0, len(a) - 1, n).astype(int)]
        ray = np.stack([(q[:, 0] - SIZE['A'][0] / 2) / f, -(q[:, 1] - SIZE['A'][1] / 2) / f, np.ones(n)], -1) @ R
        nearby = np.array([p3[k] for k in (lo, hi) if k] or [p3['arrow_tip']]).mean(0); X0 = c[:3] + ray * ((nearby - c[:3]) @ R[2])
    dim = np.ptp(X0, axis=0).max()

    def res(v):
        X = v.reshape(n, 3); P = fine @ X; out = []
        for k, L in seen.items(): out.append((to_line(L, project(CAM[k[0]], P * ([1, -1, 1] if k[-1] == '*' else 1), SIZE[k[0]])) / SIG[k[0]]).ravel())
        for i, e in ((0, lo), (-1, hi)):
            if e: out.append((X[i] - p3[e]) / .003)
            elif not (mid and i == 0): out.append((project(c, X[i], SIZE['A'])[0] - seen['A'][i if not mid else (0 if name != 'x' else -1)]) / 8)
        if mid: out += [[X[0, 1] / .001], (X[1] - X[0])[[0, 2]] / .002]
        out.append(np.diff(X, 3, axis=0).ravel() / (.05 * dim))
        d = np.linalg.norm(np.diff(X, axis=0), axis=1); out.append(np.diff(d) / (.5 * d.mean() + 1e-6))
        return np.concatenate([np.ravel(o) for o in out])
    r = least_squares(res, X0.ravel(), max_nfev=90); P = fine @ r.x.reshape(n, 3)
    e = {k: float(np.sqrt(np.mean(np.sum(to_line(L, project(CAM[k[0]], P * ([1, -1, 1] if k[-1] == '*' else 1), SIZE[k[0]])) ** 2, axis=1)))) for k, L in seen.items()}
    return name, P.tolist(), e


if __name__ == '__main__':
    with Pool(8) as p: got = p.map(fit, [(k, v) for k, v in curves({**T, **{k: ONLY_A[k] for k in ('mask_top', 'lip_top')}}).items() if len(v) > 1], chunksize=1)
    for n, P, e in got: P = np.array(P); print(f'{n:13s} from', np.round(P[0], 3), 'mid', np.round(P[40], 3), 'to', np.round(P[-1], 3), ' '.join(f'{k}:{x:.1f}px' for k, x in e.items()))
    json.dump({n: P for n, P, _ in got}, open(sys.argv[2], 'w'))
