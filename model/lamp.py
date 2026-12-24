"""Headlamp: clear cover, dark housing, two square projectors, light guide, bright upper strip and ribbed trim."""
from kit import *
import body as K
from body import B, on, run, strip, SMAX


def wall(loop, off0, off1, draft=.012):
    s, z = loop[:, 0], loop[:, 1]; q = inset(loop, draft); a, b = B.P(s, z, off0), B.P(q[:, 0], q[:, 1], off1); n = len(loop); return Mesh(np.concatenate([a, b]), [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])


def rounded(w, h, r, k=7): return rbox(w, h, r, k)


def lens(w, h, r, dome, n=26):
    """A square lens with soft corners and a domed face; x right, y up, z out."""
    o = resample(rounded(w, h, r), .0016, True); t = np.sin(np.linspace(0, np.pi / 2, n)); P = [np.array([[0, 0, dome]])] + [np.c_[o * q, np.full(len(o), dome * np.sqrt(max(0, 1 - q ** 2.6)))] for q in t[1:]]; m = len(o); F = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)]
    for j in range(n - 2): F += [(1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m) for i in range(m)]
    return Mesh(np.concatenate(P), F)


def projector(M, name, uv, off, w, h, glass, turn, cheeks=((-1, .021), (1, .016))):
    P, N, _ = on([uv], off); R = frame((np.cos(turn), -np.sin(turn), .02)); o = resample(rounded(w + .008, h + .008, .015), .002, True); n = len(o); c3 = lambda q, z: np.c_[q, np.full(len(q), z)]
    add(f'{name}_Glass', both(place(lens(w, h, .013, .013), P[0], R)), glass, 60)
    def bracket(sg, ww):                                            # a curved bright cheek: waisted at the ends, widest in the middle, leaning in towards the lens
        v = np.linspace(-1, 1, 25); half = h * .62; bow = .007 * (1 - v ** 2); x0 = w / 2 + .002 + bow * 0; wid = ww * (.55 + .45 * np.sqrt(np.clip(1 - v ** 4, 0, 1))); rows = [np.c_[sg * (x0 + wid * q + .003 * v ** 2), v * half, np.full(25, z0) + .004 * (1 - v ** 2)] for q, z0 in ((0, -.004), (.10, .006), (.55, .010), (.95, .013), (1., .010), (1.02, -.006))]
        F = [(j * 25 + i, j * 25 + i + 1, (j + 1) * 25 + i + 1, (j + 1) * 25 + i) for j in range(5) for i in range(24)]; return outward(Mesh(np.concatenate(rows), F if sg > 0 else [f[::-1] for f in F]))
    add(f'{name}_Side', [both(place(bracket(sg, ww), P[0], R)) for sg, ww in cheeks], M['reflector'], 50)
    add(f'{name}_Shroud', both(place(sweep(c3(np.vstack([o]), -.008), np.tile([0, 0, 1.], (n, 1)), rbox(.012, .030, .003), closed=True), P[0], R)), M['gloss'])


def build(M):
    L = K.lamp_loop; kw = dict(P=B.P, N=B.N)
    add('Lamp_Cover', panel(loops=[L], gap=.0065, step=.006, hem=.003, r=.0012, **kw), M['clear'])
    add('Lamp_Edge', panel(loops=[L, inset(even(L, .004), .0085)], gap=.0065, step=.004, hem=0, off=-.0032, **kw), M['gloss'])
    back = inset(even(fillet(L, .016, 6), .006), .004); add('Lamp_Wall', both(wall(back, -.003, -.075)), M['housing']); add('Lamp_Back', panel(loops=[L], gap=.006, step=.012, hem=0, off=-.072, **kw), M['housing'])
    guide = [(2150, 1090, 24), (2175, 1125, 27), (2200, 1160, 28), (2226, 1196, 28), (2252, 1221, 27), (2290, 1231, 25), (2350, 1236, 25), (2450, 1245, 25), (2550, 1255, 25), (2645, 1263, 22)]
    add('Light_Guide', strip(guide, .012, -.013, r=.004, k=1.5), M['guide'], 50); add('Light_Guide_Rim', [strip([(x + dx, y + dy, 3.5) for x, y, w in guide], .004, -.0085, r=.0008, k=1.5) for dx, dy in ((-9, 9), (9, -9))], M['frost'], 50); add('Light_Guide_Seat', strip([(x, y, w + 12) for x, y, w in guide], .010, -.022, k=1.5), M['gloss'])
    add('Lamp_Brow', strip([(2138, 1076, 10), (2180, 1075, 20), (2250, 1078, 28), (2400, 1099, 38), (2550, 1120, 37), (2700, 1140, 33), (2786, 1150, 30)], .007, -.011, tilt=.30, r=.002, wide=.92, k=3.), M['brow'])
    projector(M, 'Projector_Outer', (2311, 1158), -.040, .054, .053, M['lens_dark'], .30); projector(M, 'Projector_Inner', (2590, 1193), -.036, .074, .058, M['frost'], .30, ((-1, .024),))
    add('Lamp_Brow_Line', strip([(2150, 1090, 7), (2250, 1096, 8), (2400, 1121, 8), (2550, 1143, 8), (2700, 1161, 8), (2782, 1170, 7)], .010, -.018, r=.001, k=3.), M['chrome'])
    fins = [strip([(2385, y0, 5), (2440, y0 + 9, 5), (2512, y0 + 20, 5)], .030, -.042, r=.0008) for y0 in (1142, 1160, 1178, 1196)]; add('Lamp_Fins', fins, M['housing'])
    ribs = [strip([(x, 1252 + (x - 2290) * .075, 5), (x + 9, 1286 + (x - 2290) * .055, 5)], .010, -.018, r=.0006) for x in range(2285, 2585, 13)]; add('Lamp_Ribs', ribs, M['dark'])
    side = [strip([(2072 + 17 * i, 1078 + 9 * i, 6), (2105 + 17 * i, 1140 + 12 * i, 6), (2140 + 15 * i, 1200 + 9 * i, 6)], .012, -.030, r=.0008) for i in range(5)]; add('Lamp_Side_Ribs', side, M['dark']); add('Lamp_Turn', strip([(2092, 1084, 44), (2128, 1140, 62), (2168, 1204, 50)], .006, -.040, r=.002), M['turn'])
    add('Guide_Ends', [strip([(2137, 1090, 10), (2152, 1096, 22), (2170, 1101, 16)], .012, -.0115, r=.002), strip([(2600, 1262, 10), (2632, 1262, 20), (2662, 1259, 8)], .012, -.0115, r=.002)], M['reflector'])
    tip = [strip(q, .010, -.022, r=.001) for q in ([(2664, 1236, 9), (2680, 1196, 9), (2692, 1166, 9), (2722, 1163, 9)], [(2690, 1243, 9), (2712, 1240, 9), (2726, 1206, 9)], [(2726, 1236, 7), (2770, 1218, 7), (2806, 1207, 7), (2794, 1184, 7), (2780, 1168, 7)], [(2735, 1200, 8), (2762, 1188, 8), (2775, 1178, 8)])]; add('Lamp_Tip', tip, M['smoke'])
