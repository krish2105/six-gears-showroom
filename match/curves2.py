"""One smooth 3D curve for every edge of the sides, roof and back. Every traced point must fall on the curve as each photo sees it."""
import json, sys
import numpy as np
from multiprocessing import Pool
import solve
from solve import project, SIZE
from lm import least_squares
from curves3d import basis, to_line
from trace2 import T2, seen
SIZE.update(D=(4096, 2304), E=(1920, 1079)); S = json.load(open('solved.json')); CAM = {k: np.array(v) for k, v in S['cams'].items()}; CAM['C'] = CAM.get('C2', CAM['C']); PT = {k: np.array(v) for k, v in S['points'].items()}
PIX = dict(A=6., B=2., C=2.6, D=6., E=5.)
CENTRE = ('lid_low', 'lid_lip', 'lid_crease', 'overhang', 'shelf', 'valance', 'valance_low', 'glass2_top', 'glass2_low', 'screen_top')      # start on the centre line and are symmetrical
# rough shape to start from (x, y, z), and control points
G = dict(win_low=(6, [(-2.76, -.69, 1.16), (-2.5, -.73, 1.09), (-1.57, -.76, 1.05), (-.5, -.76, 1.0)]), win_top=(12, [(-2.76, -.68, 1.17), (-2.3, -.60, 1.33), (-1.5, -.57, 1.41), (-.9, -.62, 1.25), (-.3, -.75, 1.02)]), up2=(7, [(-3.1, -.78, 1.02), (-2., -.79, .98), (-.44, -.817, .877)]), dn2=(7, [(-3.0, -.80, .95), (-2., -.84, .92), (-.436, -.838, .818)]),
         sill_up=(8, [(-2.1, -.83, .46), (-1.9, -.83, .5), (-.8, -.83, .48), (-.45, -.83, .42)]), sill_dn=(7, [(-2.1, -.84, .44), (-1.3, -.85, .43), (-.45, -.84, .40)]), door_low=(6, [(-2., -.82, .35), (-.45, -.82, .33)]), sill_low=(6, [(-2.2, -.80, .25), (-.4, -.80, .23)]),
         door12=(9, [(-1.57, -.76, 1.05), (-1.55, -.84, .9), (-1.53, -.86, .6), (-1.53, -.84, .34)]), door2=(9, [(-2.51, -.73, 1.09), (-2.55, -.82, .92), (-2.4, -.85, .7), (-2.17, -.83, .4)]), arch2=(10, [(-3.04, -.8, .3), (-2.95, -.85, .62), (-2.65, -.86, .72), (-2.35, -.86, .6), (-2.25, -.82, .25)]),
         lamp2_top=(6, [(-3.51, -.57, .97), (-3.35, -.72, .97), (-3.15, -.78, .965)]), lamp2_front=(6, [(-3.15, -.78, .96), (-3.2, -.78, .9), (-3.28, -.78, .82)]), lamp2_low=(6, [(-3.28, -.78, .82), (-3.4, -.72, .82), (-3.53, -.577, .83)]), lid_lamp=(5, [(-3.535, -.577, .83), (-3.6, -.32, .91)]), lid_lamp_up=(6, [(-3.6, -.32, .91), (-3.57, -.42, .97), (-3.51, -.57, .97)]),
         lid_side_up=(5, [(-3.51, -.57, .97), (-3.51, -.6, 1.06)]), deck_edge=(6, [(-3.488, -.599, 1.06), (-3.35, -.69, 1.02), (-3.16, -.775, .975)]), lid_side_top=(6, [(-3.51, -.6, 1.06), (-3.1, -.595, 1.15)]), lid_side_low=(6, [(-3.535, -.577, .83), (-3.52, -.53, .72), (-3.6, -.42, .66)]), lid_low=(5, [(-3.62, 0, .65), (-3.6, -.42, .66)]), lid_lip=(6, [(-3.6, 0, 1.08), (-3.51, -.6, 1.06)]), lid_crease=(6, [(-3.62, 0, .74), (-3.5, -.62, .72)]),
         overhang=(5, [(-3.62, 0, .91), (-3.6, -.32, .91)]), shelf=(9, [(-3.645, 0, .60), (-3.55, -.5, .60), (-3.42, -.7, .68), (-3.28, -.78, .82)]), b2_up=(5, [(-3.36, -.765, .5), (-3.25, -.805, .48), (-3.05, -.835, .45)]), b2_dn=(6, [(-3.55, -.48, .43), (-3.42, -.70, .43), (-3.30, -.785, .43), (-3.05, -.83, .45)]), seam2=(7, [(-3.28, -.78, .82), (-3.18, -.8, .68), (-2.85, -.85, .675)]), bumper2_low=(4, [(-3.25, -.76, .29), (-3.05, -.8, .29)]),
         valance=(9, [(-3.64, 0, .43), (-3.55, -.48, .42), (-3.42, -.68, .39), (-3.25, -.785, .29)]), valance_low=(7, [(-3.58, 0, .28), (-3.50, -.48, .27), (-3.38, -.67, .27), (-3.25, -.785, .29)]), glass2_top=(6, [(-2.5, 0, 1.44), (-2.557, -.59, 1.375)]), glass2_side=(7, [(-2.557, -.59, 1.375), (-3.10, -.595, 1.154)]), glass2_low=(6, [(-3.2, 0, 1.16), (-3.10, -.595, 1.154)]),
         screen_top=(6, [(-.93, 0, 1.41), (-1.001, -.575, 1.391)]), screen_side=(7, [(-1.0, -.575, 1.39), (-.45, -.68, 1.10), (-.27, -.70, 1.03)]), fuel=(14, None))
