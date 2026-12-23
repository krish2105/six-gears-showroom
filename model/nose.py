"""Grille, plain badge, gloss surround, fog lamp, bright trim, lower intake and number plate."""
from kit import *
import body as K
from body import B, on, run, strip, land, sm, to_centre, SMAX, PT
from skin import S


def closed(uv, k=1.2): return sm(land(uv), k)
def end(q): return np.r_[q, [[SMAX, q[-1, 1]]]]


def build(M):
    kw = dict(P=B.P, N=B.N)
    # ---- upper grille
    z0, z1 = .655, .800; add('Grille_Back', panel(loops=[np.array([[2.05, z0], [SMAX, z0], [SMAX, z1], [2.05, z1]])], gap=0., step=.02, hem=0, off=-.045, centre=SMAX, **kw), M['dark'])
    add('Grille_Chrome_Upper', strip([(2797, 1151, 18), (2870, 1150, 21), (2950, 1147, 21), (3075, 1137, 20), (3225, 1127, 19)], .014, -.002, tilt=.25, centre=True, r=.003), M['chrome'])
    add('Grille_Chrome_Lower', strip([(2686, 1280, 5), (2705, 1274, 15), (2745, 1269, 26), (2825, 1267, 33), (2950, 1261, 32), (3075, 1252, 30), (3225, 1241, 27)], .014, -.004, tilt=.35, centre=True, r=.004), M['chrome'])
    add('Grille_Slat', strip([(2836, 1209, 15), (2950, 1203, 22), (3075, 1194, 23), (3212, 1186, 23)], .034, -.022, tilt=.15, centre=True, r=.004), M['satin'])
    for i, y in enumerate((-.075, -.200, -.325)): h = K.B.hit([(0, 0)]); s = np.interp(-y, [0, 1], [0, 1]); q = B.P(*np.array([[SMAX - abs(y), .716]]).T, off=-.030)[0]; add(f'Grille_Rib_{i}', both(box((.022, .003, .105), q, np.eye(3))), M['satin'])
    n = np.array([np.cos(.17), 0, np.sin(.17)]); R = frame(n); c = PT['roundel'] - n * .010; t = np.linspace(0, 2 * np.pi, 97)[:-1]; ring = lambda r, z: np.c_[np.cos(t) * r, np.sin(t) * r, np.full(96, z)]; up = np.tile([0, 0, 1.], (96, 1))
    dome = [np.array([[0, 0, .0085]])] + [ring(r, .0085 - .0045 * (r / .064) ** 2) for r in np.linspace(.004, .064, 16)]; F = [(0, 1 + i, 1 + (i + 1) % 96) for i in range(96)]; F += [(1 + j * 96 + i, 1 + (j + 1) * 96 + i, 1 + (j + 1) * 96 + (i + 1) % 96, 1 + j * 96 + (i + 1) % 96) for j in range(15) for i in range(96)]
    add('Badge_Face', place(Mesh(np.concatenate(dome), F), c, R), M['gloss'], 60); add('Badge_Ring', place(sweep(ring(.0668, .004), up, rbox(.0085, .014, .0035, 4), closed=True), c, R), M['chrome'], 60)
    add('Badge_Inner_Ring', place(sweep(ring(.0470, .0070), up, rbox(.0022, .003, .0008, 3), closed=True), c, R), M['chrome'], 60); add('Badge_Seat', place(sweep(ring(.066, -.020), up, rbox(.026, .036, .006, 4), closed=True), c, R), M['satin'], 60)
    # ---- gloss surround, satin inner panel
    inner = [(2362, 1499), (2336, 1530), (2290, 1615), (2262, 1695), (2250, 1765), (2272, 1800), (2320, 1816), (2450, 1828), (2600, 1836), (2730, 1840), (2870, 1836), (3000, 1822), (3100, 1806), (3200, 1791), (3285, 1778)]
    top = [(2362, 1499), (2480, 1504), (2640, 1512), (2780, 1527), (2870, 1547), (2950, 1562), (3105, 1562), (3200, 1548), (3285, 1536)]
    a, b = end(closed(inner)), end(closed(top)); add('Nose_Gloss', panel(loops=[np.concatenate([K.mask_out[::-1], K.lip_top[1:], a[::-1], b[1:]])], gap=.0025, step=.006, centre=SMAX, off=-.0025, hem=.012, **kw), M['gloss'])
    fog = [(2366, 1520), (2385, 1510), (2470, 1516), (2500, 1534), (2543, 1580), (2430, 1701), (2382, 1734), (2310, 1737), (2330, 1640), (2350, 1562)]; hole = [(2626, 1747), (2700, 1696), (2780, 1660), (2850, 1634), (2905, 1606), (3000, 1601), (3105, 1590), (3200, 1575), (3285, 1561)]
    low = [(2626, 1747), (2650, 1792), (2730, 1800), (2850, 1801), (2950, 1795), (3100, 1777), (3200, 1762), (3285, 1749)]; fl = fillet(land(fog), .008, 5); h1, h2 = end(land(hole)), end(land(low))
    inner_loop = np.concatenate([a[::-1], b[1:]])
    # the satin panel stops at the intake opening, which runs across the centre
    satin = np.concatenate([b, h1[::-1], h2[1:], a[::-1][:-1]]); add('Nose_Satin', panel(loops=[satin, inset(even(fl, .003), -.004)], gap=.001, step=.006, centre=SMAX, off=-.011, hem=.030, **kw), M['piano'])
    add('Nose_Trim', strip([(2359, 1498, 4), (2346, 1524, 16), (2324, 1563, 27), (2302, 1614, 32), (2285, 1668, 33), (2274, 1722, 33), (2270, 1762, 31), (2284, 1789, 28), (2316, 1803, 23), (2380, 1809, 21), (2500, 1816, 23), (2600, 1821, 25), (2730, 1823, 27), (2850, 1821, 29), (2950, 1812, 27), (3100, 1794, 24), (3205, 1779, 22), (3285, 1768, 21)], .010, .0005, tilt=.12, centre=True, r=.0035, wide=1.15, k=1.6), M['chrome'])
    add('Fog_Bevel', strip([(2570, 1602, 12), (2552, 1632, 25), (2516, 1672, 28), (2472, 1712, 28), (2424, 1738, 16)], .006, -.0085, tilt=.2, r=.002), M['grey'])
    # ---- fog lamp
    f = even(fl, .003); add('Fog_Cover', panel(loops=[f], gap=.003, step=.006, hem=.002, r=.001, off=-.006, **kw), M['clear']); add('Fog_Rim', panel(loops=[f, inset(f, .0055)], gap=.002, step=.004, hem=.010, off=-.0075, **kw), M['chrome'])
    from lamp import wall
    add('Fog_Wall', both(wall(inset(f, .004), -.010, -.050, .014)), M['reflector']); flute = lambda s, z: -.046 + .0055 * np.abs(np.sin(np.pi * (np.asarray(s) + .25 * np.asarray(z)) / .024))
    P = lambda s, z: B.P(s, z) + B.N(s, z) * flute(s, z)[..., None]
    def N(s, z, h=.0004): n = np.cross(P(s + h, z) - P(s - h, z), P(s, z + h) - P(s, z - h)); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * np.sign((n * B.N(s, z)).sum(-1, keepdims=True))
    add('Fog_Back', panel(P, N, [f], gap=.004, step=.0024, hem=0), M['reflector'])
    add('Fog_Bars', [strip([(2340, 1692, 10), (2380, 1691, 10), (2430, 1686, 10)], .026, -.024, r=.0015), strip([(2352, 1570, 8), (2440, 1571, 8), (2520, 1566, 8)], .022, -.026, r=.0015)], M['reflector'])
    from lamp import lens, rounded
    # two upright bowls with a dark post between them, below the cross bar
    def bowl(x0, x1, y0, y1, deep):
        u, v = np.meshgrid(np.linspace(0, 1, 15), np.linspace(0, 1, 17)); lean = -.16 * (v - .5) * (y1 - y0); uv = np.stack([x0 + (x1 - x0) * u + lean, y0 + (y1 - y0) * v], -1).reshape(-1, 2); P, N, ok = on(uv, -.026); k = (1 - (2 * u - 1) ** 2).ravel(); P = P - N * (deep * k * (.75 + .25 * np.sin(np.pi * v.ravel())))[:, None]
        return Mesh(P, [(j * 15 + i, j * 15 + i + 1, (j + 1) * 15 + i + 1, (j + 1) * 15 + i) for j in range(16) for i in range(14)])
    add('Fog_Bowls', [both(bowl(2352, 2388, 1584, 1682, .017)), both(bowl(2402, 2440, 1584, 1682, .017)), both(bowl(2446, 2478, 1584, 1650, .012))], M['reflector'], 60)
    add('Fog_Post', strip([(2402, 1582, 11), (2398, 1630, 11), (2390, 1682, 11)], .016, -.024, r=.002), M['gloss'])
    from lamp import lens; P, N, _ = on([(2362, 1712)], -.022); add('Fog_Lens', both(place(lens(.050, .018, .005, .006), P[0], frame((.93, -.36, 0)))), M['frost'], 60)
    # ---- lower intake: deep upright fins and two cross slats
    for i, q in enumerate(([(2680, 1682, 12), (2735, 1677, 12), (2782, 1673, 12), (2870, 1666, 14), (2950, 1660, 15), (3130, 1641, 15), (3280, 1619, 15)], [(2600, 1752, 10), (2640, 1750, 11), (2720, 1746, 13), (2870, 1738, 15), (3000, 1723, 15), (3130, 1705, 15), (3280, 1682, 15)])):
        P, N, w = to_centre(*run(q, -.068)); N = N * [1, 1, 0]; P = np.vstack([P, (P * [1, -1, 1])[::-1][1:]]); N = np.vstack([N, (N * [1, -1, 1])[::-1][1:]]); add(f'Intake_Slat_{i}', bar(P, unit(N), .011, .095, .0035), M['piano'])
    yy = [B.P(*B.hit([(x, 1640)])[0])[1] for x in (3001, 3114)]; gap = yy[1] - yy[0]
    for i in range(9):
        y = yy[0] + gap * (i - 4)
        if y > .03: break
        if y < -.47: continue                                        # further out, the solid panel closes the opening
        s = np.interp(-y, -B.P(np.linspace(1.9, SMAX, 200), .37)[::-1, 1], np.linspace(1.9, SMAX, 200)[::-1]); q = B.P(np.array([s]), np.array([.37]), off=-.065)[0]; m = box((.095, .004, .205), [q[0], y, .375], np.eye(3), .001); add(f'Intake_Fin_{i}', both(m) if abs(y) > .004 else m, M['satin'])
    add('Radiator', [box((.004, 1.00, .0045), [.755, 0, z], np.eye(3), .0005) for z in np.arange(.25, .52, .011)], M['smoke'])
    add('Intake_Back', box((.01, 1.10, .32), [.735, 0, .37], np.eye(3), .001), M['dark'])
    # ---- plate and small cover for the towing eye
    x, z, tilt = S['plate']; R = frame((np.cos(tilt), 0, -np.sin(tilt))); add('Plate', place(extrude_plate(.500, .120, .010, .004), [x + .010, 0, z], R), M['plate']); add('Plate_Edge', place(sweep(np.c_[resample(rbox(.494, .114, .009, 5), .004, True), np.full(len(resample(rbox(.494, .114, .009, 5), .004, True)), .0022)], np.tile([0, 0, 1.], (len(resample(rbox(.494, .114, .009, 5), .004, True)), 1)), rbox(.0022, .0010, .0003, 2), closed=True), [x + .010, 0, z], R), M['satin'])
    add('Plate_Holder', place(extrude_plate(.520, .132, .012, .020), [x - .0025, 0, z], R), M['satin'])
    add('Tow_Cover_Line', strip([(2807, 1504, 2), (2811, 1486, 2), (2821, 1480, 2), (2860, 1489, 2), (2875, 1502, 2), (2879, 1522, 2)], .0012, .0004, r=.0002, k=.8), M['dark'])


def extrude_plate(w, h, r, d):
    o = rbox(w, h, r, 6); n = len(o); b = .0008; rings = [np.c_[o, np.full(n, -d / 2)], np.c_[o, np.full(n, d / 2 - b)], np.c_[o * (1 - 2 * b / np.array([w, h])), np.full(n, d / 2)]]; F = [tuple(range(2 * n, 3 * n)), tuple(range(n))[::-1]] + [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in (0, 1) for i in range(n)]; return Mesh(np.concatenate(rings), F)
