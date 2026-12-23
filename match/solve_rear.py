"""Place two more photos of the car's back, keeping the first three cameras where they are, and find the rear points in 3D.
D: free-licence photo of the same 2023 Topline (Dairokkan9, CC BY-SA 4.0). E: a GT from the other rear corner (DriveSpark, CC BY 3.0); the car is symmetrical, so its left side doubles as a view of the right."""
import json, sys
import numpy as np
import solve
from solve import project, SIZE, SIG
from lm import least_squares
SIZE.update(D=(4096, 2304), E=(1920, 1079)); SIG.update(D=5., E=3.)
S = json.load(open('solved-front.json')); CAM = {k: np.array(v) for k, v in S['cams'].items() if k in 'ABC'}; OLD = {k: np.array(v) for k, v in S['points'].items()}
R = {  # points already solved from the front, now seen again
 'quarter_tip': {'D': (2160, 618), 'E*': (1012.8, 271)}, 'handle_f': {'D': (3357, 889), 'E*': (451.5, 452.5)}, 'handle_r': {'D': (3223, 891), 'E*': (516, 445)}, 'handle2_f': {'D': (2725.8, 920), 'E*': (762.3, 416)},
 'pillar_b': {'D': (3099, 701), 'E*': (565.5, 366)}, 'arrow_tip': {'D': (3812, 822), 'E*': (208.5, 466)}, 'arrow_low': {'D': (3747, 868), 'E*': (242, 476)}, 'arrow_top': {'D': (3717, 807.5), 'E*': (260, 443)},
 'hub_f': {'D': (3888.7, 1336.7), 'E*': (157, 690)}, 'hub_r': {'D': (2407.8, 1834), 'E*': (927, 772)}}
N = {  # new points
 'lamp2_top': {'B': (136.8, 342.8), 'D': (1915, 981), 'E*': (1143.8, 389.4)}, 'lamp2_low': {'B': (104, 378.6), 'D': (1801, 1228), 'E*': (1205, 478.8)},
 'lid_lamp_low': {'D': (1284.7, 1230.9), 'E*': (1417.5, 470)}, 'lid_lamp_top': {'D': (1293.6, 1006.8), 'E*': (1406, 380)}, 'lamp2_tip': {'D': (925.4, 1090), 'E*': (1539.4, 412.5), 'D*': (297.6, 1039.5)},
 'lamp2_low_in': {'D': (1284.7, 1230.9), 'D*': (141.7, 1116.6), 'E': (1801.9, 459.4)},
 'lid_lip': {'D': (1329, 861), 'D*': (138.7, 797.5)}, 'lid_low': {'D': (1247.5, 1396), 'E*': (1428.8, 536.3)}, 'glass2_low': {'D': (1749, 671), 'D*': (576.6, 643), 'E*': (1202.5, 275)}, 'glass2_top': {'D': (2226.6, 326), 'E*': (970, 170)},
 'badge2': {'D': (557.3, 950.4), 'E': (1666.3, 370.6)},
 'door2_top': {'B': (310, 309.3), 'D': (2425.8, 710), 'E*': (892.8, 327.5)}, 'door2_crease': {'B': (293.6, 348.4), 'D': (2496, 917.6), 'E*': (878.5, 402.5)}, 'handle2_r': {'B': (309, 351), 'D': (2545.3, 923.5), 'E*': (848.5, 410)},
 'door2_low': {'B': (392.7, 506.8), 'D': (2776, 1645)}, 'doors_low': {'B': (561.5, 514.6), 'D': (3203.7, 1539)}, 'seam2_arch': {'B': (209, 420.9), 'D': (2291.8, 1371)}, 'bumper2_low': {'B': (166.3, 520.6), 'D': (2061, 1966.4)},
}
PLATE_D = np.array([(878, 1124), (854.2, 1303.7), (358.4, 1248.7), (376, 1072)], float)
if 'lamp2_low_in' in N: del N['lid_lamp_low']; N['lamp2_low_in']['E*'] = (1417.5, 470)
old, new = [n for n in R if not n.startswith('hub')], list(N); names = old + new
OBS = [(names.index(n) if n in names else n, k, np.array(uv, float)) for n, d in {**R, **N}.items() for k, uv in d.items()]
G0 = dict(lamp2_top=(-3.2, -.82, .95), lamp2_low=(-3.35, -.8, .85), lid_lamp_top=(-3.55, -.6, .95), lamp2_tip=(-3.65, -.42, .9), lamp2_low_in=(-3.55, -.6, .8), lid_lip=(-3.5, -.6, 1.05), lid_low=(-3.6, -.6, .7), glass2_low=(-3.1, -.55, 1.12), glass2_top=(-2.4, -.5, 1.40), badge2=(-3.6, 0, 1.0),
          door2_top=(-2.6, -.75, 1.07), door2_crease=(-2.65, -.85, .95), handle2_r=(-2.5, -.85, .95), door2_low=(-2.2, -.84, .3), doors_low=(-1.55, -.84, .3), seam2_arch=(-2.95, -.87, .65), bumper2_low=(-3.1, -.85, .3))


