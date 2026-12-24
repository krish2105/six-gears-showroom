"""Kartavya Path, Delhi, in the late afternoon: one wide straight road between lawns, water and rows of trees, with India Gate (1931) at its end; the road goes around the gate and on."""
import numpy as np, math
from india import *
L = 300.; LANE = dict(road=(-8.9, 2.6)); SHEET, PLANTS, SKY = 'india', 'day', 'kartavya'; EMIT = .01; TAR = (.10, .095, .09); EYE = ((20, -1.2, 2.2), (70, -3., 6.), 22); SEED = 61; LIFT = .12; EXPO = .2; CELL = .16; ANCHOR = 150.; RAD = 48.
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree; l, r = I.side(1, 2.6), I.side(-1, -8.9); BLACK = (.05, .05, .055); STONE = (1., .97, .90)
    def lawn(q, a, b, far): # from the kerb outwards: red gravel, chains, lawn, a long water, trees
        q.flat(a, b, 7.4, 22, .16, 'grass', (1., 1.02, .9), 4.); q.flat(a, b, 32, far, .16, 'grass', (.98, 1., .88), 5.); q.flat(a, b, 21.4, 22.4, .30, 'red', (1.05, 1., .95), 2.4); q.flat(a, b, 31.6, 32.6, .30, 'red', (1.05, 1., .95), 2.4); lo, hi = sorted((q.Y(22.4), q.Y(31.6))); c.quad((a, lo, -.35), (b - a, 0, 0), (0, hi - lo, 0), 'bulb', (.055, .085, .070), 5., kind=2)
        far_wall = 31.6; w = q.way; c.quad((a if w > 0 else b, q.Y(far_wall), -.5), ((b - a) * w, 0, 0), (0, 0, .8), 'red', (.9, .85, .8), 2.4)
    for q in (l, r):
        w = q.way; I.kerb(q.Y(0), w, 'kerbr'); q.flat(0, L, .16, 6.6, .16, 'bajri', (.74, .92, 1.04), 1.8); q.flat(0, L, 6.6, 7.4, .20, 'red', (1.05, 1., .95), 2.)
        for a in range(0, int(L), 4): I.card(a, a + 4, q.Y(7.0), .2, .95, 'chain', 4.)
        for i in range(10): # tall lanterns on stone feet
            x = 15. + i * 30 + (0 if w > 0 else 15); y = q.Y(3.4); I.lathe((x, y, .16), [(.62, 0), (.62, .4), (.48, .5), (.44, 1.2), (.56, 1.3), (.56, 1.42), (0, 1.42)], 'stone', STONE, 8, 3, math.pi / 8, 2 * math.pi + math.pi / 8); I.lathe((x, y, 1.5), [(.16, 0), (.10, .3), (.08, 3.4), (.12, 3.5), (.05, 3.6)], 'plain', BLACK, 7); I.lathe((x, y, 5.0), [(.10, 0), (.20, .12), (.27, .75), (.34, .80), (.14, 1.05), (.03, 1.25)], 'plain', (.86, .84, .76), 6); [c.rod((x + .23 * math.cos(u), y + .23 * math.sin(u), 5.1), (x + .29 * math.cos(u), y + .29 * math.sin(u), 5.8), .015, 'plain', BLACK, 4, 2) for u in np.arange(6) * math.pi / 3]
    lawn(l, 0, L, 120)
    for i in range(20): x = 7.5 + i * 15; T('broad' if i % 3 else 'small', x + R(-1, 1), l.Y(13.5), .1, R(.95, 1.25)); T('small' if i % 3 else 'broad', x + 7.5, l.Y(39 + R(-1, 2)), .1, R(1., 1.35)); T('broad', x + R(-3, 3), l.Y(R(54, 66)), .1, R(1.1, 1.6)); i % 2 and T('bush', x + 4, l.Y(18.5), .1, R(.5, .8))
    [c.box((x, l.Y(10.2), .16), (x + 1.9, l.Y(10.7), .62), 'red', (1.05, 1., .95), 1.) for x in range(22, 300, 40)]
    for s in (0, 1, 2):
        I.only(s)
        for a, b in (((0, L),) if s != 1 else ((0, 66), (234, L))): lawn(r, a, b, 110)
        for i in range(20):
            x = 7.5 + i * 15
            if s == 1 and 58 < x < 242: continue
            T('broad' if i % 3 != 1 else 'small', x + R(-1, 1), r.Y(13.5), .1, R(.95, 1.25)); T('small' if i % 3 else 'broad', x + 7.5, r.Y(39 + R(-1, 2)), .1, R(1., 1.35)); T('broad', x + R(-3, 3), r.Y(R(54, 66)), .1, R(1.1, 1.6))
    I.only(0); I.sign(52, 3.4, 'kartavya', 3., .94, 2.5); I.sign(196, 3.4, 'gate', 3., .94, 2.5)
    for x, y in ((92., 10.4), (228., 10.6)): c.box((x, l.Y(y - 2.6) + 0, .17), (x + 2.2, l.Y(y - 1.4), 1.1), 'plain', (.92, .90, .84), 1.); c.box((x + .1, l.Y(y - 2.62), .5), (x + 2.1, l.Y(y - 2.58), 1.0), 'ice', step=1.); c.rod((x + 1.1, l.Y(y - 2), 1.1), (x + 1.1, l.Y(y - 2), 2.5), .03, 'plain', (.5, .5, .5), 5, 2); I.lathe((x + 1.1, l.Y(y - 2), 2.1), [(1.5, 0), (.75, .34), (.02, .55)], 'awning', step=1.) if False else I.lathe((x + 1.1, l.Y(y - 2), 2.1), [(1.5, 0), (.75, .34), (.02, .55)], 'awning', (1, 1, 1), 12, 2); I.person(x + 1., l.Y(y - 3.2), .17, math.pi / 2, (.7, .7, .66), (.06, .06, .1), False)
    # ---- India Gate in its round lawn, one rigid piece
    I.only(1, False, ANCHOR); X, Y = ANCHOR, -RAD; k = .74
    def disc(r0, r1, z, tex, tint=(1, 1, 1), n=64): a = np.linspace(0, 2 * np.pi, n + 1); m = max(1, int(abs(r1 - r0) / 2.5)); c.grid(np.array([[(X + (r0 + (r1 - r0) * j / m) * math.cos(q), Y + (r0 + (r1 - r0) * j / m) * math.sin(q), z) for j in range(m + 1)] for q in a])[:, ::-1], tex, 3, tint)
    disc(17, 35.4, .17, 'grass', (1., 1.02, .9)); disc(0, 17, .20, 'red', (1.02, .98, .94)); disc(33.2, 35.3, .19, 'bajri'); [c.box((X + a, Y + b, .1), (X + a + w, Y + b + d, .22), 'red', (1.05, 1., .95), 2., 'z') for a, b, w, d in ((-35, -5, 20, 10), (15, -5, 20, 10))]
    for i in range(72): # chain fence around the lawn, open at the two paths
        q0, q1 = i * math.pi / 36, (i + 1) * math.pi / 36; m = (q0 + q1) / 2
        if min(abs(m), abs(m - math.pi), abs(m - 2 * math.pi)) < .16: continue
        A, B = (np.array([X + 32.9 * math.cos(q), Y + 32.9 * math.sin(q), .17]) for q in (q0, q1)); c.quad(A, B - A, (0, 0, .75), 'chain', (1, 1, 1), 1.6, kind=3)
    def arch(u, w, h, open_w, spring, deep, at, tint=STONE, z=0., tex='stone', step=1.8): # a smooth round-headed opening in a thick wall, seen from both sides; u the way across
        u = np.array(u, float); n = np.array([u[1], -u[0], 0]); up = np.array([0, 0, 1.]); o = np.array([at[0], at[1], z]); t = np.linspace(0, math.pi, 25); xx = -np.cos(t) * open_w / 2; zz = spring + np.sin(t) * open_w / 2
        for s_ in (1, -1):
            uu = u * s_; p = o - uu * w / 2 + n * s_ * deep / 2; sd = (w - open_w) / 2; c.quad(p, uu * sd, up * h, tex, tint, step); c.quad(p + uu * (sd + open_w), uu * sd, up * h, tex, tint, step, (sd, 0)); g = np.linspace(0, 1, max(2, int((h - spring) / step) + 1)); c.grid(np.stack([p + uu * (w / 2 + xx)[:, None] + up * (zz + (h - zz) * j)[:, None] for j in g], 1), tex, 4, tint)
            r0 = open_w / 2; [c.grid(np.stack([p + n * s_ * .10 + uu * (w / 2 - np.cos(t) * a)[:, None] + up * (spring + np.sin(t) * a)[:, None] for a in (r0, r0 + .5 * k * 2)], 1), 'plain', 1, np.array(tint) * (.86, .74, .55) * 1.05)]
        e = np.concatenate([[[-open_w / 2, 0]], np.stack([xx, zz], 1), [[open_w / 2, 0]]]); d = np.linspace(-.5, .5, max(3, int(deep / 1.6) + 1)); P = np.stack([o + u * e[:, :1] + up * e[:, 1:] - n * deep * j for j in d], 1); c.grid(P[::-1], tex, 4, np.array(tint) * .96)
    W, D, H = 27.4 * k, 15.2 * k, 30. * k; lo = 1.0 * k; c.box((X - D / 2 - 1.2, Y - W / 2 - 1.2, .1), (X + D / 2 + 1.2, Y + W / 2 + 1.2, .5), 'red', (1.02, .96, .9), 2., 'z'); c.box((X - D / 2 - .5, Y - W / 2 - .5, .5), (X + D / 2 + .5, Y - 9.1 * k / 2, 2.0), 'red', (1.0, .94, .88), 1.6, 'z'); c.box((X - D / 2 - .5, Y + 9.1 * k / 2, .5), (X + D / 2 + .5, Y + W / 2 + .5, 2.0), 'red', (1.0, .94, .88), 1.6, 'z')
    arch((0, -1, 0), W, H, 9.1 * k, 18.2 * k, D, (X, Y), z=.5)                                          # the great arch, looking down the road
    for s_ in (-1, 1): # the narrow sides with their smaller arches, set into dark niches
        y = Y + s_ * (W / 2 + .02); u = (-s_, 0, 0); p = np.array([X + s_ * D / 2, y, .5]); c.quad(p, np.array(u) * D, (0, 0, H), 'stone', STONE, 1.8); t = np.linspace(0, math.pi, 17); o = np.array([X, y + s_ * .05, .5]); ow = 4.9 * k; sp = 10. * k; c.grid(np.stack([o + np.array(u) * (-np.cos(t) * ow / 2)[:, None] + np.array([0, 0, 1.]) * (z_)[:, None] for z_ in (t * 0 + 2.2, sp + np.sin(t) * ow / 2)], 1)[:, :], 'stone', 6, (.30, .27, .23)); c.grid(np.stack([o + np.array([0, s_ * .08, 0]) + np.array(u) * (-np.cos(t) * a)[:, None] + np.array([0, 0, 1.]) * (sp + np.sin(t) * a)[:, None] for a in (ow / 2, ow / 2 + .7)], 1), 'plain', 1, (.84, .70, .52))
    zc = .5 + H; tier = lambda w, d, z0, z1, tint=STONE, tex='stone': c.box((X - d / 2, Y - w / 2, z0), (X + d / 2, Y + w / 2, z1), tex, tint, 1.8, '' if w > W else 'z')
    tier(W + 1.0, D + 1.0, zc - .5, zc - .1, (.95, .88, .76), 'plain'); tier(W + 1.9, D + 1.9, zc - .1, zc + .35, (1.02, .92, .76), 'plain'); tier(W + .1, D + .1, zc + .35, zc + 3.5 * k); tier(W + .8, D + .8, zc + 3.5 * k, zc + 3.9 * k, (1.02, .92, .76), 'plain'); z = zc + 3.9 * k
    for i, (w, d, h) in enumerate(((22.4, 12.6, 1.6), (19.4, 11., 1.5), (16.4, 9.4, 1.4))): tier(w * k, d * k, z, z + h * k); z += h * k
    I.lathe((X, Y, z), [(3.6 * k, 0), (3.6 * k, .9 * k), (3.1 * k, 1.1 * k), (3.3 * k, 1.5 * k), (2.6 * k, 1.75 * k), (0, 1.75 * k)], 'stone', STONE, 24)
    for s_ in (-1, 1): # the name over the arch, wreaths beside it
        x = X + s_ * (D / 2 + .09); c.quad((x, Y - s_ * 5.2 * k * -1 if s_ < 0 else Y - 5.2 * k, zc + .75 * k), (0, 10.4 * k * (-1 if s_ < 0 else 1), 0), (0, 0, 2.5 * k), 'india', step=1.2)
        for e in (-1, 1): a = np.linspace(0, 2 * np.pi, 19); q0 = np.array([x + s_ * .06, Y + e * 9.6 * k, zc + 1.95 * k]); P = np.array([[q0 + np.array([0, math.cos(v) * rr * -s_, math.sin(v) * rr]) for rr in (.95 * k, 1.3 * k)] for v in a]); c.grid(P[:, ::-1] if s_ > 0 else P[:, ::-1], 'plain', 1, (.66, .52, .36))
    # ---- the open stone pavilion behind it
    px = X + 24.5; I.lathe((px, Y, .15), [(3.8, 0), (3.8, .5), (3.2, .5), (3.2, 1.0), (0, 1.0)], 'red', (1.05, 1., .95), 12); zt = 1.1; e = 1.75
    for a, b in ((-1, -1), (-1, 1), (1, -1), (1, 1)): I.column(px + a * e, Y + b * e, zt, 6.6, .30, 'stone', STONE, 9)
    c.box((px - 2.3, Y - 2.3, zt + 6.6), (px + 2.3, Y + 2.3, zt + 7.5), 'stone', STONE, 1.6, ''); I.eave(px - 2.3, px + 2.3, Y - 2.3, Y + 2.3, zt + 7.4, .8, .25, 'stone', STONE); I.dome(px, Y, zt + 7.5, 2.0, 'stone', STONE, 16, tip=(.8, .66, .45))
    for q in np.arange(16) * math.pi / 8 + .2: abs(math.sin(q)) > .35 and T('ashoka', X + 27.5 * math.cos(q), Y + 27.5 * math.sin(q), .15, R(.42, .52))
    [I.person(X + a, Y + b, .2, t, col, low, False, sk) for a, b, t, col, low, sk in ((-13, 3.4, 0, (.6, .12, .14), (.06, .06, .1), False), (-13.4, 4.2, .1, (.8, .5, .1), (.5, .1, .2), True), (-15.5, -2.4, .2, (.1, .3, .5), (.08, .08, .1), False), (-11.5, -4., 2.9, (.7, .7, .66), (.1, .1, .12), False), (-19, 1.2, 0, (.2, .4, .26), (.05, .05, .08), False), (-19.4, .3, 0, (.75, .3, .4), (.3, .06, .2), True))]
    I.only(); return I.lamps, I.glow
