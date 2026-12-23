"""16-inch wheel read from the photo, 205/55 tyre, brake. Local axes: x towards the front of the car, y up, z out of the car."""
from kit import *
from skin import PT

STEER = math.radians(12.8); PIVOT = .10; HUB = PT['hub_f'] + np.array([-PIVOT * math.sin(STEER), PIVOT * (1 - math.cos(STEER)), 0]); HUB2 = PT['hub_r']; TYRE_Z = -.077
WIDE = [(.0278, .0319), (.0685, .0264), (.1058, .0229), (.151, .018), (.2195, .0142)], [(.0199, .0222), (.068, .0118), (.1056, .0056), (.1509, -.0056), (.190, -.0194)]
THIN = [(.0604, .0021), (.0717, .0), (.0909, -.0278), (.1223, -.066), (.1535, -.0972), (.1800, -.1255)], [(.0618, -.0056), (.0839, -.0417), (.1157, -.0833), (.1436, -.1181), (.1660, -.1435)]
RING = [(3.7, .1945), (-3, .1935), (-7.1, .1957), (-13.9, .2027), (-23.5, .2090), (-33.7, .2126), (-40.5, .2165), (-52, .2176), (-68.3, .2170)]


def curve(p, n=26):
    p = np.asarray(p, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); f = np.linspace(0, t[-1], n); q = np.stack([np.interp(f, t, p[:, i]) for i in (0, 1)], -1); w = t[-1] * .07; s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(w, s[:, None] / 2.5), 1e-6)) ** 2); return (g @ q) / g.sum(1, keepdims=True)


def turn(p, a): c, s = math.cos(a), math.sin(a); return np.asarray(p) @ np.array([[c, s], [-s, c]])


def tyre():
    k = DRAFT; seg = int(1500 / k); prof = []                                        # half profile: (across, radius)
    side = np.array([(-.074, .2105), (-.080, .2165), (-.087, .2215), (-.094, .2330), (-.0995, .2480), (-.1022, .2640), (-.1010, .2790), (-.0975, .2925), (-.0925, .3020), (-.0860, .3080)]); t = np.linspace(0, 1, int(46 / k)); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(side, axis=0), axis=1))]); s /= s[-1]
    sd = np.stack([np.interp(t, s, side[:, i]) for i in (0, 1)], -1); sd = curve(side, int(46 / k)); w = np.linspace(-.0855, .0855, int(116 / k)); tr = np.c_[w, .316 - .0062 * (np.abs(w) / .0855) ** 2.6 - .0018 * (np.abs(w) / .0855) ** 12]; prof = np.vstack([sd, tr, sd[::-1] * [-1, 1]]); a = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    W, A = np.meshgrid(prof[:, 0], a); Rr = np.tile(prof[:, 1], (seg, 1)); ii = np.zeros(len(prof), bool); ii[len(sd):len(sd) + len(tr)] = True
    def slot(x, c, half, e=.0011): return np.clip((half + e - np.abs(x - c)) / e, 0, 1)
    d = np.zeros_like(W)
    for c, h in ((-.050, .0042), (-.0175, .0050), (.0175, .0050), (.050, .0042)): d = np.maximum(d, slot(W, c, h))
    arc = A * .316
    for n, lo, hi, sl, h in ((76, .055, .0855, .25, .0013), (76, -.0855, -.055, .25, .0013), (76, .0235, .044, .5, .0009), (76, -.044, -.0235, .5, .0009)):
        p = 2 * np.pi * .316 / n; u = (arc + sl * W + (p / 2 if lo < 0 else 0)) % p; d = np.maximum(d, .75 * slot(u, p / 2, h) * ((W > lo) & (W < hi)))
    Rr = Rr - .0065 * d * ii[None]; shoulder = ((np.abs(W) > .086) & (Rr > .292)); u = arc % (2 * np.pi * .316 / 152); Rr = Rr - .0012 * slot(u, .0065, .0014) * shoulder
    X, Y = np.cos(A) * Rr, np.sin(A) * Rr; low = Y < -.3075; press = np.clip((-Y - .285) / .0225, 0, 1); W2 = W * (1 + .045 * press * (np.abs(W) > .07)); Y = np.where(low, -.3075 - (Y + .3075) * .02, Y)
    n = len(prof); i, j = np.meshgrid(np.arange(seg), np.arange(n - 1), indexing='ij'); i2 = (i + 1) % seg; F = np.stack([i * n + j, i * n + j + 1, i2 * n + j + 1, i2 * n + j], -1).reshape(-1, 4)[:, ::-1]
    return Mesh(np.stack([X, Y, W2 + TYRE_Z], -1).reshape(-1, 3), F.tolist())


def words(text, r, size, a0, R, at, M):
    """Raised size markings bent round the sidewall."""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = text; cu.size = size; cu.extrude = .0006; cu.resolution_u = 3; cu.align_x = 'CENTER'; cu.space_character = 1.25; o = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    P = np.array([v.co[:] for v in me.vertices]); a = a0 - P[:, 0] / r; rr = r + P[:, 1]; bulge = np.interp(rr, [.233, .248, .264, .279, .2925], [.094, .0995, .1022, .1010, .0975]); Q = np.stack([np.cos(a) * rr, np.sin(a) * rr, TYRE_Z + bulge + P[:, 2] + .0001], -1); return Mesh(Q, [tuple(p.vertices) for p in me.polygons])


