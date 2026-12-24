"""Statue Circle and C-Scheme after dark: a one-way avenue under big trees with cafes and lit offices, and the round garden with its white marble pavilion, which the road goes around."""
import numpy as np, math
from india import *
L = 300.; LANE = dict(road=(-8.9, 2.6)); SHEET, PLANTS, SKY = 'jaipur', 'night', 'statue'; EMIT = 3.; MUTE = .45; TAR = (.09, .085, .08); EYE = ((20, -1.2, 2.2), (70, 1., 3.4), 24); SEED = 40; LIFT = .10; EXPO = 1.2; CELL = .16; ANCHOR = 150.; RAD = 48.; GLOWK = 1
WARMC, COOL = (1., .72, .42), (.86, .92, 1.)
def flank(c, q, x, u, h, d0, d1): # the side of an office block: small flats windows, a few rooms lit. u: -1 looks back along the road, 1 ahead
    y0, y1 = q.Y(d0), q.Y(d1); w = abs(y1 - y0); g = np.random.default_rng(int(x * 7 + h + w)).uniform; lo, hi = min(y0, y1), max(y0, y1); face = lambda a, z, l, t, off, tex, tint, step: c.quad((x + u * off, (hi - a) if u < 0 else lo + a, z), (0, u * l, 0), (0, 0, t), tex, tint, step)
    face(0, 0, w, h, .03, 'flats', (.50, .45, .41), 4.8)
    for i in range(int(w / 3.2)):
        for z in np.arange(4.8, h - 2.4, 3.1):
            if g(0, 1) < .26: face(i * 3.2 + 1.1, z, 1.15, 1.45, .07, 'bulb', np.array([(1., .72, .42), (1., .84, .62), (.70, .85, 1.)][int(g(0, 2.99))]) * g(.55, 1.05) * .16, 3.)
