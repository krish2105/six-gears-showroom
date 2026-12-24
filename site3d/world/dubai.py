"""A wide road in Dubai in the late afternoon: date palms, sand and flowers, overhead signs, a raised railway and towers of our own design. Traffic keeps right here."""
import numpy as np, math
from kit import Bumps
L = 256.; LANE = dict(road=(-3.3, 36.5)); EMIT = .01; TAR = (.12, .115, .11); EYE = ((20, -.8, 2.0), (70, 6, 9.), 22); SEED = 14; LIFT = .32; EXPO = .4; CELL = .2
def build(c, rng):
    B = Bumps(L, 6); lamps, glow = [], []; T = dict(date=[], bush=[]); add = lambda n, x, y, z, s, dim=1.: T[n].append([round(float(v), 2) for v in (x % L, y, z, s, rng.uniform(0, 6.283), dim)])
    strip = lambda y0, y1, z, tex, tint=(1, 1, 1), step=2.: c.quad((0, y0, z), (L, 0, 0), (0, y1 - y0, 0), tex, tint, step)
    jersey = lambda y, s: [c.quad(*q, 'concrete', (.95, .95, .93), 2.) for q in (((0, y - .30, 0), (L, 0, 0), (0, .16, .30)), ((0, y - .14, .30), (L, 0, 0), (0, .06, .52)), ((0, y - .08, .82), (L, 0, 0), (0, .16, 0)), ((L, y + .30, 0), (-L, 0, 0), (0, -.16, .30)), ((L, y + .14, .30), (-L, 0, 0), (0, -.06, .52)))]
    # ---- right verge: rail, sand, flowers, palms, side road, footpath
    strip(-4.3, -3.3, .02, 'concrete', (.8, .8, .78)); [c.rod((i * 4., -3.9, 0), (i * 4., -3.9, .78), .05, 'plain', (.55, .56, .58), 5, 2) for i in range(int(L / 4))]; c.quad((0, -3.84, .50), (L, 0, 0), (0, 0, .30), 'plain', (.62, .63, .65), 4); c.quad((L, -3.80, .50), (-L, 0, 0), (0, 0, .30), 'plain', (.62, .63, .65), 4)
    strip(-12.4, -4.3, .03, 'sand'); [c.quad((x, -8.2, .06), (w, 0, 0), (0, 2.6, .05), 'flowers', (1, 1, 1), 1.5) for x, w in ((6, 26), (52, 34), (110, 28), (160, 40), (222, 24))]; strip(-13.2, -12.4, .05, 'lawn'); strip(-20.4, -13.2, .02, 'tar', (.95, .95, .95)); c.quad((0, -13.2, 0), (L, 0, 0), (0, 0, .06), 'concrete', step=3); strip(-26., -20.4, .14, 'paving'); strip(-120., -26., .10, 'paving', (.92, .90, .86), 6.)
    for i in range(16): add('date', 8 + i * 16., -10.2, .05, rng.uniform(.92, 1.12)); add('date', 16 + i * 16., -22.6, .12, rng.uniform(.8, 1.))
    for i in range(46): add('bush', rng.uniform(0, L), -rng.uniform(9.2, 12.), .03, rng.uniform(.22, .5))
    # ---- the middle with palms, the far barrier
    c.box((0, 14.7, 0), (L, 19.3, .22), 'concrete', (.95, .95, .92), 2., 'xXz', {'Z': ('sand', (1, 1, 1))}); jersey(14.9, 1); jersey(19.1, 1); [add('date', i * 16., 17., .2, rng.uniform(.9, 1.1)) for i in range(16)]; [c.quad((x, 16., .25), (20, 0, 0), (0, 2., .03), 'flowers', step=1.5) for x in (22, 86, 150, 214)]; jersey(36.7, 1); strip(37., 60., .04, 'sand', (1, 1, 1), 3.)
    for i in range(8): # tall lamps with two arms
        x = 16 + i * 32.; c.rod((x, 17., .2), (x, 17., 12.5), .13, 'plain', (.78, .79, .80), 8, 3, .07)
        for s in (-1, 1): c.rod((x, 17., 12.4), (x, 17. + s * 2.6, 12.9), .05, 'plain', (.78, .79, .80), 5, 2); c.box((x - .16, 17. + s * 2.6 - .4, 12.86), (x + .16, 17. + s * 2.6 + .4, 12.96), 'plain', (.6, .6, .62), 1)
    # ---- raised railway
    for i in range(8): x = 12 + i * 32.; c.rod((x, 45., 0), (x, 45., 7.0), 1.0, 'concrete', (1, 1, .98), 14, 1.6); c.grid(np.array([[(x + .95 * a, 45. + b * w, z) for b in np.linspace(-1, 1, 5)] for a, w, z in ((-1, 1., 6.6), (-1, 4.2, 8.0), (1, 4.2, 8.0), (1, 1., 6.6))]), 'concrete', 4, (.95, .95, .93))
    c.box((0, 40.6, 8.0), (L, 49.4, 8.7), 'concrete', (1, 1, .98), 3., 'xX'); [c.box((0, y, 8.7), (L, y + .2, 9.7), 'concrete', (1, 1, .98), 3., 'xXz') for y in (40.6, 49.2)]
    # ---- overhead signs
    gx = 118.; [c.rod((gx, y, 0), (gx, y, 7.4), .19, 'plain', (.72, .73, .75), 8, 2.) for y in (-4.6, 14.9)]; [c.rod((gx, -4.6, z), (gx, 14.9, z), .08, 'plain', (.72, .73, .75), 6, 3.) for z in (6.4, 7.3)]; [c.rod((gx, -4.6 + i * 1.95, 6.4 + .9 * (i % 2)), (gx, -4.6 + (i + 1) * 1.95, 7.3 - .9 * (i % 2)), .035, 'plain', (.72, .73, .75), 4, 3.) for i in range(10)]
    for k, y in ((0, 3.9), (1, 11.6)): c.quad((gx - .22, y, 5.6), (0, -5.0, 0), (0, 0, 3.0), f'sign{k}', step=1.5); c.quad((gx - .14, y - 5., 5.6), (0, 5., 0), (0, 0, 3.), 'plain', (.35, .36, .38), 3)
    for x in (44., 196.): c.rod((x, -4.9, 0), (x, -4.9, 3.2), .05, 'plain', (.7, .7, .7), 6, 2); c.quad((x - .06, -4.42, 2.4), (0, -.96, 0), (0, 0, .96), 'limit'); c.quad((x - .03, -5.38, 2.4), (0, .96, 0), (0, 0, .96), 'plain', (.35, .36, .38), 1)
    # ---- towers: every one built from stacked rings, so they can turn, taper and step back
    def tower(x, y, w, d, h, k, kind, top=.0):
        n = 28 if kind == 'round' else 4; m = max(2, int(h / 12)); tint = np.array([1, 1, 1.]) * rng.uniform(.85, 1.1); at0 = rng.integers(0, 3) * 4.
        def ring(z, s=1., a=0.):
            if n == 4: P = np.array([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]) * s
            else: t = np.arange(n) * 2 * math.pi / n; P = np.stack([np.cos(t) * w / 2, np.sin(t) * d / 2], -1) * s
            ca, sa = math.cos(a), math.sin(a); return np.stack([x + P[:, 0] * ca - P[:, 1] * sa, y + P[:, 0] * sa + P[:, 1] * ca, np.full(n, z)], -1)
        def cap(R): c.mesh(np.concatenate([R, R.mean(0, keepdims=True)]), [[i, (i + 1) % n, n, n] for i in range(n)], np.tile([(c.A['concrete']['box'][0] + c.A['concrete']['box'][2]) / 2, (c.A['concrete']['box'][1] + c.A['concrete']['box'][3]) / 2], (n + 1, 1)), (.8, .8, .8))
        def wall(R0, R1, z0): # one storey block, every face cut to the 16 m picture
            for i in range(n):
                a, b, e, f = R0[i], R0[(i + 1) % n], R1[(i + 1) % n], R1[i]; l = np.linalg.norm(b - a); q = max(1, int(round(l / 8)))
                for j in range(q):
                    u0, u1 = j / q, (j + 1) / q; P = np.array([a + (b - a) * u0, a + (b - a) * u1, f + (e - f) * u1, f + (e - f) * u0]); bx = c.A[f'facade{k}']['box']; per = 16.; H_ = R1[0, 2] - z0; tu = lambda v: (lambda t: t if int(math.floor(v0_ / per)) % 2 == 0 else 1 - t)((v - math.floor(v0_ / per) * per) / per); v0_ = j * l / q + .01 + (i * 16 if n == 4 else i * l); U0, U1 = tu(v0_ - .01), tu(v0_ - .01 + min(l / q, 8.)); v0_ = z0 + .01; W0, W1 = tu(z0), tu(z0 + H_)
                    c.mesh(P, [[0, 1, 2, 3]], [(bx[0] + min(max(U, .003), .997) * (bx[2] - bx[0]), bx[3] - min(max(W_, .003), .997) * (bx[3] - bx[1])) for U, W_ in ((U0, W0), (U1, W0), (U1, W1), (U0, W1))], tint, 2)
        fs = {'box': lambda t: (1., 0.), 'taper': lambda t: (1 - .34 * t ** 1.6, 0.), 'twist': lambda t: (1 - .10 * t, 1.25 * t), 'round': lambda t: (1 - .22 * t ** 2, 0.), 'steps': lambda t: ([1., .84, .66, .46][min(3, int(t * 4))], 0.), 'lean': lambda t: (1 + .16 * math.sin(math.pi * t), .0)}[kind]; Z = np.arange(0, h + .1, 8.); s0 = None
        for z0, z1 in zip(Z, Z[1:]):
            a = fs(z0 / Z[-1]); b = fs((z1 / Z[-1]) - (1e-6 if kind == 'steps' else 0)); a = b if kind == 'steps' else a
            if s0 is not None and kind == 'steps' and s0 != a[0]: cap(ring(z0, s0, 0))
            wall(ring(z0, *a), ring(z1, *b), z0); s0 = b[0]
        e = fs(1 - 1e-6); R = ring(Z[-1], *e); cap(R); zt = Z[-1]
        if top: c.rod((x, y, zt), (x, y, zt + top), 1.1, 'plain', (.82, .84, .86), 8, 8, .10)
        else: q = R.mean(0) + (R - R.mean(0)) * .62; lo, hi = q.min(0), q.max(0); c.box((lo[0], lo[1], zt), (hi[0], hi[1], zt + 5), 'concrete', (.8, .8, .8), 4., 'z')
        c.box((x - w * .62, y - d * .60, .1), (x + w * .62, y + d * .60, 9.), 'concrete', (1.0, .97, .9), 4., 'z') if n == 4 and rng.random() < .5 else None
    for q in ((22, -46, 26, 26, 168, 0, 'box', 34), (66, -52, 30, 24, 112, 2, 'steps'), (106, -44, 22, 22, 208, 3, 'taper', 40), (146, -50, 28, 24, 96, 4, 'box'), (184, -48, 25, 25, 184, 5, 'twist'), (228, -50, 30, 26, 136, 1, 'round', 18),
              (40, -96, 30, 30, 232, 3, 'steps', 46), (128, -100, 34, 30, 184, 0, 'lean'), (208, -98, 30, 30, 248, 1, 'taper', 50),
              (14, 76, 28, 28, 144, 5, 'steps', 20), (58, 72, 26, 24, 200, 1, 'taper', 36), (100, 78, 32, 26, 120, 2, 'box'), (142, 73, 24, 24, 232, 0, 'twist', 0), (186, 76, 30, 28, 160, 3, 'round', 26), (232, 74, 28, 26, 104, 4, 'steps'),
              (80, 124, 36, 32, 264, 0, 'steps', 60), (170, 126, 34, 34, 200, 2, 'taper')): tower(*q)
    c.trees = T; return lamps, glow
