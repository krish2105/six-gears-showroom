"""Find where three photos of the car were taken from, and where the marked points are in 3D.
Car space, metres: x forward (0 at the front axle), y left (0 at the middle), z up (0 on the ground)."""
import json, sys
import numpy as np
from lm import least_squares

SIZE = {'A': (4096, 2304), 'B': (1280, 720), 'C': (1280, 960)}
SIG = {'A': 5.0, 'B': 1.8, 'C': 2.2}          # how well a point can be read, in photo pixels
# name: {photo: (x, y)}; the car's right side. A trailing * marks the mirror image on the left side.
P = {
 'lamp_outer':   {'A': (2035, 1057), 'B': (1078.3, 387.8)},
 'bonnet_lamp':  {'A': (2255, 1044), 'B': (1097, 382), 'C': (209.4, 419.7)},
 'lamp_tip':     {'A': (2838, 1222), 'C': (377, 509.4), 'A*': (3642, 1138), 'C*': (1000, 509)},
 'lamp_bottom':  {'A': (2563, 1301.5), 'C': (256.8, 546.2)},
 'roundel':      {'A': (3304, 1195), 'C': (692.6, 520.8)},
 'bumper_arch':  {'A': (1820, 1228.6), 'B': (1036.7, 426.1)},
 'arrow_tip':    {'A': (1549.5, 962), 'B': (914.4, 381.1)},
 'arrow_top':    {'A': (1415.6, 916.4), 'B': (857, 375.5)},
 'arrow_low':    {'A': (1398.7, 991.8), 'B': (859.4, 391.4)},
 'tri_front':    {'A': (1509, 766), 'B': (865.6, 342.8)},
 'bonnet_rear':  {'A': (1655, 748.7), 'B': (910.8, 335.8), 'A*': (2950, 700)},
 'crease_door':  {'A': (1426, 834.6), 'B': (853.3, 356.1)},
 'chrome_low':   {'A': (2685, 1279), 'C': (295.4, 538.8)},
 'bonnet_inner': {'A': (2775, 1124), 'C': (356.8, 464.6)},
 'quarter_tip':  {'A': (330.5, 500.5), 'B': (248.6, 289.9)},
 'handle_f':     {'A': (877.8, 854), 'B': (628.4, 371.6)},
 'handle_r':     {'A': (756, 826), 'B': (567.3, 369.2)},
 'handle2_f':    {'A': (419.7, 741.8), 'B': (367.3, 352.9)},
 'pillar_b':     {'A': (807, 654), 'B': (552.9, 324)},
 'screen_top':   {'A': (1299, 285), 'C': (396, 185), 'C*': (839, 191)},
 'screen_low':   {'A': (1598.8, 688), 'C': (318, 312), 'C*': (944, 317)},
 'hub_f':        {'A': (1707, 1687), 'B': (975, 533)},
 'hub_r':        {'A': (262, 1325), 'B': (265.3, 517)},
}
PLATE = {'A': [(3110, 1415), (3117, 1583), (3573, 1513), (3572, 1366)]}    # top right, bottom right, bottom left, top left
names = [n for n in P if not n.startswith("hub")] + ["hub_f", "hub_r"]; free = [n for n in names if not n.startswith('hub')]
WB, TYRE_R = 2.651, .308


def rot(r):
    yaw, pitch, roll = r
    f = np.array([np.cos(pitch) * np.cos(yaw), np.cos(pitch) * np.sin(yaw), np.sin(pitch)])
    s = np.cross(f, [0, 0, 1.]); s /= np.linalg.norm(s); u = np.cross(s, f)
    c, k = np.cos(roll), np.sin(roll)
    return np.stack([c * s + k * u, -k * s + c * u, f])


def project(cam, X, size):
    """cam: x y z yaw pitch roll log-focal(in image widths)"""
    q = (np.atleast_2d(X) - cam[:3]) @ rot(cam[3:6]).T
    f = np.exp(cam[6]) * size[0]
    return np.stack([size[0] / 2 + f * q[:, 0] / q[:, 2], size[1] / 2 - f * q[:, 1] / q[:, 2]], -1)


def unpack(v):
    cams = {k: v[i * 7:i * 7 + 7] for i, k in enumerate('ABC')}
    extra, X = v[21:27], v[27:].reshape(-1, 3)
    pts = dict(zip(free, X))
    pts['hub_f'], pts['hub_r'] = np.array([0, extra[0], TYRE_R]), np.array([-WB, extra[0] + .0075, TYRE_R])
    return cams, extra, pts


OBS = [(n, k, np.array(uv, float)) for n in names for k, uv in P[n].items()]
GROUP = {}
for c in 'ABC':
    o = [(names.index(n), k, uv) for n, k, uv in OBS if k[0] == c]
    GROUP[c] = (np.array([i for i, _, _ in o]), np.array([[1, -1 if k.endswith('*') else 1, 1] for _, k, _ in o]), np.array([uv for _, _, uv in o]),
                np.array([SIG[c] * (1.2 if k.endswith('*') else 1) * (3 if names[i].startswith('screen') else 1) for i, k, _ in o])[:, None], [(names[i], k) for i, k, _ in o])