def far(I): # the other half of the circle, which the road never reaches: trees and lamps all around, so the garden does not end in nothing
    I.only(1, False, ANCHOR); g = np.random.default_rng(7).uniform
    for r, step, dim, lo in ((57., 8.5, .62, 0.21), (66., 9.5, .42, 0.21)):   # lo: stays 13 metres clear of the road where it comes in and goes out
        for a in np.arange(math.pi * (1.0 + lo), math.pi * (2.0 - lo), step / r): I.tree('broad', ANCHOR + r * math.cos(a) + g(-1, 1), -RAD + r * math.sin(a) + g(-1, 1), 0., g(.95, 1.35), dim)
    for a in np.arange(math.pi * 1.2, math.pi * 1.8, 17 / 52.): I.shine(ANCHOR + 52 * math.cos(a), -RAD + 52 * math.sin(a), 7.0, .8, WARMC)
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree; l, r = I.side(1, 9.6), I.side(-1, -15.9)
    for way, y in ((1, 2.6), (-1, -8.9)): q = lambda d: y + way * d; I.kerb(y, way); I.flat(0, L, q(.16), q(4.4), .17, 'pave', (.9, .88, .86), 1.5); I.flat(0, L, q(4.4), q(7.), .17, 'pave', (.75, .72, .7), 1.8)
    for i in range(10): # lamps and big trees in turn
        x = 9. + i * 30.; I.lamp(x, 3.5, 7.4, ((0, -1),), 1.7, size=.9, watt=1500, bulb=WARMC); I.lamp(x + 15, -9.8, 7.4, ((0, 1),), 1.7, size=.9, watt=1500, bulb=WARMC)
        for xx, y in ((x + 9, 4.6), (x + 22, 4.6)): T('broad', xx, y, .2, R(.85, 1.15)); c.box((xx - .8, y - .8, .16), (xx + .8, y + .8, .5), 'sand', step=1., skip='z', faces={'Z': ('earth', (.8, .8, .8))})
    def lit(q, a, b, h, tex, d=0, tint=(1, 1, 1), step=6., deep=14, base='sand', z0=4.4): # an office front with some rooms lit
        dark = {'glass': (.34, .40, .52), 'glass2': (.42, .40, .44), 'flats': (.62, .56, .50)}.get(tex, tint); q.face(a, b, d, z0, h, tex, dark, step, (float(R(0, 9)), 0), 2 if 'glass' in tex else 0); cols = int((b - a) / 2.3); rows = int((h - z0) / 3.1)
        for i in range(cols * rows): # some rooms still have their lights on
            if R(0, 1) < .34: u = a + (i % cols + .5) * (b - a) / cols; v = z0 + (i // cols + .28) * (h - z0) / rows; k_ = R(.55, 1.05); q.face(u - .62, u + .62, d - .03, v, v + 1.55, 'bulb', np.array([(1., .72, .42), (1., .84, .62), (.70, .85, 1.)][int(R(0, 2.99))]) * k_ * .16, 3.)
        q.box(a, b, d + .3, d + deep, 0, h, 'plain', (.42, .38, .34), 4.); [flank(c, q, x, u, h, d + .35, d + deep) for x, u in ((a, -1), (b, 1))]; q.box(a - .2, b + .2, d - .35, d + .3, h, h + .9, 'plain', (.6, .56, .5), 3.); q.box(a - .1, b + .1, d - .6, d, z0 - .55, z0, base, step=2.); [q.box(x, x + .4, d - .35, d, z0, h, 'pink', step=3.) for x in np.linspace(a, b - .4, 5)]
    def cafe(q, a, b, k, d=0): # glass front, sign, awning, tables under strings of bulbs
        w = b - a; [q.face(a + w * i / m, a + w * (i + 1) / m, d, .17, 3.4, f'cafe{(k + i) % 3}', (1, 1, 1), 1.2) for m in [max(1, int(round(w / 4.4)))] for i in range(m)]; q.face(a, b, d - .02, 3.4, 4.4, 'pink', step=1.4); q.face((a + b) / 2 - 2.4, (a + b) / 2 + 2.4, d - .06, 3.44, 4.38, f'lit{k % 2}', step=1.); q.shade(a + .2, b - .2, d - .04, 3.38, 1.7, .5, 'awning'); I.light(((a + b) / 2, q.Y(d - 1.3), 3.0), WARMC, 260, 1.6, (0, -q.way * .5, -1))
        for i in range(int(w / 2.6)): x = a + 1.3 + i * 2.6; y = q.Y(d - 2.3); I.lathe((x, y, .17), [(.30, 0), (.05, .05), (.05, .70), (.40, .73), (.40, .76), (.01, .77)], 'plain', (.50, .34, .2), 9); [c.box((x + e - .2, y - .2, .17), (x + e + .2, y + .2, .62), 'plain', [(.55, .12, .08), (.10, .30, .28), (.70, .55, .2)][(i + k) % 3], 1., 'z') for e in (-.72, .72)]; [c.box((x + e * 1.28 - .03, y - .2, .6), (x + e * 1.28 + .03, y + .2, 1.05), 'plain', (.3, .2, .14), 1.) for e in (-.72, .72)]
        for i in range(int(w / 1.1)): t = i / (w / 1.1); I.shine(a + t * w, q.Y(d - 3.4), 3.2 - .35 * abs(math.sin(t * math.pi * 3)), .17, (1., .66, .30))
        [c.rod((x, q.Y(d - 3.4), .17), (x, q.Y(d - 3.4), 3.3), .03, 'plain', (.2, .16, .12), 5, 2) for x in np.linspace(a, b, 4)]
    def house(q, a, b, k): # an old bungalow behind its wall
        I.jaliwall(a, a + (b - a) * .38, q.Y(-2.4), 1.7, 'pink', z=.17); I.jaliwall(b - (b - a) * .38, b, q.Y(-2.4), 1.7, 'pink', z=.17); [c.box((x - .4, q.Y(-2.4) - .4, .1), (x + .4, q.Y(-2.4) + .4, 2.7), 'sand', step=1., skip='z') for x in (a + (b - a) * .38, b - (b - a) * .38)]; [I.shine(x, q.Y(-2.4), 3.0, .4, (1., .84, .6)) for x in (a + (b - a) * .38, b - (b - a) * .38)]
        d = 4.; m = max(2, int((b - a - 5) / 4)); x0 = a + 2.5; q.box(x0, x0 + m * 4, d + .02, d + 11, 0, 8.4, 'pink', (1, .97, .94), 2.4); q.flat(x0, x0 + m * 4, d - 2.4, d, 4.3, 'pave', step=2.); I.flat(a, b, q.Y(-2.2), q.Y(d + 10), .15, 'grass', (.9, 1, .8), 3.)
        for j in range(m): x = x0 + j * 4; q.arch(x, x + 4, d - 2.4, .17, 4.2, 3., 1.9, 1.25, .4, 'pink', step=1.6); [q.face(x + e, x + e + 1.0, d - .02, z, z + 2.1, 'winlit', step=1.) for e in (.6, 2.4) for z in (1., 5.4)]; I.card(x, x + 4, q.Y(d - 2.3), 4.3, 5.1, 'jali', 4.); j % 2 == 0 and I.light((x + 2, q.Y(d - 1.2), 3.6), WARMC, 70, .5)
        q.shade(x0, x0 + m * 4, d - .02, 8.3, .8, .2); I.card(x0, x0 + m * 4, q.Y(d + .05), 8.4, 9.3, 'merlon', 4.); T('bougain', a + 2, q.Y(-1.4), .2, R(1., 1.5)); T('ashoka', b - 2, q.Y(0), .1, R(.7, 1.))
    # ---- both sides; the right-hand side is left open in the middle stretch where the round garden lies
    plan = [('cafe', 0, 16), ('glass', 16, 36), ('house', 38, 62), ('cafe', 64, 78), ('flats', 78, 100), ('cafe', 100, 116), ('house', 118, 142), ('glass2', 144, 166), ('cafe', 166, 184), ('flats', 184, 206), ('house', 208, 232), ('cafe', 234, 250), ('glass', 250, 274), ('cafe', 274, 288), ('house', 288, 300)]
    def fill(q, plan, k):
        for n, (kind, a, b) in enumerate(plan):
            if kind == 'house': house(q, a, b, n + k)
            elif kind == 'cafe': cafe(q, a, b, n + k); h = 4.4 + 3.4 * (1 + (n + k) % 3); lit(q, a, b, h, 'winlit' if (n + k) % 2 else 'flats', .0, (1, .9, .84), 2.6 if (n + k) % 2 else 7., base='pink')
            else: h = {'glass': 24., 'glass2': 19., 'flats': 16.}[kind] + 3 * ((n + k) % 3); lit(q, a, b, h, kind, 0, (1, 1, 1), 7.); [q.face(a + (b - a) * i / m, a + (b - a) * (i + 1) / m, -.05, .17, 3.9, f'cafe{(n + i) % 3}', (.85, .95, 1.1), 1.6) for m in [max(1, int(round((b - a) / 4.6)))] for i in range(m)]; q.face(a + 3, b - 3, -.65, 3.95, 4.5, f'name{(n * 3 + k) % 12}', (1.1, 1.1, 1.1), 1.4) if b - a > 14 else None; I.light(((a + b) / 2, q.Y(-1.2), 3.6), COOL, 160, 2., (0, -q.way * .4, -1))
    fill(l, plan, 0); other = [(k, L - b, L - a) for k, a, b in plan[::-1]]
    for s in (0, 1, 2): I.only(s); fill(r, [p for p in other if s != 1 or p[2] < 62 or p[1] > 238], 3); [T('broad', x + 24, -11., .2, R(.85, 1.1)) for x in range(0, 300, 30) if s != 1 or x + 24 < 62 or x + 24 > 238]
    I.only(0); I.sign(40, 3.3, 'cscheme', 3.2, 1., 2.6); I.only(2); I.sign(262, 3.3, 'circle', 3., .98, 2.6)
    # ---- the round garden: one rigid piece around its own middle, RAD metres to the right of our lane
    I.only(1, False, ANCHOR); X, Y = ANCHOR, -RAD; ring = lambda r0, r1, z0, z1, tex, tint=(1, 1, 1), per=3, n=56: I.lathe((X, Y, 0), [(r1, z1), (r0, z0)][::-1] if r0 > r1 else [(r1, z1), (r0, z0)][::-1], tex, tint, n, per)
    def disc(r0, r1, z, tex, tint=(1, 1, 1), n=56): a = np.linspace(0, 2 * np.pi, n + 1); m = max(1, int(abs(r1 - r0) / 2.5)); c.grid(np.array([[(X + (r0 + (r1 - r0) * j / m) * math.cos(q), Y + (r0 + (r1 - r0) * j / m) * math.sin(q), z) for j in range(m + 1)] for q in a])[:, ::-1], tex, 3, tint)
    disc(0, 35.2, .17, 'grass', (.95, 1.05, .85)); disc(24.5, 27, .20, 'pave'); disc(0, 12, .22, 'pave'); [c.quad((X + e * 12 - 1.4 if abs(f) else X + min(e * 12, e * 35), Y + f * 12 if f > 0 else (Y - 35 if f else Y - 1.4), .21), ((2.8, 0, 0) if f else (23, 0, 0)), ((0, 23, 0) if f else (0, 2.8, 0)), 'pave', step=2.) for e, f in ((0, 1), (0, -1), (1, 0), (-1, 0))]
    a = np.linspace(0, 2 * np.pi, 73)
    for i in range(72): # a round hedge with flowers inside, broken by the four paths
        q0, q1 = a[i], a[i + 1]; m = (q0 + q1) / 2; gap = min(abs((m % (np.pi / 2)) - v) for v in (0, np.pi / 2)) < .07
        if gap: continue
        for rr, tex, h in ((34.3, 'hedge', .8), (23.6, 'blooms', .5), (13.2, 'hedge', .55)): A = np.array([X + rr * math.cos(q0), Y + rr * math.sin(q0), .15]); B_ = np.array([X + rr * math.cos(q1), Y + rr * math.sin(q1), .15]); c.quad(A, B_ - A, (0, 0, h), tex, (1, 1, 1), 1.6, kind=3); A2 = np.array([X + (rr - .7) * math.cos(q0), Y + (rr - .7) * math.sin(q0), .15]); B2 = np.array([X + (rr - .7) * math.cos(q1), Y + (rr - .7) * math.sin(q1), .15]); c.quad(B2, A2 - B2, (0, 0, h), tex, (.8, .8, .8), 1.6, kind=3); c.quad(A2 + [0, 0, h - .12], B2 - A2, A - A2, 'grass', (.7, .8, .6), 1.6)
    I.lathe((X, Y, .2), [(9.4, 0), (9.4, .45), (8.4, .45), (8.4, .9), (7.4, .9), (7.4, 1.35), (0, 1.35)], 'marble', (1, .99, .97), 8, a0=math.pi / 8, a1=2 * math.pi + math.pi / 8); zt = 1.55; W_ = (1.05, 1.03, 1.)
    for q in range(8): # the marble pavilion: eight pillars, scalloped arches, a dome
        u, v = q * math.pi / 4 + math.pi / 8, (q + 1) * math.pi / 4 + math.pi / 8; pr = 4.7; I.column(X + pr * math.cos(u), Y + pr * math.sin(u), zt, 5.2, .30, 'marble', W_, 10); A = np.array([X + pr * math.cos(u), Y + pr * math.sin(u), zt + 3.5]); B_ = np.array([X + pr * math.cos(v), Y + pr * math.sin(v), zt + 3.5]); d = B_ - A; n = float(np.linalg.norm(d)); I.scallop(A, d / n, n, 1.75, 'marble', W_, 7); I.light((X + 7. * math.cos(u), Y + 7. * math.sin(u), 1.9), (1., .86, .64), 420, .3, (-.55 * math.cos(u), -.55 * math.sin(u), 1.), 1.5)
    I.lathe((X, Y, zt + 5.2), [(4.5, 0), (6.6, -.5), (6.6, -.36), (4.6, .2), (4.6, .9), (4.9, 1.), (4.9, 1.15), (4.4, 1.2)], 'marble', W_, 16); I.dome(X, Y, zt + 6.4, 4.3, 'marble', W_, 22); [I.chhatri(X + 4.4 * math.cos(u), Y + 4.4 * math.sin(u), zt + 6.3, 1.1, 1.0, 'marble', W_, 'marble', W_) for u in np.arange(8) * math.pi / 4 + math.pi / 8]
    G = (.95, .92, .86); I.lathe((X, Y, zt), [(1.5, 0), (1.5, .3), (1.25, .35), (1.15, 1.5), (1.4, 1.6), (1.4, 1.8), (0, 1.8)], 'marble', W_, 8); z = zt + 1.8 # the standing king: long coat, sash, turban, one hand on the sword
    I.lathe((X, Y, z), [(.42, 0), (.46, .1), (.40, .5), (.30, .95), (.27, 1.12), (.33, 1.35), (.35, 1.55), (.22, 1.70), (.10, 1.76), (.10, 1.84), (.16, 1.90), (.17, 2.02), (.14, 2.08), (.21, 2.12), (.22, 2.22), (.12, 2.32), (.02, 2.38)], 'marble', G, 12); c.rod((X, Y + .02, z + 2.3), (X + .05, Y, z + 2.62), .03, 'marble', G, 5, 2, .01)
    for sgn in (-1, 1): c.rod((X, Y + sgn * .33, z + 1.55), (X + .12, Y + sgn * .46, z + 1.18), .085, 'marble', G, 6, 2); c.rod((X + .12, Y + sgn * .46, z + 1.18), (X + .40, Y + sgn * .30, z + 1.10), .07, 'marble', G, 6, 2)
    c.rod((X + .42, Y + .28, z + 1.16), (X + .46, Y + .30, z + .05), .03, 'marble', G, 5, 2)
    for q in range(4): # fountains in the lawn, lit from below
        u = q * math.pi / 2 + math.pi / 4; x, y = X + 18.5 * math.cos(u), Y + 18.5 * math.sin(u); I.lathe((x, y, .2), [(3., 0), (3., .5), (2.7, .5), (2.7, .3), (0, .3)], 'marble', W_, 20); I.lathe((x, y, .4), [(.5, 0), (.2, .3), (.2, 1.), (1.1, 1.25), (1.15, 1.35), (0, 1.3)], 'marble', W_, 14); [I.shine(x + .3 * math.cos(e), y + .3 * math.sin(e), 1.8 + .25 * k, .55, (.5, .62, .8)) for k, e in enumerate((0, 1.5, 3., 4.5))]; I.light((x, y, 2.4), (.7, .85, 1.), 120, .6)
        u = q * math.pi / 2; [I.light((X + 25.7 * math.cos(u + e), Y + 25.7 * math.sin(u + e), 3.6), WARMC, 520, .4) for e in (-.4, .4)]; [(c.rod((X + 25.7 * math.cos(u + e), Y + 25.7 * math.sin(u + e), .1), (X + 25.7 * math.cos(u + e), Y + 25.7 * math.sin(u + e), 3.7), .05, 'plain', IRON, 6, 2), I.shine(X + 25.7 * math.cos(u + e), Y + 25.7 * math.sin(u + e), 3.85, .5, (1., .82, .55))) for e in (-.4, .4)]
        for e in (.3, .62, .95, 1.27): T('ashoka', X + 30 * math.cos(u + e), Y + 30 * math.sin(u + e), .15, R(.5, .62))
        T('bougain', X + 9.8 * math.cos(u + .5), Y + 9.8 * math.sin(u + .5), .2, .8); T('bougain', X + 9.8 * math.cos(u - .5), Y + 9.8 * math.sin(u - .5), .2, .8)
    far(I); I.only(); return I.lamps, I.glow
