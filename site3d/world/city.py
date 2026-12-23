"""An Indian high street at night: shops below, homes above, a metro line on pillars in the middle. L metres long, then it starts again."""
import numpy as np, math
L = 192.; LANE = dict(road=(-14.6, 2.6), centre=-7.0)                                        # tarmac from y = 2.6 (left kerb) to the far kerb
EMIT = 3.4
def build(c, rng):
    lamps = []; glow = []                                                                     # glow: small lights the page draws with a halo [x, y, z, size, r, g, b]
    pal = [(.93, .80, .62), (.70, .84, .88), (.95, .88, .70), (.86, .66, .56), (.76, .86, .70), (.92, .92, .88), (.88, .74, .80), (.66, .74, .86)]
    def side(s): # s = +1 left side of the road, -1 the far side
        kerb = 2.6 if s > 0 else -14.6; walk = kerb + s * 2.7; Y = lambda d: walk + s * d      # d: metres behind the shop fronts, negative = towards the road
        def face(x0, x1, d, z0, z1, tex, tint=(1, 1, 1), step=1., at=(0, 0)): # a wall that looks at the road
            (c.quad((x1, Y(d), z0), (x0 - x1, 0, 0), (0, 0, z1 - z0), tex, tint, step, at) if s < 0 else c.quad((x0, Y(d), z0), (x1 - x0, 0, 0), (0, 0, z1 - z0), tex, tint, step, at))
        def bx(x0, x1, d0, d1, z0, z1, tex, tint=(1, 1, 1), step=1., skip='', faces={}): y0, y1 = sorted((Y(d0), Y(d1))); back = 'Y' if s > 0 else 'y'; c.box((x0, y0, z0), (x1, y1, z1), tex, tint, step, skip.replace('b', back), {(('y' if s > 0 else 'Y') if k == 'f' else k): v for k, v in faces.items()})
        # footpath and kerb
        y0, y1 = sorted((kerb, walk)); c.quad((0, y0, .16), (L, 0, 0), (0, y1 - y0, 0), 'paving', (1, 1, 1), 1.)
        for i in range(int(L / 1.2)): c.quad((i * 1.2 + (0 if s > 0 else 1.2), kerb, 0), (1.2 * s, 0, 0), (0, 0, .16), 'kerb', step=2)
        x = 0.; k = 0
        while x < L - .1:
            w = float(rng.uniform(6.4, 11.)); w = w if L - x - w > 6.2 else L - x
            if rng.random() < .07 and w > 7 and x > 12: x += 2.4; w = min(w, L - x)              # a lane between two houses
            floors = int(rng.choice([2, 3, 3, 4, 4, 5])); tint = np.array(pal[int(rng.integers(0, len(pal)))]) * rng.uniform(.74, 1.0); back = float(rng.uniform(0, .35)); h0 = float(rng.uniform(3.5, 3.9)); fh = float(rng.uniform(2.95, 3.25)); top = h0 + floors * fh; at = (float(rng.uniform(0, 30)), float(rng.uniform(0, 30)))
            # ground floor: one or two shops
            n = 2 if w > 7.6 else 1; sw = w / n
            for j in range(n):
                a, b = x + j * sw, x + (j + 1) * sw; pier = .22; face(a, a + pier, back, .16, h0, 'wall', tint, 1., at); face(b - pier, b, back, .16, h0, 'wall', tint, 1., at); hb = 2.75; face(a + pier, b - pier, back, hb, h0, 'wall', tint, .8, at)
                if rng.random() < .60: # open: a lit room
                    q = int(rng.integers(0, 6)); dp = 2.3; face(a + pier, b - pier, back + dp, .16, hb, f'shop{q}', step=1.2)
                    f = Y(back); g = Y(back + dp); warm = [(1., .92, .78), (.92, .96, 1.), (1., .88, .70), (1., .97, .92), (1., .84, .64), (.90, 1., .95)][q]
                    for xx, d in ((a + pier, 1), (b - pier, -1)): c.quad((xx, f if d * s > 0 else g, .16), (0, (g - f) * (1 if d * s > 0 else -1), 0), (0, 0, hb - .16), 'wall', np.array(warm) * .8, .8)
                    y0, y1 = sorted((f, g)); c.quad((a + pier, y0, .165), (sw - 2 * pier, 0, 0), (0, y1 - y0, 0), 'paving', (.8, .74, .66), .8); c.quad((a + pier, y1, hb), (sw - 2 * pier, 0, 0), (0, y0 - y1, 0), 'plain', np.array(warm) * .9, .8); m = (a + b) / 2; c.box((m - .6, min(Y(back + .9), Y(back + 1.0)), hb - .07), (m + .6, max(Y(back + .9), Y(back + 1.0)), hb - .02), 'tube', skip='Z'); lamps.append(((m, Y(back + .9), hb - .10), warm, 260, 1.0, (0, -s * .35, -1))); glow.append([m, Y(back + .9), hb - .05, .55, *warm])
                    if rng.random() < .5: bx(a + .5, b - .5, back - .1, back - .75, .16, .95, 'wall', (.55, .42, .34), .6, 'z', {'f': ('shutter', (.62, .40, .24))}) if rng.random() < .5 else [bx(a + .5 + i * .62, a + 1.05 + i * .62, back - .15, back - .65, .16, .55 + .12 * (i % 3), 'crate', (1, 1, 1), .6, 'z', {'Z': (f'fruit{i % 3}', (1, 1, 1))}) for i in range(int((sw - 1) / .62))]
                else: face(a + pier, b - pier, back + .10, .16, hb, 'shutter', np.array([(.55, .62, .70), (.72, .70, .66), (.42, .55, .50)][int(rng.integers(0, 3))]), 1.2)
                # sign above, tin roof below it
                sg = int(rng.integers(0, 12)); tilt = .10; y_ = Y(back - .18); (c.quad((a + .15, y_, h0 - .92), (sw - .3, 0, 0), (0, -s * tilt, .86), f'sign{sg}', step=1.2) if s > 0 else c.quad((b - .15, y_, h0 - .92), (-(sw - .3), 0, 0), (0, -s * tilt, .86), f'sign{sg}', step=1.2)); bx(a + .15, b - .15, back, back - .17, h0 - .94, h0 - .90, 'plain', (.2, .2, .2), 2)
                if rng.random() < .55: d = 1.15; p = (a + .05, Y(back), hb + .10); q_ = (0, -s * d, -.34); (c.quad(p, (sw - .1, 0, 0), q_, 'shutter', (.40, .46, .60), .8), c.quad((b - .05, Y(back), hb + .085), (-(sw - .1), 0, 0), q_, 'shutter', (.30, .32, .36), .8))
            # floors above
            for f in range(floors):
                z = h0 + f * fh; bays = max(2, int(round(w / 2.9))); bw = w / bays; balcony = rng.random() < .55; bx(x, x + w, back, back - .10, z - .06, z + .10, 'concrete', (.8, .8, .78), 1.2, 'bz')
                for i in range(bays):
                    a = x + i * bw; ww = min(1.45, bw * .55); wh = 1.35; u = a + (bw - ww) / 2; zb = z + 1.0; dr = balcony and i % 2 == 0; zb, wh, ww = (z + .10, 2.15, .95) if dr else (zb, wh, ww); u = a + (bw - ww) / 2; face(a, u, back, z, z + fh, 'wall', tint, 1.2, at); face(u + ww, a + bw, back, z, z + fh, 'wall', tint, 1.2, at); face(u, u + ww, back, z, zb, 'wall', tint, 1.2, at) if zb - z > .12 else None; face(u, u + ww, back, zb + wh, z + fh, 'wall', tint, 1.2, at); lit = rng.random() < .42; t = f'window{int(rng.integers(4, 8)) if lit else int(rng.integers(0, 4))}'; face(u, u + ww, back + .13, zb, zb + wh, 'door' if dr and not lit else t, step=1.4)
                    for xx, sg_ in ((u, 1), (u + ww, -1)): c.quad((xx, Y(back) if sg_ * s > 0 else Y(back + .13), zb), (0, (Y(back + .13) - Y(back)) * (1 if sg_ * s > 0 else -1), 0), (0, 0, wh), 'wall', tint * .9, 2)
                    if not dr: bx(u - .18, u + ww + .18, back, back - .48, zb + wh + .06, zb + wh + .13, 'concrete', tint * .92, 1.2, 'b')
                    if not dr and rng.random() < .22: bx(u + ww * .1, u + ww * .1 + .82, back, back - .34, zb - .66, zb - .08, 'plain', (.74, .74, .70), 1, 'b', {'f': 'ac'})
                if balcony:
                    d = .95; bx(x + .3, x + w - .3, back, back - d, z - .02, z + .10, 'concrete', tint * .9, 1., 'b'); m = int((w - .6) / .20)
                    if rng.random() < .5: [bx(x + .3 + i * .20, x + .325 + i * .20, back - d + .02, back - d + .045, z + .10, z + 1.02, 'plain', (.10, .10, .11), 3, 'zZ') for i in range(m)]; bx(x + .3, x + w - .3, back - d + .06, back - d, z + 1.0, z + 1.06, 'plain', (.14, .13, .13), 3)
                    else: bx(x + .3, x + w - .3, back - d + .10, back - d, z + .10, z + .98, 'wall', tint * 1.02, 1.)
                    if rng.random() < .5: [bx(x + .6 + i * .5, x + .95 + i * .5, back - d + .2, back - d + .22, z + 1.5 - .1 * (i % 2), z + 2.15, 'plain', [(.7, .2, .2), (.86, .86, .8), (.2, .4, .6), (.86, .6, .2)][i % 4], 2) for i in range(int((w - 1.4) / .5))]
            face(x, x + w, back, top, top + .95, 'wall', tint * .95, 1.2, at); bx(x, x + w, back + .12, back - .06, top + .95, top + 1.05, 'concrete', (.7, .7, .68), 2)
            for xx, sg_ in ((x, -1), (x + w, 1)): c.quad((xx, Y(back) if sg_ * s > 0 else Y(back + 6), h0 * 0 + .16), (0, (Y(back + 6) - Y(back)) * (1 if sg_ * s > 0 else -1), 0), (0, 0, top + .8), 'wall', tint * .8, 2.)
            c.rod((x + .12, Y(back - .07), .2), (x + .12, Y(back - .07), top), .05, 'plain', (.42, .42, .42), 5, 3.)
            if rng.random() < .6: xx = x + float(rng.uniform(1, w - 1)); c.rod((xx, Y(back + 1.6), top + .3), (xx, Y(back + 1.6), top + 1.9), .55, 'plain', (.05, .05, .055), 10, .9)
            if rng.random() < .16 and w > 7: (c.quad((x + .8, Y(back + .3), top + 1.4), (6.0, 0, 0), (0, 0, 3.0), f'advert{k % 3}', step=1.5) if s > 0 else c.quad((x + 6.8, Y(back + .3), top + 1.4), (-6.0, 0, 0), (0, 0, 3.0), f'advert{k % 3}', step=1.5)); [c.rod((xx, Y(back + .4), top), (xx, Y(back + .4), top + 1.4), .05, 'plain', (.2, .2, .2), 4) for xx in (x + 1.2, x + 6.2)]
            x += w; k += 1
        # lamp posts with a long arm, poles with their wires
        for i in range(6):
            xx = 16. + i * 32.; y = kerb + s * .55; c.rod((xx, y, .16), (xx, y, 7.6), .085, 'plain', (.32, .33, .34), 7, 2.5, .055); c.rod((xx, y, 7.55), (xx, y - s * 1.9, 8.05), .04, 'plain', (.32, .33, .34), 5); hy = y - s * 2.2; c.box((xx - .13, hy - .34, 8.02), (xx + .13, hy + .34, 8.12), 'plain', (.3, .3, .32), 1, 'z'); c.quad((xx - .11, hy + .30, 8.018), (.22, 0, 0), (0, -.60, 0), 'lampglow'); lamps.append(((xx, hy, 7.98), (1., .70, .40), 5200, .30, (0, -s * .10, -1), 2.55)); glow.append([xx, hy, 8.0, 1.5, 1., .72, .42])
            px = xx + 13.; py = kerb + s * 1.0; c.rod((px, py, .16), (px, py, 8.6), .11, 'concrete', (.7, .7, .68), 6, 2.5, .08); [c.box((px - .05, py - .9, z), (px + .05, py + .9, z + .08), 'plain', (.25, .22, .2), 2) for z in (7.7, 8.3)]; [c.wire((px, py + o, z), (px + 32., py + o, z), sg, .010 + .006 * (o == .2)) for o, z, sg in ((-.8, 7.8, .5), (-.3, 7.8, .62), (.2, 7.4, .9), (.8, 7.8, .5), (0, 8.4, .4), (.35, 6.9, .8))]
            if i % 2: c.wire((px, py, 7.5), (px + 4., Y(.2), 6.2), .3); c.box((px - .22, py - .16, 3.2), (px + .22, py + .16, 4.0), 'plain', (.5, .5, .5), 1)
        for i in range(3): # festival bulbs across a few fronts
            x0 = float(rng.uniform(4, L - 22)); m = 26; t = np.linspace(0, 1, m); [(c.box((x0 + 16 * q - .035, Y(-.35) - .035, 4.4 + .5 * abs(math.sin(q * math.pi * 4)) - .035), (x0 + 16 * q + .035, Y(-.35) + .035, 4.4 + .5 * abs(math.sin(q * math.pi * 4)) + .035), 'bulb', skip='', step=9), glow.append([x0 + 16 * q, Y(-.35), 4.4 + .5 * abs(math.sin(q * math.pi * 4)), .16, *[(1, .72, .30), (1, .35, .22), (.42, 1, .5), (.45, .6, 1)][int(q * m) % 4]])) for q in t]
    side(1); side(-1)
    # the middle: raised strip, pillars, the metro line overhead
    y0, y1 = -7.0 - .75, -7.0 + .75
    c.quad((0, y0, .28), (L, 0, 0), (0, y1 - y0, 0), 'paving', (.8, .8, .78), 1.); [(c.quad((i * 1.2, y1, 0), (0, 0, .28), (1.2, 0, 0), 'plain', (.9, .7, .1) if i % 2 else (.06, .06, .06), 2), c.quad((i * 1.2 + 1.2, y0, 0), (0, 0, .28), (-1.2, 0, 0), 'plain', (.9, .7, .1) if i % 2 else (.06, .06, .06), 2)) for i in range(int(L / 1.2))]
    for i in range(8):
        px = 12. + i * 24.; n = 12; c.rod((px, -7., .2), (px, -7., 7.4), .72, 'concrete', (.95, .95, .92), n, 1.2); c.box((px - .8, -9.6, 7.3), (px + .8, -4.4, 8.5), 'concrete', (.95, .95, .92), 1.); [c.box((px - .73, -7. + sd * .75 - .02, 2.0), (px + .73, -7. + sd * .75 + .02, 3.0), 'number', skip='xXzZ' + ('y' if sd > 0 else 'Y'), step=1.5) for sd in (-1, 1)]
        for z in (.7, 1.3): c.rod((px, -7., z), (px, -7., z + .30), .735, 'plain', (.86, .66, .06) if z < 1 else (.05, .05, .05), n, 1)
    c.box((0, -11.2, 8.5), (L, -2.8, 9.0), 'concrete', (.9, .9, .88), 1.6, 'xX'); c.box((0, -9.6, 8.1), (L, -4.4, 8.5), 'concrete', (.8, .8, .8), 1.6, 'xXZ'); [c.box((0, y, 9.0), (L, y + .22, 10.1), 'concrete', (.95, .95, .92), 1.6, 'xXz') for y in (-11.2, -3.02)]
    for i in range(16): xx = 6. + i * 12.; c.box((xx - .6, -7.06, 8.02), (xx + .6, -6.94, 8.08), 'tube', step=2); lamps.append(((xx, -7., 7.98), (.86, .94, 1.), 160, 1.0, (0, 0, -1))); glow.append([xx, -7., 8.0, .7, .86, .94, 1.])
    # a sign over the road
    c.rod((150., 3.3, .16), (150., 3.3, 6.6), .12, 'plain', (.5, .5, .5), 8, 2.); c.rod((150., 3.3, 6.5), (150., -3.4, 6.5), .08, 'plain', (.5, .5, .5), 6, 2.); c.quad((149.86, 1.6, 5.3), (0, -4.6, 0), (0, 0, 1.45), 'board', step=1.)
    # parked three-wheelers, a tea stall
    for px, py, d in ((30., 1.75, 1), (34.2, 1.8, 1), (101., 1.7, 1), (166., 1.8, 1), (66., -13.8, -1), (70., -13.7, -1), (140., -13.8, -1)): rickshaw(c, px, py, d)
    sx, sy = 118., 4.3; c.box((sx, sy - .5, .16), (sx + 1.9, sy + .5, 1.05), 'plain', (.16, .30, .46), .6, 'z'); c.box((sx - .05, sy - .58, 1.05), (sx + 1.95, sy + .58, 1.10), 'plain', (.6, .6, .6), .6); [c.rod((sx + a, sy + b, 1.1), (sx + a, sy + b, 2.2), .02, 'plain', (.3, .3, .3), 4) for a in (0, 1.9) for b in (-.5, .5)]; c.quad((sx - .3, sy - .9, 2.12), (2.5, 0, 0), (0, 1.8, .22), 'plain', (.10, .26, .60), .6); c.quad((sx + 2.2, sy - .9, 2.10), (-2.5, 0, 0), (0, 1.8, .22), 'plain', (.08, .2, .46), .6); [c.rod((sx + .3 + i * .4, sy, 1.1), (sx + .3 + i * .4, sy, 1.36), .10, 'plain', (.7, .7, .7), 8) for i in range(3)]; lamps.append(((sx + .95, sy, 2.02), (1., .74, .42), 260, .1, (0, 0, -1))); glow.append([sx + .95, sy, 1.98, .55, 1., .78, .46])
    return lamps, glow