HANDLES = [names.index(n) for n in ('handle_f', 'handle_r', 'handle2_f')]
ROUNDEL = names.index('roundel'); PY_, PS = np.array([-.25, -.25, .25, .25]), np.array([1, -1, -1, 1]) * .06


def residuals(v, detail=False):
    cams = {k: v[i * 7:i * 7 + 7] for i, k in enumerate('ABC')}; extra = v[21:27]
    X = np.concatenate([v[27:].reshape(-1, 3), [[0, extra[0], TYRE_R], [-WB, extra[0] + .0075, TYRE_R]]])
    out, info = [], []
    for c, (i, m, uv, sig, who) in GROUP.items():
        d = project(cams[c], X[i] * m, SIZE[c]) - uv; out.append((d / sig).ravel())
        if detail: info += [(n, k, float(np.hypot(*e))) for (n, k), e in zip(who, d)]
    px, pz, tilt = extra[1:4]
    corners = np.stack([px + PS * np.sin(tilt), PY_, pz + PS * np.cos(tilt)], -1)
    out.append(((project(cams['A'], corners, SIZE['A']) - PLATE['A']) / SIG['A']).ravel())
    # weak beliefs: badge on the centre line, hub cap depth, level cameras; nothing is wider than 876 mm and the handles sit close to that
    out.append(np.concatenate([[X[ROUNDEL, 1] / .002, (extra[0] + .80) / .02, extra[3] / .15], [cams[c][5] / .03 for c in 'ABC'], [(cams['B'][6] + .337) / .06],    # B: an ordinary phone lens, about 70 degrees
                              
                               np.maximum(0, -X[:len(free), 1] - .876) / .003, (X[HANDLES, 1] + .865) / .02]))
    out = np.concatenate(out)
    return (out, info) if detail else out


def start():
    A = [3.6, -3.1, 1.6, np.radians(138), np.radians(-13), 0, np.log(1.25)]
    B = [-1.2, -4.6, 1.35, np.radians(90), np.radians(-8), 0, np.log(.75)]
    C = [3.0, 0, 1.25, np.radians(180), np.radians(-10), 0, np.log(.72)]
    guess = dict(screen_top=(-1.1, -.55, 1.42), screen_low=(-.35, -.66, 1.03), lamp_outer=(.45, -.80, .80), bonnet_lamp=(.55, -.72, .84), lamp_tip=(.78, -.42, .72), lamp_bottom=(.75, -.6, .64), roundel=(.86, 0, .70),
                 bumper_arch=(.25, -.86, .68), arrow_tip=(-.25, -.86, .82), arrow_top=(-.45, -.86, .86), arrow_low=(-.45, -.86, .80), tri_front=(-.45, -.78, .98),
                 bonnet_rear=(-.25, -.70, 1.0), crease_door=(-.45, -.83, .93), chrome_low=(.8, -.5, .66), bonnet_inner=(.75, -.42, .78), quarter_tip=(-2.75, -.65, 1.1),
                 handle_f=(-1.3, -.865, .85), handle_r=(-1.5, -.865, .85), handle2_f=(-2.3, -.865, .88), pillar_b=(-1.6, -.82, 1.0))
    return np.concatenate([A, B, C, [-.80, .87, .50, 0, 0, 0], np.concatenate([guess[n] for n in free])])


def attempt(t):
    v = start(); v[:21] += np.random.default_rng(t).normal(0, 1, 21) * np.tile([.3, .3, .1, .04, .03, 0, .15], 3) * (t > 0)
    return least_squares(residuals, v, max_nfev=150)


if __name__ == '__main__':
    from multiprocessing import Pool
    with Pool(7) as pool: found = sorted(pool.map(attempt, range(14)), key=lambda r: r.cost)
    best = found[0]; print('best costs', [round(r.cost, 1) for r in found[:6]])
    cams, extra, pts = unpack(best.x); _, info = residuals(best.x, True)
    print('cost', round(best.cost, 2))
    for c in 'ABC':
        k = cams[c]; print(c, 'at', np.round(k[:3], 3), 'yaw/pitch/roll', np.round(np.degrees(k[3:6]), 2), 'field of view', round(np.degrees(2 * np.arctan(.5 / np.exp(k[6]))), 1))
    print('hub y', round(extra[0], 3), 'plate x, z, tilt', np.round(extra[1:4], 3))
    for n in names: print(f'{n:13s}', np.round(pts[n], 3), ' '.join(f'{k}:{e:.1f}px' for m, k, e in info if m == n))
    json.dump({'cams': {k: list(v) for k, v in cams.items()}, 'points': {k: list(map(float, v)) for k, v in pts.items()}, 'plate': list(extra[1:4])}, open(sys.argv[1], 'w'), indent=1)