SPIN = (lambda a: np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1.]]))(math.radians(-24.))


def build(M):
    R = np.stack([[math.cos(STEER), -math.sin(STEER), 0], [0, 0, 1.], np.cross([math.cos(STEER), -math.sin(STEER), 0], [0, 0, 1.])], 1); R2 = np.stack([[1., 0, 0], [0, 0, 1.], [0, -1., 0]], 1); g = lambda m: join([both(place(m, HUB, R)), both(place(Mesh((np.asarray(m.P) @ SPIN.T), m.F), HUB2, R2))])
    polys = []; ra = np.array(RING)
    for k in range(5):
        q = k * 2 * np.pi / 5
        up, dn = curve(WIDE[0]), curve(WIDE[1]); polys.append(turn(np.vstack([up, dn[::-1]]), q)); up, dn = curve(THIN[0]), curve(THIN[1]); polys.append(turn(np.vstack([up, dn[::-1]]), q))
        a = np.radians(np.linspace(4.2, -68.8, 60)); ri = np.interp(-np.degrees(a), -ra[:, 0], ra[:, 1]); ri = np.convolve(np.pad(ri, 3, 'edge'), np.ones(7) / 7, 'valid'); polys.append(turn(np.vstack([np.c_[np.cos(a), np.sin(a)] * .2200, (np.c_[np.cos(a), np.sin(a)] * ri[:, None])[::-1]]), q))
    top = lambda p: -.0075 + .0145 * np.clip(np.hypot(p[:, 0], p[:, 1]) / .205, 0, 1.06) ** 1.7
    T, W = plate(polys, .006 * DRAFT, top, lambda p: np.interp(np.hypot(p[:, 0], p[:, 1]), [.03, .08, .19, .22], [-.036, -.050, -.046, -.004]), edge=.0028 * min(DRAFT, 1.5), flare=.0022)
    add('Wheel_Face', g(T), M['silver'], 40); add('Wheel_Blade_Sides', g(W), M['black_metal'], 50)
    lathe = lambda pr, seg=int(180 / min(DRAFT, 1.5)): Mesh((lambda q: np.stack([q.P[:, 0], q.P[:, 2], q.P[:, 1]], -1))(revolve(pr, seg)), revolve(pr, seg).F)
    add('Wheel_Lip', g(lathe([(.2198, .0066), (.2212, .0072), (.2222, .0060), (.2222, -.002), (.2185, -.010)])), M['silver'], 60)
    add('Wheel_Barrel', g(lathe([(.2198, .0040), (.2140, -.008), (.2060, -.022), (.1990, -.040), (.1930, -.070), (.1905, -.120), (.1960, -.160), (.2110, -.166), (.2130, -.170)])), M['black_metal'], 50)
    add('Wheel_Dish', g(lathe([(.0001, -.010), (.034, -.010), (.040, -.014), (.056, -.022), (.070, -.034), (.078, -.050)])), M['black_metal'], 50)
    add('Wheel_Cap', g(lathe([(.0001, .0010), (.012, .0008), (.0235, -.0004), (.0255, -.0014)], 72)), M['gloss'], 60); add('Wheel_Cap_Ring', g(lathe([(.0250, -.0016), (.0262, .0002), (.0282, .0002), (.0296, -.0016), (.0300, -.020)], 72)), M['silver'], 40)
    hexa = lambda r: np.c_[np.cos(np.arange(6) * np.pi / 3), np.sin(np.arange(6) * np.pi / 3)] * r
    add('Wheel_Bolts', [g(Mesh(np.concatenate([np.c_[hexa(.0095) + c, np.full(6, z)] for z in (-.030, -.012)]), [tuple(range(6, 12))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)])) for c in [turn([[.050, 0]], q * 2 * np.pi / 5 + .42)[0] for q in range(5)]], M['bolt'], 20)
    ty = tyre(); add('Tyre', join([both(place(ty, HUB, R)), both(place(ty, HUB2, R2))]), M['rubber'], 38); add('Tyre_Marks', [g(words('205/55 R16  91V', .2605, .0155, a, R, HUB, M)) for a in (math.radians(140), math.radians(-40))] + [g(words('TUBELESS   RADIAL', .2610, .0095, math.radians(50), R, HUB, M)), g(words('TREADWEAR 300   TRACTION A', .2610, .0065, math.radians(-130), R, HUB, M))], M['rubber'], 30)
    a = np.linspace(0, 2 * np.pi, 240, endpoint=False)
    add('Brake_Disc', g(lathe([(.072, -.058), (.074, -.074), (.0755, -.076), (.1370, -.076), (.1380, -.077), (.1380, -.0835), (.1330, -.0835), (.1330, -.0905), (.1380, -.0905), (.1380, -.097), (.072, -.097)])), M['disc'], 30); add('Brake_Hat', g(lathe([(.0001, -.050), (.066, -.050), (.072, -.056)])), M['cast'], 40)
    b = np.linspace(math.radians(118), math.radians(182), 26); o = np.vstack([np.c_[np.cos(b), np.sin(b)] * .156, (np.c_[np.cos(b), np.sin(b)] * .094)[::-1]]); o = fillet(o[np.r_[0:26:3, 25, 26:52:3, 51]], .008, 4); T2, W2 = plate([o], .010, lambda p: np.full(len(p), -.046), lambda p: np.full(len(p), -.125), bevel=.004); add('Caliper', [g(T2), g(W2)], M['cast'], 40)


