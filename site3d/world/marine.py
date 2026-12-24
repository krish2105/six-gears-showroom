"""Marine Drive, Mumbai, just after the sun has gone: the promenade and the sea on the left, art deco houses on the right, a long string of warm lamps around the bay. House names are invented."""
import numpy as np, math
from india import *
L = 300.; LANE = dict(road=(-21.6, 2.7)); SHEET, PLANTS, SKY = 'india', 'dusk', 'marine'; EMIT = 5.; TAR = (.10, .095, .09); EYE = ((20, -1.2, 2.2), (70, 1., 4.), 20); SEED = 51; MUTE = .15; LIFT = .16; EXPO = .7; CELL = .16; WARMC = (1., .70, .40)
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree; r = I.side(-1, -21.6); pick = lambda *a: a[int(rng.integers(0, len(a)))]
    # ---- the promenade, the wide sea wall to sit on, the concrete blocks in front of it
    I.kerb(2.7, 1, 'kerbw'); I.flat(0, L, 2.86, 12.4, .18, 'concrete', (1.04, .98, .90), 1.6); [I.flat(0, L, y, y + .35, .186, 'red', (1., .95, .9), 3.) for y in (5.4, 11.2)]
    I.wall((L, 12.4, .18), (-1, 0, 0), L, .52, 'concrete', (1.05, 1., .94), 1.6); I.wall((0, 12.4, .18), (1, 0, 0), L, .52, 'concrete', (1.05, 1., .94), 1.6); I.flat(0, L, 12.32, 13.5, .72, 'concrete', (1.16, 1.12, 1.05), 1.6); I.wall((L, 13.5, -3), (-1, 0, 0), L, 3.72, 'concrete', (.8, .78, .74), 2.4)
    for row, (y, z, d) in enumerate(((14.9, -.55, 3.), (17.2, -1.6, 3.4))): [I.tetrapod(x + R(-.4, .4), y + R(-.4, .4), z + R(-.15, .15), 1.55, (.95 - .2 * row, .92 - .2 * row, .87 - .2 * row)) for x in np.arange(1.5, L, d)]
    for i in range(10): x = 7. + i * 30.; I.lamp(x, 3.5, 8.6, ((0, -1),), 2.0, size=1.0, watt=1100, bulb=WARMC, col=(.10, .11, .11)); I.lamp(x + 15, -9.75, 8.6, ((0, 1), (0, -1)), 2.0, size=1.0, watt=1100, bulb=WARMC, col=(.10, .11, .11)); [T('coconut', x + a, 4.7 + R(-.2, .3), .15, R(.62, .92)) for a in (7.5, 22.)]
    # ---- the middle
    I.kerb(-8.9, -1); I.kerb(-10.6, 1); I.land([-10.44, -9.75, -9.06], [.17, .24, .17], 'grass', (.9, .9, .8)); [I.hedge(x + 17, x + 34, -9.75, .9, .62, .2, 'blooms' if x % 60 else 'hedge') for x in range(0, int(L), 30)]
    # ---- the far walk and the houses
    I.kerb(-21.6, -1, 'kerbw'); r.flat(0, L, .16, 4.6, .17, 'concrete', (.98, .92, .85), 1.8); [T('small' if i % 3 else 'coconut', 5 + i * 20., -24.6, .15, R(.5, .72) if i % 3 else R(.7, .9)) for i in range(15)]
    def curve(xc, d0, rad, side, z0, z1, tex, tint=(1, 1, 1), out=0., n=6, off=0.): # a rounded corner; side -1 at the near end, +1 at the far end
        a = np.linspace(0, math.pi / 2, n + 1); P = [np.array([xc + side * (rad + out) * math.sin(q), r.Y(d0 + rad - (rad + out) * math.cos(q)), z0]) for q in a]; P = P if side < 0 else P[::-1]; l = 0.
        for u, v in zip(P[:-1], P[1:]) if side > 0 or True else (): u, v = (u, v); w = np.linalg.norm(v - u); c.quad(u, v - u, (0, 0, z1 - z0), tex, tint, 2.4, (off + l, 0)); l += w
        return P
    def slab(P, xc, d0, rad, z, tint): m = np.array([xc, r.Y(d0 + rad), z]); [c.grid(np.array([[m, p * [1, 1, 0] + [0, 0, z]], [m, q * [1, 1, 0] + [0, 0, z]]]), 'plain', 1, tint) for p, q in zip(P[:-1], P[1:])]
    def deco(x0, x1, k, floors, name=None, d=8.6, rad=3.6, mid='fins0'):
        tex = f'deco{k}'; z0 = 4.2; h = z0 + 3.2 * floors; band = ((.72, .46, .30), (.32, .50, .46), (.74, .34, .24), (.30, .38, .50))[k]; pale = ((1., .94, .80), (.88, .94, .88), (1.02, .88, .76), (.96, .95, .92))[k]; xm = (x0 + x1) / 2; off = 9.6 * float(rng.integers(0, 4)) + 3.2 * float(rng.integers(0, 3)); a, b = x0 + rad, x1 - rad
        r.face(a, xm - 2.2, d, z0, h, tex, (1, 1, 1), 2.4, (off, 0)); r.face(xm + 2.2, b, d, z0, h, tex, (1, 1, 1), 2.4, (off + 3.2, 0)); curve(a, d, rad, -1, z0, h, tex, off=off); curve(b, d, rad, 1, z0, h, tex, off=off + 6.4)
        r.box(xm - 2.2, xm + 2.2, d - .7, d + 1, 0, h + 2.6, mid, step=1.6); [r.box(xm - w, xm + w, d - .5, d + 1, h + 2.6 + i * .7, h + 3.3 + i * .7, 'white', pale, 1.4) for i, w in enumerate((1.7, 1.15, .6))]; c.rod((xm, r.Y(d), h + 4.6), (xm, r.Y(d), h + 8.2), .05, 'plain', (.5, .5, .5), 5, 2)
        for f in range(floors): # curved balconies
            z = z0 + 3.2 * f - .12
            if f % 1 == 0:
                for xc, s_ in ((a, -1), (b, 1)): P = curve(xc, d, rad, s_, z, z + .95, 'white', pale, .95); slab(P, xc, d, rad, z, np.array(pale) * .55)
                for u, v in ((a, a + 3.), (b - 3., b)): r.face(u, v, d - .95, z, z + .95, 'white', pale, 1.5); c.quad((u, max(r.Y(d - .95), r.Y(d)), z), (0, -.95, 0), (v - u, 0, 0), 'plain', np.array(pale) * .55, 2.); r.face(u, v, d - .98, z + .34, z + .50, 'plain', band, 3.)
        r.box(a, b, d - .25, d + .3, h, h + 1.0, 'white', pale, 1.6); [curve(xc, d, rad, s_, h, h + 1.0, 'white', pale, .25) for xc, s_ in ((a, -1), (b, 1))]; r.flat(x0, x1, d, d + 15, h + .2, 'plain', (.4, .38, .35), 6.); r.ends(x0, x1, d + rad, d + 15, 0, h + .9, 'white', np.array(pale) * .92, 2.4)
        # ground floor: glass fronts, a canopy over the door
        r.face(a, b, d + .9, .17, z0, 'plain', (.10, .09, .09), 2.); curve(a, d, rad, -1, 0, z0, 'white', np.array(pale) * .8); curve(b, d, rad, 1, 0, z0, 'white', np.array(pale) * .8); m = max(2, int((b - a) / 3.6)); w = (b - a) / m
        for i in range(m):
            u = a + i * w; r.box(u - .18, u + .18, d - .02, d + .95, 0, z0, 'white', pale, 1.2); lit = rng.random() < .75; r.face(u + .4, u + w - .4, d + .84, .5, 3.3, 'bulb' if lit else 'office', np.array(pick((1., .74, .46), (1., .84, .62), (.8, .9, 1.))) * R(.10, .24) if lit else (.6, .6, .7), 1.4); lit and i % 2 and I.light((u + w / 2, r.Y(d - .6), 2.8), (1., .78, .50), 90, .8, (0, .5, -1)); i % 3 == 1 and r.shade(u, u + w, d, 3.6, 1.7, .5, 'awning')
        r.box(xm - 2.6, xm + 2.6, d - 2.6, d, 3.3, 3.62, 'white', pale, 1.4, skip=''); I.light((xm, r.Y(d - 1.6), 3.2), (1., .80, .52), 160, .8); name and r.face(xm - 3., xm + 3., d - 2.64, 3.62, 5.1, name, step=1.)
        r.box(x0, xm - 3., 4.6, 4.9, .17, 1.15, 'white', pale, 1.5); r.box(xm + 3., x1, 4.6, 4.9, .17, 1.15, 'white', pale, 1.5); r.flat(x0, x1, 4.9, d + .9, .17, 'concrete', (.9, .84, .78), 2.4); [T('bush', R(x0 + 2, x1 - 2), r.Y(R(5.6, 7.2)), .1, R(.5, .9)) for _ in range(3)]; T(pick('coconut', 'small'), x0 + 2.4, r.Y(6.4), .1, R(.7, .95))
    x = 2.
    for w, k, f, n, mid in ((33, 0, 5, 'sea0', 'fins0'), (28, 1, 5, 'sea3', 'fins1'), (38, 3, 6, None, 'fins1'), (30, 2, 5, 'sea2', 'fins0'), (36, 0, 6, 'sea1', 'fins0'), (29, 1, 5, None, 'fins1'), (34, 2, 6, None, 'fins0'), (28, 3, 5, None, 'fins1')): deco(x, x + w, k, f, n, mid=mid); r.flat(x + w, x + w + 5.5, 4.6, 30, .1, 'concrete', (.6, .56, .5), 3.); x += w + 5.4
    for i in range(12): # newer houses behind, far enough to fade
        a = i * 25. + R(0, 6); w = R(13, 19); h = R(34, 78); d = R(34, 62); tone = np.array(pick((.42, .42, .46), (.5, .44, .40), (.36, .40, .44))); r.box(a, a + w, d, d + 14, 0, h, 'office', tone, 4.); r.box(a - .2, a + w + .2, d - .2, d + 14.2, h, h + 1.2, 'plain', tone * .7, 4.)
        for _ in range(int(w * h / 26)): u, v = a + 1.2 + float(rng.integers(0, int((w - 2) / 1.6))) * 1.6, 2 + float(rng.integers(0, int(h / 3.2) - 1)) * 3.2; r.face(u, u + 1.3, d - .04, v, v + 1.5, 'bulb', np.array(pick((1., .70, .40), (1., .84, .62), (.75, .88, 1.))) * R(.05, .16), 3.)
    # ---- people on the wall, looking at the water
    cloth = [(.55, .10, .12), (.10, .20, .42), (.62, .46, .10), (.70, .68, .62), (.12, .34, .26), (.40, .12, .34), (.08, .08, .10)]; x = 6.
    while x < L - 6:
        n = pick(1, 2, 2, 3); [I.person(x + .62 * j + R(-.05, .05), 13.0, .72, math.pi / 2 + R(-.25, .25), pick(*cloth), pick((.05, .06, .10), (.10, .09, .08), (.03, .03, .04))) for j in range(n)]; x += R(5, 13)
    [I.person(x, y, .18, a, pick(*cloth), pick((.05, .06, .10), (.10, .09, .08)), False, s_) for x, y, a, s_ in ((22, 7.4, 0, False), (22.7, 8.1, .1, True), (84, 9.4, 3.1, False), (131, 8.2, .05, True), (131.5, 7.5, 0, False), (188, 9.8, 3.2, True), (243, 7.2, 0, False), (276, 8.8, 3.1, False))]
    # ---- once only: signs; tea and kulfi stalls with their lamps
    I.only(0); I.sign(34, 3.5, 'marine', 3., .94, 2.5); I.only(1); I.gantry(120, 3.6, -9.75, [(-.6, 'chowpatty'), (-6.2, 'marine')]); I.only(2)
    for i, (x, t) in enumerate(((60, 'ad1'), (68, 'ice'), (76, 'ad0'), (84, 'ad1'), (92, 'ice'))):
        c.box((x, 9.4, .18), (x + 3., 10.9, 1.15), 'plain', ((.10, .30, .42), (.60, .16, .24), (.62, .46, .12))[i % 3], 1.); [c.rod((x + a, b, .2), (x + a, b, 2.7), .03, 'plain', (.4, .4, .42), 5, 2) for a in (.05, 2.95) for b in (9.4, 10.9)]; c.quad((x - .3, 8.7, 2.6), (3.6, 0, 0), (0, 2.5, .25), 'awning', step=1.); c.quad((x - .3, 8.7, 2.38), (3.6, 0, 0), (0, 0, .24), 'awning', step=1.); c.quad((x + .1, 9.36, 1.7), (2.8, 0, 0), (0, 0, .95), t, (1.6, 1.6, 1.6), 1.); I.light((x + 1.5, 9.0, 2.3), (1., .80, .52), 60, .5, (0, .1, -1)); [I.shine(x + a, 8.72, 2.32, .22, (1., .74, .40)) for a in (.1, 1., 2., 2.9)]; I.person(x + 1.2, 8.3, .18, math.pi / 2, pick(*cloth), (.05, .05, .08), False)
    I.only(); return I.lamps, I.glow