def rickshaw(c, x, y, d):
    """A parked auto-rickshaw: green body, yellow hood, three wheels. d: +1 looks along the road."""
    G, Y_, K = (.9, .95, .9), (.95, .95, .9), (.05, .05, .055); X = lambda a: x + d * a
    prof = [(-1.25, .34), (-1.25, .92), (-1.05, 1.02), (.62, 1.02), (.98, .92), (1.20, .60), (1.24, .34)]; hood = [(-1.18, 1.0), (-1.14, 1.55), (-.95, 1.72), (.50, 1.76), (.74, 1.66), (1.02, .95)]
    for P, t, w in ((prof, 'autogreen', .64), (hood, 'autoyellow', .60)):
        for (a, z), (b, z2) in zip(P, P[1:]):
            if t == 'autoyellow' and a > .7: continue
            c.quad((X(a), y - d * w, z), (0, d * 2 * w, 0), (X(b) - X(a), 0, z2 - z), t, G if t == 'autogreen' else Y_, .6); c.quad((X(a), y + d * w, z), (0, -d * 2 * w, 0), (X(b) - X(a), 0, z2 - z), 'plain', K, .8)
    for sd in (-1, 1):
        yy = y + sd * .64; q = lambda a0, z0, a1, z1, t, ti: c.quad((X(a0), yy, z0) if sd * d < 0 else (X(a1), yy, z0), ((X(a1) - X(a0)) * (1 if sd * d < 0 else -1), 0, 0), (0, 0, z1 - z0), t, ti, .5)
        q(-1.25, .34, -.55, 1.02, 'autogreen', G); q(.35, .34, 1.1, .80, 'autogreen', G); q(-1.14, 1.02, -.62, 1.70, 'autoyellow', Y_); q(-.55, .34, .35, .42, 'plain', K); c.rod((X(.66), yy * 1. - sd * .03, .8), (X(.60), yy - sd * .04, 1.70), .02, 'plain', K, 4)
    c.quad((X(1.0), y - d * .56, .98), (0, d * 1.12, 0), (-d * .28, 0, .70), 'plain', (.10, .12, .15), 1); c.box((min(X(-.75), X(-.2)), y - .52, .5), (max(X(-.75), X(-.2)), y + .52, .80), 'plain', (.12, .10, .10), .6, 'z')
    for a, b in ((-.78, .56), (-.78, -.56), (.98, 0)): n = 12; t = np.linspace(0, 2 * np.pi, n + 1); [c.rod((X(a), y + b - .06, .23), (X(a), y + b + .06, .23), .23, 'plain', K, 12, 1), c.quad((X(a) - .12, y + b + np.sign(b or 1) * .065, .12), (.24 if (b or 1) < 0 else .24, 0, 0), (0, 0, .22), 'plain', (.4, .4, .4), 1)]
    c.box((min(X(-1.27), X(-1.25)), y - .56, .74), (max(X(-1.27), X(-1.25)), y - .44, .84), 'red', step=2); c.box((min(X(-1.27), X(-1.25)), y + .44, .74), (max(X(-1.27), X(-1.25)), y + .56, .84), 'red', step=2)
