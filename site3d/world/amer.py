"""The road past the lake palace, the sun low behind us: a stone promenade with pavilions on the left, Jal Mahal standing in the water, dry hills on the right."""
import numpy as np, math
from india import *
L = 300.; LANE = dict(road=(-14.0, 2.7)); SHEET, PLANTS, SKY = 'jaipur', 'dusk', 'amer'; EMIT = .02; TAR = (.11, .10, .095); EYE = ((20, -1.2, 2.2), (70, 9., 3.), 22); SEED = 12; MUTE = .3; LIFT = .14; EXPO = .1; CELL = .16; LAKE = -2.2; ANCHOR = 200.
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree; S1, S2 = (1.02, .92, .76), (1.06, .98, .86)
    # ---- the promenade
    I.kerb(2.7, 1); I.flat(0, L, 2.86, 9.6, .18, 'pave', (1.02, 1., .98), 1.5); [I.flat(0, L, y, y + .3, .186, 'sand', (1.05, 1., .95), 3.) for y in (3.2, 8.9)]
    I.jaliwall(0, L, 9.9, .82, 'sand', S2, .1, 3.0); I.wall((0, 10.2, LAKE - 1), (1, 0, 0), L, 3.3, 'rubble', S1, 2.2); I.land([10.1, 12.6, 15.5], [-.6, -1.7, LAKE - .9], 'rock', (.9, .82, .72), .5, 1.6)
    for i in range(10): x = 12. + i * 30.; I.lamp(x, 3.9, 5.2, ((0, 1), (0, -1)), 1.0); I.bench(x + 9, 8.2); I.bench(x + 19, 8.2); T('bougain', x + 15, 4.4, .15, R(.7, 1.05)); [(I.only(k), T('ashoka', x + 13, 4.2, .15, R(.5, .7))) for k in (0, 2) if i % 2]; I.only()
    for x in (45., 145., 245.): # pavilions standing out over the water
        c.box((x - 3.4, 9.7, LAKE - 1), (x + 3.4, 15.4, .5), 'rubble', S1, 2., 'zZ'); I.flat(x - 3.4, x + 3.4, 9.7, 15.4, .5, 'pave', step=1.6); I.chhatri(x, 12.6, .5, 4.4, 2.9, 'sand', S2, 'cream', (1.06, .98, .86), 2); [I.jaliwall(x + a, x + b, y, .85, 'sand', S2, .5, 1.7) for a, b, y in ((-3.3, 3.3, 15.2),)]
    # ---- the middle and the far side
    I.kerb(-5.3, -1); I.kerb(-7.0, 1); I.land([-6.84, -6.5, -6.15, -5.8, -5.46], [.17, .25, .29, .25, .17], 'grass', (1., .95, .8)); [I.lamp(x + 15, -6.15, 8.4, reach=1.9, fancy=False, col=(.55, .56, .58)) for x in range(0, int(L), 30)]; [I.hedge(x + 1, x + 13, -6.15, .8, .7, .22, 'blooms' if x % 60 else 'hedge') for x in range(0, int(L), 30)]; [T('bougain', x + 21, -6.15, .25, R(.7, 1.)) for x in range(0, int(L), 30)]
    I.kerb(-14.0, -1); I.flat(0, L, -16.2, -14.16, .17, 'pave', step=1.8); X = lambda k, a: (lambda x: a * I.B(x, x * 0 + k, 37, 3) + 0.)
    P = I.land([-16.2, -17.4, -19, -21.5, -25, -30, -37, -46, -58, -74], [.15, .3, lambda x: .8 + .9 * I.B(x, x * 0, 21, 3), lambda x: 2.0 + 2.2 * I.B(x, x * 0 + 9, 25, 3), lambda x: 3.6 + 2.6 * I.B(x, x * 0 + 20, 31, 3), lambda x: 6. + 3.4 * I.B(x, x * 0 + 40, 41, 3), lambda x: 10. + 4 * I.B(x, x * 0 + 60, 47, 3), lambda x: 15. + 5 * I.B(x, x * 0 + 80, 57, 3), lambda x: 21. + 6 * I.B(x, x * 0 + 100, 57, 3), lambda x: 25. + 7 * I.B(x, x * 0 + 130, 57, 3)], 'scrub', (1.02, .88, .66), 1.5, 2.5)
    def ground(x, y): i = int(np.argmin(abs(P[:, 0, 0] - x % L))); return float(np.interp(y, P[i, :, 1], P[i, :, 2]))
    for i in range(46): x, y = R(0, L), -R(17.4, 30); T(('bush', 'thor', 'bush', 'bougain')[i % 4], x, y, ground(x, y) - .1, R(.6, 1.3) if i % 4 != 1 else R(.5, .9))
    for i in range(60): x, y = R(0, L), -R(30, 72); T(('bush', 'small', 'thor')[i % 3], x, y, ground(x, y) - .2, R(.8, 1.6) if i % 3 != 2 else R(.7, 1.1))
    for i in range(34): x, y = R(0, L), -R(17.5, 40); z = ground(x, y); r = R(.4, 1.6); a = np.linspace(0, 2 * np.pi, 9); c.grid(np.array([[(x + math.cos(q) * r * f * (1 + .25 * math.sin(q * 3 + i)), y + math.sin(q) * r * f * (1 + .2 * math.cos(q * 2 + i)), z - .2 + g * r) for f, g in ((1.05, 0), (1., .5), (.66, .86), (.02, .98))] for q in a]), 'rock', 2, (1.05, .92, .76))
    I.sign(24, 3.6, 'amer', 3.0, 1., 2.4); I.sign(200, 3.6, 'mile', .55, .66, .2, 1)
    # ---- stretch one: a flight of steps to the water between two corner pavilions, and a small temple on the hill
    I.only(0)
    for k in range(9): I.flat(84, 112, 10.1 + k * .55, 10.1 + (k + 1) * .55, -.1 - k * .28, 'sand', S2, 2.); I.wall((84, 10.1 + (k + 1) * .55, -.1 - (k + 1) * .28), (1, 0, 0), 28, .28, 'sand', np.array(S2) * .8, 3.)
    for x in (82.2, 113.8): c.box((x - 1.7, 9.8, LAKE - 1), (x + 1.7, 15.6, 1.4), 'cream', S1, 2., 'z'); I.chhatri(x, 13.9, 1.4, 2.6, 2.2, 'cream', S2, 'cream', S2)
    hx, hy = 210., -52.; z = ground(hx, hy) - 1.5; c.box((hx - 9, hy - 7, z - 3), (hx + 9, hy + 7, z + 2.5), 'cream', S1, 2.4, 'z'); c.box((hx - 6, hy - 5, z + 2.5), (hx + 6, hy + 4, z + 7.), 'cream', S2, 2., 'z'); [c.quad((hx + 5.4 - i * 2.2, hy + 4.04, z + 2.6), (-1.7, 0, 0), (0, 0, 3.4), 'archj', (1.1, 1.05, .95), 1.6) for i in range(5)]; I.eave(hx - 6, hx + 6, hy - 5, hy + 4, z + 7.1, .8, .25, 'cream', S2); I.dome(hx, hy - .5, z + 7.2, 3., 'cream', S2); [I.chhatri(hx + a, hy + b, z + 7., 1.8, 1.6, 'cream', S2, 'cream', S2) for a in (-4.8, 4.8) for b in (-3.8, 2.8)]
    # ---- stretch two: the lake palace; it is also seen in the water
    I.only(1, True, 200.); cx, cy, w = 200., 70., 19.; P1, P2 = (1.10, .94, .72), (1.16, 1.03, .84); z0 = LAKE - .6
    def front(u, n, half, at): # one of the four sides: arches at the water, small windows above
        u, n = np.array(u, float), np.array(n, float); o = np.array([cx, cy, 0]) + n * half; b = 2 * half / 14
        for i in range(14):
            p = o + u * (-half + i * b); mid = i in (6, 7); c.quad(p + [0, 0, z0], u * b, (0, 0, 3.9), 'cream', P1, 1.8); c.quad(p + u * b * .16 + n * .03 + [0, 0, LAKE - .1], u * b * .68, (0, 0, 2.75), 'archj', np.array(P2) * 1.05, 1.4); c.quad(p + [0, 0, z0 + 3.9], u * b, (0, 0, 3.4), 'cream', P2, 1.8); c.quad(p + u * b * .22 + n * .03 + [0, 0, z0 + 4.5], u * b * .56, (0, 0, 2.2), 'hawa' if mid else 'archj', P2, 1.4); c.quad(p + n * .05 + [0, 0, z0 + 7.3 - .55], u * b, (0, 0, .5), 'band', P2, 1.8); c.quad(p + [0, 0, z0 + 7.3], u * b, (0, 0, .95), 'jali', P2, 1.8, kind=3)
        for zz, out in ((z0 + 3.95, .7), (z0 + 7.32, .9)): a = o + u * -half; c.quad(a + n * out + [0, 0, zz - .22], u * 2 * half, -n * out + [0, 0, .22], 'cream', np.array(P2) * 1.05, 2.); c.quad(a + [0, 0, zz - .06], u * 2 * half, n * out + [0, 0, -.22], 'cream', np.array(P1) * .8, 2.)
    front((1, 0, 0), (0, -1, 0), w, 0); front((0, -1, 0), (-1, 0, 0), w, 1); front((0, 1, 0), (1, 0, 0), w, 2); I.flat(cx - w, cx + w, cy - w, cy + w, z0 + 7.3, 'grass', (1., .9, .7), 4.)
    for a in (-1, 1):
        for b in (-1, 1): # round corner towers with open pavilions
            x, y = cx + a * w, cy + b * w; I.lathe((x, y, z0), [(4.0, 0), (3.7, 3.8), (4.3, 4.0), (3.7, 4.1), (3.6, 7.3), (4.5, 7.4), (3.7, 7.7), (3.7, 8.3)], 'cream', P2, 16); I.flat(x - 2.6, x + 2.6, y - 2.6, y + 2.6, z0 + 8.2, 'cream', P1, 3.)
            for q in range(8): u = q * math.pi / 4 + math.pi / 8; I.column(x + 2.7 * math.cos(u), y + 2.7 * math.sin(u), z0 + 8.2, 2.9, .19, 'cream', P2, 6)
            for q in range(8): u, v = q * math.pi / 4 + math.pi / 8, (q + 1) * math.pi / 4 + math.pi / 8; A = np.array([x + 2.7 * math.cos(u), y + 2.7 * math.sin(u), z0 + 10.0]); B = np.array([x + 2.7 * math.cos(v), y + 2.7 * math.sin(v), z0 + 10.0]); d = B - A; I.scallop(A, d / np.linalg.norm(d), float(np.linalg.norm(d)), 1.2, 'cream', P2); T('bougain', x + 15 * -a, y + 6 * -b, z0 + 7.3, 1.4) if q == 0 else None
            I.lathe((x, y, z0 + 11.1), [(3.0, .0), (4.1, -.35), (4.1, -.25), (3.0, .15), (3.0, .5)], 'cream', P2, 16); I.dome(x, y, z0 + 11.6, 2.75, 'cream', P2, 16)
    for a, b, l in ((0, -1, 1), (0, 1, 1), (-1, 0, 0), (1, 0, 0)): # long roofs with a curved back over the middle of each side
        x, y = cx + a * (w - 1.8), cy + b * (w - 1.8); hx_, hy_ = (4.6, 1.9) if l else (1.9, 4.6); zt = z0 + 7.3; [I.column(x + e * hx_ * (1 if l else 0) + f * hx_ * (0 if l else 1), y + f * hy_ * (1 if l else 0) + e * hy_ * (0 if l else 1), zt, 3., .2, 'cream', P2, 6) for e in (-1, -.33, .33, 1) for f in (-1, 1)]; I.eave(x - hx_, x + hx_, y - hy_, y + hy_, zt + 3.1, .9, .35, 'cream', P2)
        t = np.linspace(-1, 1, 11); s_ = np.linspace(0, math.pi, 9); G = np.array([[(x + (e * hx_ if l else math.cos(q) * (hx_ + .1)), y + (math.cos(q) * (hy_ + .1) if l else e * hy_), zt + 3.1 + math.sin(q) * 1.9 * (1 - .42 * e * e) + .5 * (1 - e * e)) for q in s_] for e in t]); c.grid(G if l else G[::-1], 'cream', 3, P2)
        [I.lathe((x + (e * hx_ if l else 0), y + (0 if l else e * hy_), zt + 5.2 + .4 * (1 - e * e)), [(.10, 0), (.16, .15), (.03, .35), (.02, 1.)], 'plain', (1.3, .95, .4), 5) for e in (-.7, 0, .7)]
    for i in range(9): a = i * .7; T('small', cx + 9 * math.cos(a), cy + 9 * math.sin(a), z0 + 7.2, R(.45, .6))
    # ---- stretch three: a garden wall and an old house of pink stone on the right
    I.only(2); q = I.side(-1, -17.6); q.box(128, 176, 0, 14, 0, 9.4, 'pink', step=2.4); n = 12
    for i in range(n): x = 128 + i * 4.; q.arch(x, x + 4, -2.6, 0, 4.6, 3.0, 2.2, 1.35, .45, 'pink', step=1.5); q.face(x + 1.3, x + 2.7, -.03, .3, 3.1, 'arch0' if i % 3 else 'gate', step=1.2); q.face(x + .4, x + 1.6, -.03, 5.3, 7.7, 'archj', step=1.2) if i % 3 != 1 else I.oriel(q, x + 2, 0, 5.4, 2.1, 2.1, .8, 1, 'hawa'); q.face(x + 2.3, x + 3.5, -.03, 5.3, 7.7, 'archj', step=1.2) if i % 3 != 1 else None; q.shade(x, x + 4, -2.6, 4.75, .8, .25); q.shade(x, x + 4, -.02, 9.0, .6, .18); I.card(x, x + 4, q.Y(.05), 9.4, 10.3, 'merlon', 4.)
    q.flat(128, 176, -2.6, 0, 4.6, 'pave', step=2.); q.flat(128, 176, 0, 14, 9.35, 'plain', (.6, .5, .42), 3.); q.ends(128, 176, -2.6, 14, 0, 9.4, 'pink'); [I.chhatri(x, q.Y(1.6), 9.4, 2.6, 2.1, 'pink', cap='pink') for x in (130, 152, 174)]; I.jaliwall(96, 127, -17., 1.6, 'pink'); I.jaliwall(177, 210, -17., 1.6, 'pink'); [T('ashoka', x, -19, .3, R(.8, 1.)) for x in list(range(98, 126, 5)) + list(range(180, 210, 5))]
    I.only(); return I.lamps, I.glow