def res(v, detail=False):
    cams = {**CAM, 'D': v[:7], 'E': v[7:14]}; plate = v[14:17]; X = v[19:].reshape(-1, 3); out, info = [], []
    P3 = {**{n: X[i] for i, n in enumerate(names)}, 'hub_f': np.array([0, v[17], .308]), 'hub_r': np.array([-2.651, v[18], .308])}
    for i, k, uv in OBS:
        n = i if isinstance(i, str) else names[i]; e = project(cams[k[0]], P3[n] * ([1, -1, 1] if k[-1] == '*' else 1), SIZE[k[0]])[0] - uv; out.append(e / SIG[k[0]] / (2 if n.startswith(('arrow', 'crease', 'bumper2')) else 1))
        if detail: info.append((n, k, float(np.hypot(*e))))
    for i, n in enumerate(old): out.append((X[i] - OLD[n]) / .004)
    c = np.stack([plate[0] - np.array([1, -1, -1, 1]) * .06 * np.sin(plate[2]), np.array([-.25, -.25, .25, .25]), plate[1] + np.array([1, -1, -1, 1]) * .06 * np.cos(plate[2])], -1); out.append(((project(cams['D'], c, SIZE['D']) - PLATE_D) / 8).ravel())
    ix = names.index; out.append([X[ix('badge2'), 1] / .002, cams['D'][5] / .05, cams['E'][5] / .05, plate[2] / .3, (v[17] + .815) / .012, (v[18] + .808) / .012, (X[ix('badge2'), 0] - BADGE_X) / .004]); out.append(np.maximum(0, -X[:, 1] - .876) / .003); out.append(np.maximum(0, -3.645 - X[:, 0]) / .004)
    out = np.concatenate([np.ravel(o) for o in out]); return (out, info, P3) if detail else out


BADGE_X = float(sys.argv[1]) if len(sys.argv) > 1 else -3.585     # the lid sits a little inside the car's official length of 4561 mm


def attempt(t):
    D = [-6.3, -3.6, 1.6, np.radians(38), np.radians(-8), 0, np.log(1.2)]; E = [-7, 3.8, 1.35, np.radians(-35), np.radians(-7), 0, np.log(1.2)]
    v = np.concatenate([D, E, [-3.62, .87, 0, -.815, -.808], np.concatenate([OLD[n] for n in old] + [np.array(G0[n], float) for n in new])]); v[:14] += np.random.default_rng(t).normal(0, 1, 14) * np.tile([.5, .5, .15, .06, .03, 0, .2], 2) * (t > 0)
    return least_squares(res, v, max_nfev=150)


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(7) as p: got = sorted(p.map(attempt, range(7)), key=lambda r: r.cost)
    print('best costs', [round(r.cost, 1) for r in got[:6]]); v = got[0].x; _, info, P3 = res(v, True)
    for k, c in (('D', v[:7]), ('E', v[7:14])): print(k, 'at', np.round(c[:3], 3), 'yaw/pitch/roll', np.round(np.degrees(c[3:6]), 2), 'field of view', round(np.degrees(2 * np.arctan(.5 / np.exp(c[6]))), 1))
    print('plate x z tilt', np.round(v[14:17], 3))
    for n in list(P3): print(f'{n:13s}', np.round(P3[n], 3), ' '.join(f'{k}:{e:.1f}' for m, k, e in info if m == n), '' if n not in OLD else 'moved %.0f mm' % (np.linalg.norm(P3[n] - OLD[n]) * 1000))
    S['cams'].update(D=list(v[:7]), E=list(v[7:14])); S['points'].update({n: list(map(float, P3[n])) for n in new + ['hub_f', 'hub_r']}); S['plate2'] = list(map(float, v[14:17])); json.dump(S, open('solved.json', 'w') if len(sys.argv) < 3 else sys.stderr if 0 else open(sys.argv[2], 'w'), indent=1)
