"""A road in the hills in the rainy season: rock on the right, a misty valley on the left. L metres long, then it starts again."""
import numpy as np, math
from kit import Bumps
L = 192.; LANE = dict(road=(-5.6, 2.1)); EMIT = 3.; LIFT = .22; TAR = (.05, .05, .052); EYE = ((20, .6, 1.9), (70, 0, 2.2), 24); SEED = 5
def build(c, rng):
    B = Bumps(L, 4); lamps, glow = [], []; T = dict(fern=[], bush=[], jacaranda=[], small=[]); add = lambda n, x, y, z, s, dim=1.: T[n].append([round(float(v), 2) for v in (x % L, y, z, s, rng.uniform(0, 6.283), dim)])
    st = 1.2; X = np.arange(0, L + .01, st); nx = len(X); green = lambda x, y: np.stack([.74 + .5 * B(x, y, 14, 3), .92 + .5 * B(x, y + 40, 12, 3), .66 + .3 * B(x, y + 80, 18, 2)], -1)
    # ---- right: gutter, cut rock, forest floor above
    wet = lambda x: .80 + .5 * B(x, 7., 16, 3); high = 5.6 + 5.2 * (B(X, 3., 60, 2) + .5); prof = [(0, .03), (.10, .02), (.35, -.22), (.62, .06), (.95, .10)]; S = np.linspace(0, 1, 13); rows = []
    for d, z in prof: rows.append(np.stack([X, np.full(nx, -5.6 - d), np.full(nx, z)], -1))
    for k in S[1:]:
        z = .1 + high * k; out = .95 + high * k * .30 + 1.9 * (k ** 2) + (2.3 * B(X, z * 1.0, 11, 4) + .9 * B(X, z * 2.4 + 50, 3.5, 3)) * min(1, k * 4); ledge = .55 * np.sin(z * 2.2 + 3 * B(X, 0, 20, 2)); rows.append(np.stack([X, -5.6 - np.maximum(out + ledge * k, .75 + .1 * k), z], -1))
    rows = np.stack(rows, 1); tint = np.stack([np.stack([wet(X) * (1. - .28 * min(1, abs(j - 5) < 2)), wet(X) * 1.0, wet(X) * .94], -1) for j in range(rows.shape[1])], 1); tint[:, :5] *= .75; q = np.clip(B(rows[..., 0], rows[..., 2] * 2, 12, 3) * 3 + .5, 0, 1)[..., None]; tint[:, 4:] *= (np.array([1.10, 1.02, .96]) * (1 - q) + np.array([.80, 1.02, .70]) * q)[:, 4:]; tex = np.full((rows.shape[0] - 1, rows.shape[1] - 1), 'rock', dtype='U8'); tex[:, :4] = 'stone'
    c.grid(rows[:, ::-1], tex[:, ::-1], 4, tint[:, ::-1])
    top = rows[:, -1]; up = [top]; D = [1.2, 2.6, 4.4, 7, 10, 14, 19, 25, 33]
    for d in D: up.append(np.stack([X, top[:, 1] - d, top[:, 2] + d * .62 + 2.6 * B(X, d, 22, 3) * min(1, d / 4) + .3], -1))
    up = np.stack(up, 1); c.grid(up[:, ::-1], 'grass', 4, green(up[..., 0], up[..., 1])[:, ::-1])
    on = lambda x, d: np.interp(d, [0] + D, up[int(round((x % L) / st)) % (nx - 1), :, 2]); edge = lambda x: top[int(round((x % L) / st)) % (nx - 1), 1]
    for i in range(46): x = rng.uniform(0, L); d = rng.uniform(1.0, 30) ** 1.; n = 'jacaranda' if rng.random() < .42 else 'small'; add(n, x, edge(x) - d, on(x, d) - .3, rng.uniform(.75, 1.35), .75 + .25 * rng.random())
    for i in range(52): x = rng.uniform(0, L); d = rng.uniform(-.1, 3.5); add('bush', x, edge(x) - d, on(x, d) - .25, rng.uniform(.45, 1.0), .7 + .3 * rng.random())
    FALL = 121.
    for i in range(210): # ferns on the rock and at its foot
        a = int(rng.integers(0, nx - 1)); j = int(rng.choice([4, 5, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])); p = rows[a, j]
        if abs(p[0] - FALL) < 2.2: continue
        add('fern', p[0], p[1] + .12, p[2] - .16, rng.uniform(.8, 1.9), .55 + .45 * rng.random())
    # ---- waterfall: a sheet of water a little in front of the rock
    a = int(FALL / st); W = 5; col = rows[a - 1:a + W - 1, 3:].copy(); col[..., 1] += .28; col[..., 1] = np.maximum.accumulate(col[..., 1][:, ::-1], 1)[:, ::-1]; k = np.linspace(0, 1, col.shape[1]); n0, m0 = col.shape[:2]; F = []; uv = np.stack(np.meshgrid(np.linspace(0, 1, n0), k, indexing='ij'), -1).reshape(-1, 2)
    for i in range(n0 - 1):
        for j in range(m0 - 1): F.append([i * m0 + j + 1, (i + 1) * m0 + j + 1, (i + 1) * m0 + j, i * m0 + j])
    c.mesh(col.reshape(-1, 3), F, uv, (1, 1, 1), 1); c.fall = [FALL + 2, rows[a, 4, 1] + .6, .3]
    # ---- left: gravel, parapet stones in black and white, the drop, forest below
    c.grid(np.stack([np.stack([X, np.full(nx, y), np.full(nx, z)], -1) for y, z in ((2.1, 0), (2.7, .03), (3.3, .06), (3.9, -.05))], 1), 'gravel', 4, (.72, .74, .66))
    y0 = [3.9, 4.6, 5.8, 7.6, 10, 13, 17, 22, 28, 35, 43, 52, 62, 74, 88]; dn = []
    for y in y0: d = y - 3.9; dn.append(np.stack([X, np.full(nx, y), -.05 - d * .72 - 2.2 * (1 - math.exp(-d * .5)) + (5.0 * B(X, y, 40, 3) + 1.6 * B(X, y + 30, 9, 2)) * min(1, d / 6)], -1))
    dn = np.stack(dn, 1); c.grid(dn, 'grass', 4, green(dn[..., 0], dn[..., 1]) * .92); low = lambda x, y: np.interp(y, y0, dn[int(round((x % L) / st)) % (nx - 1), :, 2])
    for i in range(int(L / 3.2)): x = i * 3.2 + .3; w = (.92, .91, .86) if i % 2 else (.055, .055, .06); jig = rng.uniform(-.02, .02); c.box((x, 2.85 + jig, -.1), (x + 2.3, 3.19 + jig, .74), 'stone', np.array((.95, .94, .90)) * rng.uniform(.86, 1.), .6, 'z'); [c.box((x + a_ - .012, 2.838 + jig, .06), (x + a_ + .575 + .012, 3.202 + jig, .752), 'stone', (.045, .045, .05), .6, 'zxX') for a_ in (0.02, 1.15)]
    for i in range(62): x = rng.uniform(0, L); y = 8.5 + 60 * rng.random() ** 1.25; add('jacaranda' if rng.random() < .6 and y > 15 else 'small', x, y, low(x, y) - .4, rng.uniform(.8, 1.35), .72 + .28 * rng.random())
    for i in range(64): x = rng.uniform(0, L); y = rng.uniform(3.7, 7.5); add('bush', x, y, low(x, y) - .35, rng.uniform(.35, .85), .75 + .25 * rng.random())
    for i in range(70): x = rng.uniform(0, L); y = rng.uniform(2.55, 4.2); add('fern', x, y, -.06, rng.uniform(.4, .95), .7 + .3 * rng.random())
    # ---- signs, milestone
    def sign(x, y, tex, w, h, z=1.55, s=1): c.rod((x, y, 0), (x, y, z + h), .035, 'plain', (.5, .5, .5), 6, 2); c.quad((x - .045, y + w / 2 * s, z), (0, -w * s, 0), (0, 0, h), tex); c.quad((x - .04, y - w / 2 * s, z), (0, w * s, 0), (0, 0, h), 'plain', (.3, .3, .32))
    sign(38., 2.6, 'bend', .95, .95); sign(92., 2.62, 'horn', 1.35, .66); sign(150., 2.6, 'falling', .95, .95); x = 66.; c.box((x, 2.42, 0), (x + .22, 2.80, .62), 'stone', (.9, .9, .86), .4, 'z', {'x': ('milestone', (1, 1, 1))}); c.rod((x, 2.61, .60), (x + .22, 2.61, .60), .19, 'plain', (.86, .60, .05), 14, 1)
    c.trees = T; c.mist = [[float(rng.uniform(0, L)), float(y), float(-.55 * (y - 4) + rng.uniform(0, 8)), float(rng.uniform(16, 34)), float(rng.uniform(.25, .6))] for y in list(rng.uniform(16, 80, 16))] + [[float(rng.uniform(0, L)), -14., 10., 16., .35] for _ in range(4)]
    return lamps, glow
