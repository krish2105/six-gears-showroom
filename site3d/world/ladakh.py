"""A mountain road in Ladakh: bare slopes on the right, the green river valley with poplars on the left, white stupas, prayer flags, a small monastery on its rock. The high mountains all around are ring-ladakh."""
import numpy as np, math
from india import *
L = 300.; LANE = dict(road=(-5.5, 2.2)); SHEET, PLANTS, SKY = 'india', 'day', 'ladakh'; EMIT = .01; TAR = (.11, .105, .10); EYE = ((20, -1.4, 2.3), (70, 3., 4.), 22); SEED = 71; MUTE = .35; LIFT = .12; EXPO = .2; CELL = .12; POLE = (.55, .48, .40)
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree; B = I.B; z_ = lambda k, m, a, s: (lambda x: m + a * B(x, x * 0 + k, s, 3)); G1 = (1., .97, .92)
    # ---- left: shoulder, slope, the green river, fields, the valley floor out to the mountains
    ys = [2.2, 2.9, 3.8, 5.2, 7.5, 11, 15, 20, 25, 28.5]; P = I.land(ys, [-.02, .0, .02, z_(3, -.3, .5, 15), z_(6, -.9, .8, 17), z_(9, -1.9, 1.1, 21), z_(12, -3.1, 1.3, 27), z_(15, -4.4, 1.2, 31), z_(18, -5.3, .8, 37), -6.3], 'gravel', G1, .5, 1.5); Q = I.land([39, 42, 46, 54, 66, 82, 100, 125, 170], [-6.3, -5.4, z_(30, -4.9, .5, 31), z_(33, -4.8, .5, 47), z_(36, -4.6, .6, 57), z_(39, -4.2, .8, 57), z_(42, -3.8, 1.2, 77), z_(45, -3.2, 2., 77), -2.6], 'gravel', G1, .5, 3.)
    c.quad((0, 28, -5.9), (L, 0, 0), (0, 11.6, 0), 'bulb', (.050, .125, .120), 3., kind=2)
    down = lambda x, y: (lambda A: (lambda i: float(np.interp(y, A[i, :, 1], A[i, :, 2])))(int(np.argmin(abs(A[:, 0, 0] - x % L)))))(P if y < 33 else Q)
    for a, b, y0, y1 in ((8, 74, 47, 63), (82, 138, 46, 60), (150, 214, 48, 66), (226, 292, 46, 62)): # barley fields between low walls
        X = np.linspace(a, b, 23); Yy = np.linspace(y0, y1, 6); c.grid(np.array([[(x, y, down(x, y) + .28) for y in Yy] for x in X]), 'grass', 3, (1.12, 1.08, .62)); [c.box((x, y0 - .4, down(x, y0) - .3), (x + 3., y0, down(x, y0) + .75), 'mani', G1, 1.6, 'z') for x in np.arange(a, b - 2, 3.)]
    for i in range(84): x = R(0, L); y = R(41.2, 44) if i % 3 else R(112, 140); T('poplar', x, y, down(x, y) - .1, R(.75, 1.25))
    for i in range(18): x, y = R(0, L), R(110, 150); T('small', x, y, down(x, y) - .1, R(.6, 1.))
    for i in range(46): x, y = R(0, L), R(4.6, 26); T('bush', x, y, down(x, y) - .1, R(.3, .75))
    n = int(L / 6); [c.box((i * 6. + .4, 2.7, -.3), (i * 6. + 3.2, 3.15, .56), 'kerbw' if False else 'white', (1., .98, .92), .7, 'z', {'y': ('kerbw', (1, 1, 1)), 'Y': ('kerbw', (1, 1, 1))}) for i in range(n) if i % 9 < 6]
    # ---- right: a ditch, loose stones, bare slopes with rock showing through
    X = np.linspace(0, L, 151); jut = B(X, X * 0 + 55, 23, 4); prof = [(-5.5, -.02), (-6.1, -.22), (-6.9, .0), (-7.8, .6), (-9.2, 1.7), (-11, 3.1), (-14, 5.0), (-19, 7.9), (-26, 12), (-36, 18), (-50, 26), (-70, 36)]
    G = np.array([[(x, y - (1.2 * j + .7 * B(np.array([x]), np.array([y * 3 + k * 2.]), 9, 3)[0]) * min(1, max(0, k - 2) / 2), z * (1 + .55 * j * min(1, k / 5)) + (0 if k < 3 else (.5 + .30 * k) * B(np.array([x]), np.array([k * 3.]), 13, 4)[0])) for k, (y, z) in enumerate(prof)] for x, j in zip(X, jut)]); G[-1] = G[0] + [L, 0, 0]; w_ = B(G[..., 0], G[..., 1] * 2, 19, 4); tone = np.array((.86, .84, .82)) * (1 + .55 * w_)[..., None]; mix = B(G[:-1, :-1, 0], G[:-1, :-1, 1] * 2 + 40, 29, 4); c.grid(G[:, ::-1], np.where((mix > .10) & (np.arange(len(prof) - 1)[None] > 2), 'rock', 'gravel')[:, ::-1], 3, tone[:, ::-1])
    def up(x, y): i = int(np.argmin(abs(X - x % L))); return float(np.interp(-y, -G[i, :, 1], G[i, :, 2]))
    def stone(x, y, z, r, i): a = np.linspace(0, 2 * np.pi, 9); c.grid(np.array([[(x + math.cos(q) * r * f * (1 + .25 * math.sin(q * 3 + i)), y + math.sin(q) * r * f * (1 + .2 * math.cos(q * 2 + i)), z - .2 * r + g * r * .8) for f, g in ((1.05, 0), (1., .5), (.68, .92), (.02, 1.05))] for q in a]), 'rock', 2, (1.05, 1., .94))
    for i in range(80): x, y = R(0, L), (-R(5.9, 8.4) if i % 2 else -R(9, 40)); stone(x, y, up(x, y), R(.12, .5) if i % 2 else R(.4, 1.7), i)
    for i in range(40): x, y = R(0, L), R(3.6, 24); stone(x, y, down(x, y), R(.15, .8), i)
    for i in range(30): x, y = R(0, L), -R(9, 46); T('bush', x, y, up(x, y) - .1, R(.3, .7))
    I.sign(70, 2.75, 'bend', .8, .8, 1.6, 1); I.sign(236, 2.75, 'mileL', .55, .66, .1, 1)
    def flags(a, b, sag=1.1, n=4): # a string of prayer flags between two points
        a, b = np.array(a, float), np.array(b, float); t = np.linspace(0, 1, n + 1); P = a + (b - a) * t[:, None]; P[:, 2] -= sag * 4 * t * (1 - t); [c.quad(P[i] - [0, 0, .82], P[i + 1] - P[i], (0, 0, .88), 'flags', (1.05, 1.05, 1.05), 1.2, kind=3) for i in range(n)]
    # ---- stretch one: a row of white stupas and a wall of carved stones
    I.only(0); [I.stupa(120 + i * 5.2, 8.2, down(120 + i * 5.2, 8.2) + .8, k, (1., .985, .95)) for i, k in enumerate((1.05, 1.05, 1.3, 1.05, 1.05))]; c.box((148, 7.2, -2), (176, 9.4, .5), 'mani', (1.05, 1., .94), 1.4, 'z'); c.box((147.8, 7., .5), (176.2, 9.6, .66), 'mani', (1.25, 1.2, 1.12), 1.4); I.sign(96, 2.9, 'slow', 2.6, .82, 1.8)
    # ---- stretch two: flags across the road at a stone heap, the pass sign
    I.only(1); g = [(150., 4.6), (150., -8.2)]
    for x, y in g: z = down(x, y) if y > 0 else up(x, y); c.rod((x, y, z - .5), (x, y, 7.6), .08, 'plain', POLE, 7, 2)
    for k, (za, zb, dx) in enumerate(((7.4, 7.4, 0), (6.9, 7.0, 9), (7.4, 6.8, -9))): flags((150, 4.6, za), (150 + dx, -8.2 if dx == 0 else -8.4, zb), .8, 3)
    for a in np.arange(7) * .9 - 2.7: flags((150, 4.6, 7.2), (150 + 11 * math.sin(a), 6.4 + 7 * abs(math.cos(a)), .2 + (-1.6 if abs(math.cos(a)) > .4 else 0)), .5, 3)
    for i in range(34): a = R(0, 6.28); q = R(0, 1.5); stone(143 + math.cos(a) * q, 5.6 + math.sin(a) * q, -.1 + (1.5 - q) * R(.2, 1.), R(.2, .42), i)
    c.box((126, 3.6, -.6), (130.2, 3.95, 2.1), 'mani', (1.05, 1., .94), 1.2, 'z'); c.quad((125.94, 3.4, .5) if False else (126.1, 3.56, .55), (4., 0, 0), (0, 0, 1.28), 'pass', step=1.); I.sign(112, 2.9, 'pass', 2.6, .82, 1.8)
    # ---- stretch three: a monastery on its rock above the road, a gate chorten the old path goes through
    I.only(2); hx, hy = 176., -34.; zb = up(hx, hy) + 1.; WH, RED = (1., .98, .94), (.42, .09, .06)
    a = np.linspace(0, 2 * np.pi, 33); c.grid(np.array([[(hx + math.cos(q) * rr * 1.35 * (1 + .12 * math.sin(q * 5) + .06 * math.sin(q * 11)), hy + math.sin(q) * rr * (1 + .1 * math.cos(q * 4)), zb + zz + .8 * math.sin(q * 7 + zz)) for rr, zz in ((22, -14), (18.5, -6), (16.6, 0), (15, 4), (13.4, 7.4), (0.1, 7.8))] for q in a]), 'rock', 4, (1.08, 1.02, .95)); zb += 7.
    def house(x, y, w, d, z, h, red=.75, cols=None): # walls lean in a little, a dark red band under the roof
        k_ = .05 * h; lo = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]; hi = [(x - w / 2 + k_, y - d / 2 + k_), (x + w / 2 - k_, y - d / 2 + k_), (x + w / 2 - k_, y + d / 2 - k_), (x - w / 2 + k_, y + d / 2 - k_)]
        for i in range(4): A, B_, C_, D_ = (np.array([*lo[i], z - 3]), np.array([*lo[(i + 1) % 4], z - 3]), np.array([*hi[(i + 1) % 4], z + h]), np.array([*hi[i], z + h])); m = max(2, int(math.dist(lo[i], lo[(i + 1) % 4]) / 1.6)); g_ = np.array([[A + (B_ - A) * u / m + ((D_ + (C_ - D_) * u / m) - (A + (B_ - A) * u / m)) * v / 4 for v in range(5)] for u in range(m + 1)]); c.grid(g_, 'white', 4, WH); n_ = max(1, int(math.dist(lo[i], lo[(i + 1) % 4]) / 2.5)); e = (B_ - A) / np.linalg.norm(B_ - A); o = np.array([e[1], -e[0], 0]); [c.quad(A + (B_ - A) * (j + .5) / n_ - e * .62 + [0, 0, 3 + h * f_] + o * (.05 - k_ * (3 + h * f_) / (h + 3)), e * 1.24, (-o * k_ * 1.3 / (h + 3)) + [0, 0, 1.45], 'gompa', step=1.) for j in range(n_) for f_ in ((.18, .55) if h > 5 else (.32,))]
        c.box((x - w / 2 + k_ - .12, y - d / 2 + k_ - .12, z + h - red), (x + w / 2 - k_ + .12, y + d / 2 - k_ + .12, z + h + .1), 'plain', RED, 1.6, ''); c.box((x - w / 2 + k_ - .3, y - d / 2 + k_ - .3, z + h + .1), (x + w / 2 - k_ + .3, y + d / 2 - k_ + .3, z + h + .26), 'white', WH, 1.6, '')
    for q in ((-10, 5, 9, 7, 0, 4.6), (-1.5, 6, 9, 7, .2, 5.6), (7.5, 5, 8.5, 7, -.2, 4.4), (13.6, 2.6, 6, 6, -.6, 3.6), (-7, -1.5, 9, 7, 2.6, 6.2), (3, -1, 11, 8, 3.2, 8.2), (-13.6, 0, 6, 6, -.4, 4.)): house(hx + q[0], hy + q[1], q[2], q[3], zb + q[4], q[5])
    c.box((hx - .5, hy - 3.2, zb + 11), (hx + 6, hy + 1.4, zb + 14.2), 'plain', (.50, .12, .07), 1.6, 'z'); c.box((hx - 1., hy - 3.7, zb + 14.2), (hx + 6.5, hy + 1.9, zb + 14.5), 'plain', (.82, .56, .18), 1.6, ''); [c.rod((hx + a, hy + 1.2, zb + 14.4), (hx + a, hy + 1.2, zb + 15.6), .16, 'plain', (.85, .60, .16), 7, 2, .05) for a in (-.4, 5.8)]; [c.rod((hx + a, hy + b, zb), (hx + a, hy + b, zb + 9), .06, 'plain', POLE, 5, 2) for a, b in ((-15, 4.6), (12, 7.4))]
    for a, b in (((hx + 2.7, hy + 1, zb + 15.3), (hx - 15, hy + 4.6, zb + 8.6)), ((hx + 2.7, hy + 1, zb + 15.3), (hx + 12, hy + 7.4, zb + 8.6)), ((hx - 15, hy + 4.6, zb + 8.8), (hx - 26, hy + 14, zb - 6))): flags(a, b, 1.1, 5)
    [I.stupa(x, y, up(x, y) + .5, k_, (1., .985, .95)) for x, y, k_ in ((128, -11.4, 1.), (134, -12., .85), (222, -12.2, 1.1))]; [I.person(x, y, z, t, col, low, False, True) for x, y, z, t, col, low in ((212., 3.4, .02, 3.1, (.42, .06, .05), (.36, .05, .04)), (212.9, 3.9, .02, 3.2, (.42, .06, .05), (.36, .05, .04)))]
    I.only(); return I.lamps, I.glow
