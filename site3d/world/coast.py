"""A road along the sea at sunset: beach and boats on the left, palms, old houses and a laterite wall on the right."""
import numpy as np, math
from kit import Bumps
L = 192.; LANE = dict(road=(-5.7, 2.2)); EMIT = 7.; TAR = (.10, .095, .09); EYE = ((20, -.8, 1.9), (60, 6, 2.0), 24); SEED = 9; LIFT = .24; EXPO = -1.
SEA = dict(level=-2.35, start=27.)
def build(c, rng):
    B = Bumps(L, 6); lamps, glow = [], []; T = dict(coconut=[], bush=[], small=[]); add = lambda n, x, y, z, s, dim=1.: T[n].append([round(float(v), 2) for v in (x % L, y, z, s, rng.uniform(0, 6.283), dim)]); st = 1.5; X = np.arange(0, L + .01, st); nx = len(X)
    rowz = lambda y, z: np.stack([X, np.broadcast_to(y, nx), np.broadcast_to(z, nx)], -1)
    # ---- left: verge, painted stones, sand down to the water
    ys = [2.2, 2.8, 3.6, 4.6, 6, 8, 10.5, 13.5, 17, 21, 25, 29, 34, 40]; beach = lambda x, y: np.interp(y, [2.2, 3.6, 6, 12, 22, 29, 40], [0, .02, -.45, -1.25, -1.95, -2.45, -3.3]) + (.30 * B(x, y, 9, 3) + .10 * B(x, y + 60, 2.8, 2)) * np.clip((y - 3) / 3, 0, 1) * np.clip((30 - y) / 6, 0, 1); P = np.stack([rowz(y, beach(X, np.full(nx, float(y)))) for y in ys], 1); wet = 1 - .45 * np.clip((P[..., 1] - 22) / 5, 0, 1); t = np.stack([wet * 1.0, wet * .97, wet * .92], -1); n_ = B(P[:-1, :-1, 0], P[:-1, :-1, 1] * 2, 10, 3); c.grid(P, np.where((P[:-1, :-1, 1] < 6.5) & (n_ > -.02) | (P[:-1, :-1, 1] < 2.7), 'grass', 'sand'), 4, t)
    for i in range(int(L / 4.)): x = i * 4. + .6; c.box((x, 2.72, -.05), (x + .34, 3.02, .62), 'stone', (.93, .92, .88), .5, 'z'); c.box((x - .006, 2.714, .34), (x + .346, 3.026, .50), 'plain', (.055, .055, .06), .5, 'zZ')
    for i in range(int(L / 4.) - 1): c.rod((i * 4. + .94, 2.87, .44), (i * 4. + 4.6, 2.87, .44), .035, 'plain', (.86, .86, .82), 5, 4)
    def boat(x, y, a, col, s=1.): # a wooden fishing boat pulled up on the sand
        n, m = 14, 6; ca, sa = math.cos(a), math.sin(a); z0 = float(beach(np.array([x]), np.array([float(y)]))[0]) - .10; Q = np.zeros((n + 1, 2 * m + 1, 3)); R_ = np.zeros_like(Q); C = np.zeros_like(Q)
        for i in range(n + 1):
            u = i / n * 2 - 1; w = (1 - abs(u) ** 2.6) * .82 * s + .02; sheer = (.78 + .55 * u * u * (1.25 if u > 0 else .8)) * s; keel = (.24 * abs(u) ** 3) * s
            for j in range(2 * m + 1): v = j / m - 1; p = np.array([u * 3.2 * s, w * np.sign(v) * abs(v) ** .62, keel + (sheer - keel) * abs(v) ** 1.9]); Q[i, j] = [x + p[0] * ca - p[1] * sa, y + p[0] * sa + p[1] * ca, z0 + p[2]]; C[i, j] = (.93, .92, .86) if abs(v) > .90 else col if abs(v) > .55 else (.12, .13, .16)
        c.grid(Q[:, ::-1], 'wood', 4, C[:, ::-1] * 1.5); In = Q.copy(); In[..., 2] += .05; mid = Q[:, m:m + 1]; In = mid + (Q - mid) * .93; In[..., 2] = np.maximum(Q[..., 2] - .02, z0 + .24 * s); c.grid(In, 'wood', 4, (1., .9, .8)); [c.box((x + q * ca - .12, y + q * sa - .55 * s, z0 + .55 * s), (x + q * ca + .12, y + q * sa + .55 * s, z0 + .60 * s), 'wood', (1, .9, .8), 1) for q in (-1.3 * s, .2 * s, 1.5 * s)]
    boat(30., 12.5, 1.9, (.10, .34, .62)); boat(38., 14., 1.75, (.72, .16, .12)); boat(43.6, 12.2, 2.05, (.10, .46, .34), .9); boat(112., 15., .5, (.86, .55, .08)); boat(158., 11.5, 2.2, (.12, .30, .58), 1.05)
    for i in range(26): x = i * L / 26 + rng.uniform(-2.5, 2.5); y = rng.choice([4.4, 5.2, 7.5, 9.5]) + rng.uniform(-.4, .6); add('coconut', x, y, float(beach(np.array([x % L]), np.array([y]))[0]) - .15, rng.uniform(.72, 1.12), rng.uniform(.85, 1.))
    for i in range(42): x = rng.uniform(0, L); y = rng.uniform(3.3, 5.6); add('bush', x, y, float(beach(np.array([x]), np.array([y]))[0]) - .1, rng.uniform(.16, .42), .9)
    # ---- a small shack with lamps on the beach side
    sx, sy = 84., 7.4; z = -.55; c.box((sx, sy, z - .3), (sx + 5., sy + 3.2, z + .1), 'wood', (.8, .8, .8), .7, 'z'); [c.rod((sx + a, sy + b, z), (sx + a, sy + b, z + 2.5), .06, 'wood', (.7, .62, .5), 6) for a in (.1, 2.5, 4.9) for b in (.1, 3.1)]
    for s_ in (-1, 1): p0 = np.array([[(sx - .5 + 6. * i / 6, sy + 1.6 + s_ * (2.3 - 2.3 * j / 3), z + 2.35 + 1.15 * j / 3) for j in range(4)] for i in range(7)]); c.grid(p0 if s_ < 0 else p0[:, ::-1], 'wood', 3, (1.0, .82, .56)); c.grid(p0[:, ::-1] - [0, 0, .04] if s_ < 0 else p0 - [0, 0, .04], 'wood', 3, (.6, .5, .36))
    c.box((sx + .3, sy + .3, z + .1), (sx + 4.7, sy + .42, z + 1.05), 'wood', (.42, .62, .66), .7, 'z'); c.box((sx + .2, sy + .15, z + 1.05), (sx + 4.8, sy + .6, z + 1.10), 'wood', (.9, .8, .7), .7); c.quad((sx + .3, sy - .1, z + 2.0), (4.4, 0, 0), (0, 0, .62), 'shack', step=1); [(glow.append([sx + .4 + i * .6, sy - .15, z + 2.72 - .10 * (i % 2), .22, 1., .74, .36]), c.box((sx + .37 + i * .6, sy - .18, z + 2.69 - .10 * (i % 2)), (sx + .43 + i * .6, sy - .12, z + 2.75 - .1 * (i % 2)), 'bulb', step=2)) for i in range(8)]; lamps.append(((sx + 2.5, sy + 1.4, z + 2.2), (1., .72, .38), 90, .5, (0, -.3, -1)))
    # ---- right: verge, laterite wall, palms, houses behind
    land = lambda x, y: .10 * np.clip((-5.7 - y), 0, 1) + .22 * B(x, y, 12, 3) * np.clip((-6.4 - y) / 2, 0, 1); ys = [-5.7, -6.3, -7.0, -8, -9.5, -11.5, -14, -18, -23, -29, -37, -48, -62]; P = np.stack([rowz(y, land(X, np.full(nx, float(y)))) for y in ys], 1); t = np.stack([1. + .5 * B(P[..., 0], P[..., 1], 15, 3)] * 3, -1) * np.array([1., .98, .9]); q = B(P[:-1, :-1, 0], P[:-1, :-1, 1], 14, 3); c.grid(P[:, ::-1], np.where(q > .02, 'sand', 'grass')[:, ::-1], 4, t[:, ::-1])
    gates = [(47., 51.), (103., 107.), (163., 167.)]; x = 0.
    while x < L - .1: # wall with gaps at the gates
        g = next((g for g in gates if g[0] <= x < g[1]), None)
        if g: [c.box((q_ - .28, -8.9, 0), (q_ + .28, -8.3, 1.9), 'laterite', (1.05, 1., .95), .6, 'z') for q_ in g]; x = g[1]; continue
        e = min([g[0] for g in gates if g[0] > x] + [L]); c.box((x, -8.8, 0), (e, -8.42, 1.15), 'laterite', (1, 1, 1), 1.2, 'z'); c.box((x, -8.86, 1.15), (e, -8.36, 1.25), 'stone', (.8, .76, .7), 1.6); x = e
    def house(x, y, w, d, h, col, trim=(.98, .97, .93)):
        c.box((x, y - d, 0), (x + w, y, h), 'wall', col, 1., 'zZ'); n = max(2, int(w / 2.6)); bw = w / n; [c.box((x - .02, y - d - .02, zz), (x + w + .02, y + .02, zz + .16), 'plain', trim, 2, 'zZ') for zz in (0.02, h - .16)]; [c.box((xx - .13, y - .05, 0), (xx + .13, y + .06, h), 'plain', trim, 1.5, 'zZ') for xx in (x + .1, x + w - .1)]
        for i in range(n):
            m = x + (i + .5) * bw
            if i == n // 2: c.quad((m + .55, y + .03, .1), (-1.1, 0, 0), (0, 0, 2.2), 'door', step=1)
            else: lit = rng.random() < .55; c.quad((m + .5, y + .03, .85), (-1.0, 0, 0), (0, 0, 1.55), 'windowlit' if lit else 'window', step=1); [c.quad((q_, y + .05, .85), (-.5, 0, 0), (0, 0, 1.55), 'shutter', step=1) for q_ in (m + 1.02, m - .52)]; lit and glow.append([m, y + .3, 1.6, .9, 1., .66, .30])
        o = .75; rz = h + 1.9 # hipped roof with tiles, porch in front
        A, B_, C_, D_ = np.array([x - o, y - d - o, h - .1]), np.array([x + w + o, y - d - o, h - .1]), np.array([x + w + o, y + o, h - .1]), np.array([x - o, y + o, h - .1]); r0, r1 = np.array([x + d * .45, y - d / 2, rz]), np.array([x + w - d * .45, y - d / 2, rz]); f = lambda a, b, e, g, n=8, m=6: np.array([[(a * (1 - i / n) + b * (i / n)) * (1 - j / m) + (g * (1 - i / n) + e * (i / n)) * (j / m) for j in range(m + 1)] for i in range(n + 1)])
        for q_ in ((A, B_, r1, r0), (C_, D_, r0, r1), (B_, C_, r1, r1), (D_, A, r0, r0)): c.grid(f(*q_), 'tiles', 3, (1, 1, 1))
        c.quad(tuple(A - [0, 0, .02]), (0, d + 2 * o, 0), (w + 2 * o, 0, 0), 'wood', (.6, .5, .4), 2); px0, px1 = x + w * .22, x + w * .78; c.box((px0, y, 0), (px1, y + 1.9, .28), 'stone', (.8, .78, .74), 1., 'z'); [c.rod((xx, y + 1.75, .28), (xx, y + 1.75, 2.35), .09, 'plain', trim, 8, 1.) for xx in np.linspace(px0 + .15, px1 - .15, 4)]; c.grid(np.array([[(px1 + .3 - (px1 - px0 + .6) * i / 6, y + 2.2 - 2.2 * j / 3, 2.32 + .75 * j / 3) for j in range(4)] for i in range(7)]), 'tiles', 3, (1, 1, 1)); lamps.append((((px0 + px1) / 2, y + .9, 2.2), (1., .70, .36), 70, .3, (0, 0, -1))); glow.append([(px0 + px1) / 2, y + 1., 2.15, .7, 1., .72, .38])
    house(40., -13., 13., 8., 3.5, (.96, .74, .30)); house(97., -12.5, 12., 8., 3.6, (.42, .62, .74)); house(154., -14., 14., 8.5, 3.5, (.80, .42, .34)); house(68., -30., 12., 8., 3.4, (.92, .90, .84)); house(128., -31., 12., 8., 3.4, (.56, .70, .50))
    for i in range(58):
        x = rng.uniform(0, L); y = -rng.uniform(9.4, 46) if i > 14 else -rng.uniform(6.5, 8.0)
        if any(a - 2 < x < a + 16 and -23 < y < -9.2 for a in (40, 97, 154)) or any(a - 2 < x < a + 14 and -40 < y < -27 for a in (68, 128)): continue
        add('coconut' if rng.random() < .75 else 'small', x, y, .05, rng.uniform(.75, 1.15), rng.uniform(.7, .95))
    for i in range(60): add('bush', rng.uniform(0, L), -rng.choice([6.6, 7.2, 8.1, 9.3, 10.5]) + rng.uniform(-.2, .2), -.02, rng.uniform(.18, .55), .9)
    c.rod((60., 3.4, 0), (60., 3.4, 3.0), .05, 'plain', (.5, .5, .5), 6, 2); c.quad((59.93, 4.35, 1.9), (0, -1.9, 0), (0, 0, .67), 'board', step=1)
    for i in range(6): # old street lamps by the wall
        x = 14 + 32. * i; c.rod((x, -6.6, 0), (x, -6.6, 5.2), .055, 'plain', (.12, .16, .15), 7, 2.2, .04); c.rod((x, -6.6, 5.15), (x, -5.7, 5.3), .025, 'plain', (.12, .16, .15), 5); c.box((x - .12, -5.86, 5.16), (x + .12, -5.56, 5.26), 'bulb', step=2); glow.append([x, -5.7, 5.18, .9, 1., .76, .46])
    c.trees = T; return lamps, glow