ENDS = dict(win_low=('quarter_tip', None), win_top=('quarter_tip', None), up2=(None, 'arrow_top'), dn2=(None, 'arrow_low'), door12=('pillar_b', None), door2=('door2_top', None), lamp2_top=('lid_lamp_top', None), lamp2_low=('lamp2_low', 'lamp2_low_in'), lid_lamp=('lamp2_low_in', 'lamp2_tip'), lid_lamp_up=('lamp2_tip', 'lid_lamp_top'), lid_side_up=('lid_lamp_top', 'lid_lip'),
            deck_edge=('lid_lip', 'lamp2_top'), lid_side_top=('lid_lip', 'glass2_low'), lid_side_low=('lamp2_low_in', None), lid_lip=(None, 'lid_lip'), overhang=(None, 'lamp2_tip'), shelf=(None, 'lamp2_low'), glass2_top=(None, 'glass2_top'), glass2_side=('glass2_top', 'glass2_low'), glass2_low=(None, 'glass2_low'), lamp2_front=(None, 'lamp2_low'), screen_top=(None, 'screen_top2'), screen_side=('screen_top2', None), seam2=('lamp2_low', 'seam2_arch'), bumper2_low=(None, 'bumper2_low'))

# lines whose depth the photos hardly fix: stay close to the rough shape sideways (metres)
TIGHT = dict(sill_low=.012, door_low=.012, sill_dn=.02, sill_up=.02, b2_up=.06, b2_dn=.06, bumper2_low=.02, valance=.08, valance_low=.08, shelf=.05)


def fit(name):
    n, g = G[name]; fine = basis(n, 120); mid = name in CENTRE; views = seen(name)
    g = np.array(g, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(g, axis=0), axis=1))]); X0 = np.stack([np.interp(np.linspace(0, t[-1], n), t, g[:, i]) for i in range(3)], -1); L = t[-1]; lo, hi = ENDS.get(name, (None, None))
    first = max(views, key=lambda k: sum(np.linalg.norm(np.diff(v, axis=0), axis=1).sum() for v in views[k]) / SIZE[k[0]][0]); ends = [views[first][0][0], views[first][-1][-1]]; m1 = np.array([1, -1 if first[-1] == '*' else 1, 1])
    XY = (g[np.argsort(g[:, 0]), 0], g[np.argsort(g[:, 0]), 1]) if name.startswith(('sill', 'door_low', 'bumper2', 'b2')) else None
    def res(v):
        X = v.reshape(n, 3); P = fine @ X; out = []
        for k, runs in views.items():
            q = project(CAM[k[0]], P * ([1, -1, 1] if k[-1] == '*' else 1), SIZE[k[0]])
            for r in runs: out.append(to_line(r, q).ravel() / PIX[k[0]] * np.sqrt(8 / max(len(r), 8)))
        for i, e in ((0, lo), (-1, hi)):
            if e: out.append((X[i] - PT[e]) / .003)
            elif not (mid and i == 0): out.append((project(CAM[first[0]], X[i] * m1, SIZE[first[0]])[0] - ends[i]) / PIX[first[0]] / 3)
        if mid: out += [[X[0, 1] / .001], (X[1] - X[0])[[0, 2]] / .002]
        out.append(np.diff(X, 3, axis=0).ravel() / (.05 * L)); d = np.linalg.norm(np.diff(X, axis=0), axis=1); out.append(np.diff(d) / (.5 * d.mean() + 1e-6)); out.append((X - X0).ravel() / .25); out.append(np.maximum(0, -X[:, 1] - .874) / .002); out.append(np.maximum(0, -3.648 - X[:, 0]) / .003)
        if name in TIGHT: out.append((X[:, 1] - np.interp(X[:, 0], *XY)) / TIGHT[name] if XY is not None else (X - X0).ravel() / TIGHT[name])
        return np.concatenate([np.ravel(o) for o in out])
    r = least_squares(res, X0.ravel(), max_nfev=80); P = fine @ r.x.reshape(n, 3)
    e = {k: float(np.sqrt(np.mean(np.concatenate([np.sum(to_line(a, project(CAM[k[0]], P * ([1, -1, 1] if k[-1] == '*' else 1), SIZE[k[0]])) ** 2, 1) for a in runs])))) for k, runs in views.items()}
    return name, P.tolist(), e


if __name__ == '__main__':
    todo = [n for n in G if n != 'fuel' and (len(sys.argv) < 2 or n in sys.argv[1:])]
    with Pool(10) as p: got = p.map(fit, todo, chunksize=1)
    for n, P, e in got: P = np.array(P); print(f'{n:13s}', np.round(P[0], 3), np.round(P[60], 3), np.round(P[-1], 3), ' '.join(f'{k}:{x:.1f}' for k, x in e.items()))
    old = json.load(open('curves2.json')); old.update({n: P for n, P, _ in got}); json.dump(old, open('curves2.json', 'w'))
