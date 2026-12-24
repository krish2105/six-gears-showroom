"""The old walled city of Jaipur in the late afternoon: one pink street of arched shops with cream name boards. Three stretches: an old tall tower behind the roofs,
the Palace of Winds (Hawa Mahal, 1799) on the left, and a city gate that the road passes through."""
import numpy as np, math
from india import *
L = 288.; LANE = dict(road=(-13.9, 2.4)); SHEET, PLANTS, SKY = 'jaipur', 'day', 'pinkcity'; EMIT = .01; TAR = (.11, .10, .095); EYE = ((20, -1.2, 2.2), (70, 3., 4.6), 24); SEED = 8; MUTE = .45; ANCHOR = 134.; LIFT = .16; EXPO = .2; CELL = .16; W = 4.
NAMES = 12; SHOPS = [0, 1, 2, 3, 4, 5, 6, 0, 2, 4, 7]
def infill(I, q): q.face(131.8, 138.6, 3.6, .0, 9.6, 'pink', (1, .98, .95), 1.6); q.flat(131.8, 138.6, -.4, 3.6, .17, 'pave', (.9, .86, .84), 1.5); q.face(131.8, 138.6, 3.5, 6.2, 6.9, 'pink', (1.1, 1.05, 1.), 1.6)   # between the last shop and the gate
def build(c, rng):
    I = India(c, rng, L); R = rng.uniform; T = I.tree
    left, right = I.side(1, 4.7), I.side(-1, -16.2); spice = [(.72, .16, .05), (.86, .52, .06), (.55, .10, .06), (.78, .66, .30), (.22, .30, .08), (.90, .80, .66)]
    I.kerb(2.4, 1, 'kerbw', .18); I.flat(0, L, 2.56, 5.2, .18, 'pave', (.92, .9, .88), 1.4); I.kerb(-13.9, -1, 'kerbw', .18); I.flat(0, L, -14.06, -16.7, .18, 'pave', (.92, .9, .88), 1.4)
    def bays(q, x0, x1, k0): # shops with an arched walk in front, homes above it
        n = int(round((x1 - x0) / W)); w = (x1 - x0) / n; i = 0; k = k0; s = q.way
        while i < n:
            m = min(n - i, int(rng.integers(4, 8))); m = n - i if n - i - m < 3 else m; a, b = x0 + i * w, x0 + (i + m) * w; tall = rng.random() < .30; tone = np.array((1, 1, 1)) * R(.92, 1.07) * np.array([(1, 1, 1), (1., .95, .92), (1., 1.04, 1.0)][int(rng.integers(0, 3))]); back = float(rng.choice([1.9, 2.2, 0.25, 0.25])); low = 4.0; h1 = low + 4.2; h2 = h1 + (3.5 if tall else 0); style = int(rng.integers(0, 4))
            q.flat(a, b, 0, 2.5, .36, 'pave', (.8, .78, .76), 1.4); q.face(a, b, -.02, .16, .37, 'sand', tone, 2.); q.flat(a, b, 0, 2.5, 3.78, 'plain', (.62, .54, .46), 1.6); q.flat(a, b, 0, 5.2, low, 'plain', (.70, .56, .48), 2.); q.flat(a, b, back, 9.5, h2, 'plain', (.62, .52, .46), 4.)
            for j in range(m):
                xa = a + j * w; xb = xa + w; shop = SHOPS[int(rng.integers(0, len(SHOPS)))]; q.arch(xa, xb, 0, .36, low - .36, w - .84, 1.55, 1.15, .42, 'pink', tone, step=1.3); q.face(xa + .12, xb - .12, 2.4, .36, 3.10, f'shop{shop}', (1.15, 1.12, 1.08) if shop != 7 else (1, .9, .8), 1.); q.face(xa, xb, 2.45, .36, 3.78, 'pink', tone * .9, 1.7); nm = (k * 5 + int(k / 12)) % NAMES; k += 1
                q.face(xa + .30, xb - .30, -.03, low - .66, low - .18, f'name{nm}', (1.35, 1.45, 1.5), 1.2); q.shade(xa, xb, -.01, low + .02, .85, .24, 'pink', tone); back > 1 and I.card(xa, xb, q.Y(.10), low + .02, low + .84, 'jali', w, tone)
                if rng.random() < .26: q.shade(xa + .1, xb - .1, -.04, 3.05, 1.5, .55, 'awning')
                if shop != 7 and rng.random() < .55: # goods at the front of the shop
                    if rng.random() < .5: [I.lathe((xa + .8 + g * .62, q.Y(.75), .36), [(.27, 0), (.29, .34), (.22, .36), (.12, .52), (.01, .62)], 'plain', spice[(g + k) % 6], 7) for g in range(4)]
                    else: [q.box(xa + .7 + g * .66, xa + 1.24 + g * .66, .55, .95, .36, .36 + .5 + .2 * (g % 3), 'plain', np.array([(.62, .10, .12), (.10, .30, .42), (.80, .48, .08), (.45, .10, .32), (.75, .70, .58)][(g + k) % 5]), 1.) for g in range(4)]
                for f, (z0, z1) in enumerate(((low, h1), (h1, h2)) if tall else ((low, h1),)):
                    hh = z1 - z0; mid = (xa + xb) / 2; q.face(xa, xb, back, z0, z1, 'pink', tone, 1.6)
                    if style == 0 or (style == 3 and j % 2): I.oriel(q, mid, back, z0 + .95, 1.9, 2.0, .70, 1, 'hawa', tone, 'dome' if f == (1 if tall else 0) else '', 2); [q.face(xa + e, xa + e + .62, back - .02, z0 + .8, z0 + 2.5, 'panel', tone, 1.2) for e in (.12, w - .74)]
                    elif style == 1: [q.face(xa + e, xa + e + 1.12, back - .03, z0 + .55, z0 + 2.75, ('arch0', 'arch1')[(j + f) % 2], tone, 1.2) for e in (.55, 2.33)]; q.shade(xa, xb, back - .02, z0 + 3.1, .55, .16, 'pink', tone)
                    elif style == 2: q.face(mid - .75, mid + .75, back - .03, z0 + .30, z0 + 2.95, 'arch0' if j % 2 else 'archj', tone, 1.2); [q.face(xa + e, xa + e + .80, back - .025, z0 + .7, z0 + 2.4, 'panel', tone, 1.2) for e in (.16, w - .96)]; q.shade(mid - .95, mid + .95, back - .02, z0 + 3.12, .6, .18, 'pink', tone)
                    else: [q.face(xa + e, xa + e + .94, back - .03, z0 + .75, z0 + 2.55, 'archj', tone, 1.2) for e in (.32, 1.53, 2.74)]
                    q.face(xa, xb, back - .035, z1 - .52, z1 - .10, 'band', tone, 1.5)
                q.shade(xa, xb, back - .02, h2 + .06, .5, .12, 'pink', tone * 1.05); I.card(xa, xb, q.Y(back + .02), h2 + .02, h2 + .92, 'merlon', w, tone)
            q.ends(a, b, back, 9.5, low, h2 + .3, 'pink', tone * .95); q.face(a, a + .34, -.05, .16, h1 if back < 1 else low, 'pink', tone * 1.05, 1.4); rng.random() < .55 and [I.chhatri(xx, q.Y(back + 1.5), h2, 1.9, 1.7, 'pink', tone, 'pink', tone * 1.04) for xx in ((a + 1.3, b - 1.3) if m > 4 else (a + m * w / 2,))]; rng.random() < .6 and c.rod((a + 2.6, q.Y(back + 4), h2), (a + 2.6, q.Y(back + 4), h2 + 1.5), .5, 'plain', (.05, .05, .055), 9, 1.)
            i += m
        return k
    k = bays(left, 0, 104, 0); k = bays(left, 164, L, k); k = bays(right, 0, 136, k); k = bays(right, 164, L, k)
    # ---- the middle: stone strip with an iron rail and lamp posts; carts and scooters at the kerb
    I.kerb(-5.3, -1, 'kerbw', .22); I.kerb(-6.3, 1, 'kerbw', .22); I.flat(0, L, -6.14, -5.46, .22, 'sand', (1.05, 1.03, 1.), 1.5)
    [I.rail(x, x + 24, -5.8, .22, .95) for x in range(4, int(L) - 20, 32) if not 130 < x < 160 and not 116 < x + 24 < 160]; [I.lamp(x, -5.8, 6.6, reach=1.3) for x in range(16, int(L), 32) if x != 144]
    cols = [(.55, .06, .05), (.05, .12, .30), (.60, .60, .60), (.04, .04, .05), (.10, .32, .30), (.62, .36, .06)]
    for x in np.arange(6, L - 6, 1.05):
        if (x // 14) % 3 == 0: I.scooter(x, 3.35, cols[int(rng.integers(0, 6))]) if rng.random() < .28 else None
    for x in (40, 97, 178, 232, 270): I.cart(x + R(-3, 3), 3.65, spice)
    for x in (66, 206): z = 7.6; [c.quad((x + e * .02, -16.1 + g * 5.2, z - .35 - .5 * math.sin((g + .5) / 4 * math.pi)), (0, 5.2, (.35 if g < 2 else -.35) * (1 if g in (0, 3) else .45) * -1), (0, 0, .52), 'bunting', step=2., kind=3) for g in range(4) for e in (0,)]
    # ---- the space each stretch fills in its own way
    I.only(0); k = bays(left, 104, 164, k); bays(right, 136, 164, k); tx, ty = 212., 34. # a slim eight-sided tower of seven floors behind the roofs
    prof = lambda z0, r, h: [(r, z0), (r * .97, z0 + h * .84), (r * 1.22, z0 + h * .88), (r * 1.24, z0 + h * .93), (r * .93, z0 + h * .94)]
    z = 0.
    for f in range(7):
        r = 4.3 - f * .32; h = 5.4 - f * .30; I.lathe((tx, ty, 0), prof(z, r, h), 'cream', (1.02, .84, .62), 8, a0=math.pi / 8, a1=2 * math.pi + math.pi / 8)
        for a in range(8): u = (a + .5) * math.pi / 4 + math.pi / 8; ap = r * math.cos(math.pi / 8) * .99 + .04; w_ = r * .52; t = np.array([-math.sin(u), math.cos(u), 0]); p = np.array([tx + ap * math.cos(u), ty + ap * math.sin(u), z + h * .18]) - t * w_ / 2; c.quad(p, t * w_, (0, 0, h * .56), 'archj', (1.05, 1., .86), 2.)
        z += h * .94
    I.chhatri(tx, ty, z, 3.0, 2.8, 'cream', (1.02, .86, .66), 'cream', (1.02, .86, .66)); [T('broad', x, 17.5, 0, .8) for x in (30, 118, 250)]
    I.only(1, False, None); bays(right, 136, 164, k); hx, d0 = 134., 1.2 # the Palace of Winds: thirteen bays side by side, five floors, narrower towards the top
    q = left; w = 2.12; n = 6; FL = [3.9, 2.75, 2.65, 2.55, 2.35, 2.2]; TALL = [5, 5, 4, 4, 3, 3, 3]; q.flat(104, 164, -.0, 5, .30, 'pave', step=1.6); bays(left, 104, 116, k); bays(left, 152, 164, k + 3); I.only(1, False, hx)
    for i in range(-n, n + 1):
        x = hx + i * w; up = TALL[abs(i)]; z = .3
        for f in range(up + 1):
            h = FL[f]; wall_h = h; q.face(x - w / 2, x + w / 2, d0, z, z + h, 'pink', (1.02, 1., .99), 1.2)
            if f == 0: (q.arch(x - w / 2, x + w / 2, d0 - .5, z, h, w - .5, 1.9, .95, .5, 'pink', step=1.3), q.face(x - w / 2 + .1, x + w / 2 - .1, d0 - .04, z, z + 2.9, ('shop0', 'archj', 'shop4', 'arch1', 'shop1')[(i + n) % 5] if i else 'gate', step=1.))
            else: I.oriel(q, x, d0, z + .16, w * .86, h - .42, .74 if i % 2 == 0 else .52, 2, 'hawa', (1.03, 1.01, 1.), 'dome' if f == up else '', 2, 'pink'); q.face(x - w / 2, x + w / 2, d0 - .03, z - .06, z + .12, 'plain', (.95, .90, .84), 2.4)
            if f == up: q.shade(x - w / 2, x + w / 2, d0 - .02, z + h + .05, .42, .10, 'pink'); q.flat(x - w / 2, x + w / 2, d0, d0 + 6, z + h, 'plain', (.6, .48, .42), 3.)
            z += h
    zz = lambda f: .3 + sum(FL[:f + 1]); edge = n * w + w / 2; q.ends(hx - edge, hx + edge, d0, d0 + 6, .3, zz(3), 'pink'); q.ends(hx - 3.5 * w, hx + 3.5 * w, d0, d0 + 6, zz(3), zz(4), 'pink'); q.ends(hx - 1.5 * w, hx + 1.5 * w, d0, d0 + 6, zz(4), zz(5), 'pink')
    for i, f in ((-6.2, 3), (6.2, 3), (-3.2, 4), (3.2, 4)): I.chhatri(hx + i * w, q.Y(d0 + 2.4), zz(f), 1.7, 1.5, 'pink', cap='pink')
    I.only(1)   # behind it: courts of the palace, a white spire, trees
    I.block(hx - 24, hx - 15, 14, 26, 9.5, 'flats', (1.1, .74, .62), step=8.); I.block(hx + 16, hx + 28, 15, 28, 11, 'flats', (1.1, .74, .62), step=8.); [T('broad', hx + a, 16, 0, .9) for a in (-13, 14)]
    I.only(2); infill(I, left); k2 = bays(left, 104, 132, k); bays(left, 144, 164, k2); gx, gd = 138., 5.6 # the city gate: two tall arches for the road, small ones for the walks
    for y0, w_, ow, sp, ri, h in ((3.05, 9.0, 7.7, 5.2, 3.3, 12.4), (-5.95, 9.0, 7.7, 5.2, 3.3, 12.4), (8.2, 5.15, 2.4, 2.5, 1.3, 10.4), (-14.95, 5.4, 2.4, 2.5, 1.3, 10.4)):
        I.archway((gx, y0, 0), (0, -1, 0), w_, h, ow, sp, ri, gd, 'pink', (1.03, 1.0, .98), step=1.4)
        for xx, u in ((gx - .03, -1), (gx + gd + .03, 1)):
            a, b = (y0, -w_) if u < 0 else (y0 - w_, w_); c.quad((xx, a, h - .95), (0, b, 0), (0, 0, .62), 'band', step=1.2); [c.quad((xx, a + b * e, h - 2.75), (0, b * .10, 0), (0, 0, 1.6), 'panel', step=1.2) for e in (.04, .20, .36, .54, .70, .86)]
        for xx in (gx, gx + gd): n_ = max(1, int(w_ / 4)); [c.quad((xx, y0 - w_ * j / n_, h), (0, -w_ / n_, 0), (0, 0, 1.15), 'merlon', step=1.6, kind=3) for j in range(n_)]
        I.flat(gx, gx + gd, y0 - w_, y0, h, 'plain', (.6, .5, .44), 3.)
    for y in (3.05, -5.95, -14.95): I.lathe((gx + .3, y, 0), [(1.05, 0), (1.05, .8), (.80, 1.), (.76, 11.6), (1.0, 12.), (1.0, 13.2), (.8, 13.3)], 'pink', n=8); I.chhatri(gx + .7, y, 13.3, 1.9, 1.7, 'pink', cap='pink'); I.lathe((gx + gd - .3, y, 0), [(1.05, 0), (1.05, .8), (.80, 1.), (.76, 11.6), (1.0, 12.), (1.0, 13.2), (.8, 13.3)], 'pink', n=8)
    for y in (-1.5, -10.4): I.chhatri(gx + gd / 2, y, 12.4, 3.0, 2.2, 'pink', cap='cream', n=2)
    c.quad((gx - .06, 1.0, 9.35), (0, -5.0, 0), (0, 0, 1.55), 'bazaar', step=1.2); bays(right, 144, 164, k); I.block(136, 144, -34, -20.4, 9, 'flats', (1.1, .74, .62), step=8.)
    I.only(); return I.lamps, I.glow
