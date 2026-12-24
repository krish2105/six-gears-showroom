"""Door handles, mirrors, aerial, mud flaps, bright strips and reflectors on the bumper, parking sensors, rear plate, plain badge."""
from kit import *
from cuts import *
import back
from back import strip2, L


def handle(M, i, a, b):
    """A bright bar standing off the door, ends turned in, with a small cover piece over the lock at its rear end."""
    n_ = 260; a, b = np.array(a), np.array(b); t = np.linspace(0, 1, n_); X = a + (b - a) * t[:, None]; q = K.uv(X); q[:, 0] = np.interp(t, [0, 1], q[[0, -1], 0]); S = K.P(q[:, 0], q[:, 1]); n = unit(K.N(q[:, 0] * 0 - .03, q[:, 1]) + [0, 0, .06]); e = np.clip(1 - np.abs(2 * t - 1) ** 4.5, 0, 1); lift = -.004 + .030 * e ** .75; P = S + n * lift[:, None]
    prof = rbox(.045, .022, .0085, 6); prof = prof + np.c_[np.zeros(len(prof)), -(np.abs(prof[:, 0]) / .0225) ** 2 * .0035]; end = np.clip(np.minimum(t, 1 - t) / .075, 0, 1); w = np.sqrt(np.clip(1 - (1 - end) ** 2, .02, 1)) * (.74 + .26 * np.sin(np.pi * np.clip(t, 0, 1)) ** .7); sc = np.stack([w, .6 + .4 * w], -1); k = int(.265 * n_)
    add(f'Handle_{i}', both(sweep(P[k + 1:], n[k + 1:], prof, False, scale=sc[k + 1:])), M['chrome'], 50); add(f'Handle_End_{i}', both(sweep(P[:k], n[:k], prof, False, scale=sc[:k])), M['chrome'], 50)


def mirror(M):
    y0, wy = -.785, .172; f = lambda u, a, b: np.interp(u, a, b); from numpy import interp
    def smooth(u, xs, ys): c = np.linspace(-.12, .12, 9); g = np.exp(-(c / .07) ** 2); g /= g.sum(); return sum(gi * np.interp(np.clip(u + ci, 0, 1), xs, ys) for gi, ci in zip(g, c))
    def P(u, v):
        """u: door side to outer tip. v: 0..1 top, 1..2 front band, 2..3 underside, all starting and ending at the glass edge."""
        u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); sh = u.shape; u, v = u.ravel(), v.ravel(); zt = smooth(u, [0, .15, .38, .7, 1], [1.137, 1.146, 1.152, 1.136, 1.106]); D = smooth(u, [0, .15, .5, .8, 1], [.150, .166, .152, .112, .055]); zc = smooth(u, [0, 1], [1.090, 1.098]); zn = smooth(u, [0, .5, 1], [1.030, 1.046, 1.070]); zb = smooth(u, [0, .5, .85, 1], [.991, .996, 1.018, 1.045]); xr = -.748 - .016 * u
        e = np.sqrt(np.clip(1 - np.clip((u - .80) / .20, 0, 1) ** 2.2, 0, 1)); ei = np.sqrt(np.clip(1 - np.clip((.07 - u) / .07, 0, 1) ** 2.2, 0, 1)) * .25 + .75; k = e * ei; mid = zc - .006; D = D * (.18 + .82 * k); zt, zn, zb = [mid + (q - mid) * (.12 + .88 * k) for q in (zt, zn, zb)]; zc2 = mid + (zc - mid) * k
        t = np.clip(v, 0, 1); a = 1 - t; x1 = a * a * 0 + 2 * a * t * .62 * D + t * t * D; z1 = a * a * zt + 2 * a * t * (zt + .010 * k) + t * t * zc2
        t = np.clip(v - 1, 0, 1); x2 = D * (1 - .02 * t - .05 * t * t); z2 = zc2 + (zn - zc2) * t
        t = np.clip(v - 2, 0, 1); a = 1 - t; x3 = a * a * D * .93 + 2 * a * t * D * .80 + 0; z3 = a * a * zn + 2 * a * t * (zb + .004) + t * t * zb
        x, z = np.where(v < 1, x1, np.where(v < 2, x2, x3)), np.where(v < 1, z1, np.where(v < 2, z2, z3)); yy = y0 - wy * (u - .0) ; return np.stack([xr + x, yy, z], -1).reshape(sh + (3,))
    def N(u, v, h=.004):
        n = np.cross(P(np.clip(np.asarray(u) + h, 0, 1), v) - P(np.clip(np.asarray(u) - h, 0, 1), v), P(u, np.clip(np.asarray(v) + h, 0, 3)) - P(u, np.clip(np.asarray(v) - h, 0, 3))); n = n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12); o = P(u, v) - np.array([-.70, -.86, 1.07]); return n * np.sign((n * o).sum(-1, keepdims=True))
    nu = int(70 / DRAFT); uu = 1 - np.linspace(1, 0, nu) ** 1.6
    def shell(name, v0, v1, mat, off=0., nv=26, u0=0., u1=1.):
        U_, V_ = np.meshgrid(u0 + (u1 - u0) * uu, np.linspace(v0, v1, nv), indexing='ij'); X = P(U_, V_); X = X + N(U_, V_) * off if off else X; X = X.reshape(-1, 3); F = [(i * nv + j, i * nv + j + 1, (i + 1) * nv + j + 1, (i + 1) * nv + j) for i in range(nu - 1) for j in range(nv - 1)]
        F = [f if np.dot(np.cross(X[f[1]] - X[f[0]], X[f[2]] - X[f[0]]), X[f[0]] - np.array([-.70, -.86, 1.07])) > 0 else f[::-1] for f in F]; add(name, both(Mesh(X, F)), mat, 40)
    shell('Mirror_Cap', 0., .985, M['paint']); shell('Mirror_Band', .985, 1.96, M['paint'], nv=14); shell('Mirror_Low', 1.99, 3., M['satin'], -.0015); shell('Mirror_Lamp', 1.62, 1.98, M['turn'], .0006, 8, .42, .93)
    rim = np.concatenate([P(uu, 0 * uu), P(uu[::-1], 0 * uu + 3)]); c = rim.mean(0); m = len(rim); lip = rim * .0 + c + (rim - c) * .965 + [-.004, 0, 0]; inn = c + (rim - c) * .93 + [.006, 0, 0]; V = np.concatenate([rim, lip, inn]); add('Mirror_Rim', both(outward(Mesh(V, [(k * m + i, k * m + (i + 1) % m, (k + 1) * m + (i + 1) % m, (k + 1) * m + i) for k in (0, 1) for i in range(m)]))), M['satin'], 50)
    add('Mirror_Glass', both(Mesh(np.vstack([inn, inn.mean(0)]), [(i, (i + 1) % m, m) for i in range(m)])), M['mirror_glass'], 80)
    # inner end, neck and foot
    end = P(np.zeros(60), np.linspace(0, 3, 60)); add('Mirror_End', both(Mesh(np.vstack([end, end.mean(0) + [0, .010, 0]]), [(i, i + 1, 60) for i in range(59)] + [(59, 0, 60)])), M['satin'], 60)
    p = np.array([[-.700, -.83, 1.006], [-.690, -.80, 1.004], [-.655, -.772, 1.004], [-.60, -.760, 1.005], [-.52, -.754, 1.006], [-.455, -.748, 1.006]]); t = np.linspace(0, 1, 40); s = np.linspace(0, 1, len(p)); q = np.stack([np.interp(t, s, p[:, i]) for i in range(3)], -1); g = np.exp(-.5 * ((t[:, None] - t[None]) / .07) ** 2); q = (g @ q) / g.sum(1, keepdims=True); w = np.interp(t, [0, .3, .8, 1], [1, 1, .72, .25]); add('Mirror_Foot', both(sweep(q, np.tile([0, -.25, 1.], (40, 1)), rbox(.060, .030, .010, 4), False, scale=np.stack([w, w], -1))), M['satin'], 50)


def build(M):
    handle(M, 1, [-1.497, -.848, .890], [-1.281, -.849, .876]); handle(M, 2, [-2.462, -.822, .942], [-2.250, -.827, .933]); mirror(M)
    # ---- aerial on the roof
    x0, x1 = -2.285, -2.49; n, m = 40, 24; s = np.linspace(0, 1, n); a = np.linspace(-np.pi / 2, np.pi / 2, m); X = []
    for si in s:
        x = x0 + (x1 - x0) * si; zr = float(K.P(np.array([K.UC]), r_at(np.array([x])))[0, 2]); hgt = .064 * np.clip(si / .80, 0, 1) ** .72 * np.sqrt(np.clip(1 - max(0, (si - .80) / .20) ** 2, 0, 1)) + .001; wid = .034 * np.sin(np.pi * np.clip(si * .86 + .10, 0, 1)) ** .7; X.append(np.stack([np.full(m, x) - .012 * (si > .8) * 0, wid * np.sin(a) * (1 - .55 * np.cos(a) ** 2), zr - .003 + hgt * np.cos(a) ** .8], -1))
    X = np.concatenate(X); F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; add('Aerial', outward(Mesh(X, F)), M['gloss'], 50)
    # ---- bright strip along the lower bumper, hooked round the reflectors: one flat piece whose outline comes from the photo
    skb = dict(P=A.P, N=A.N); up = back.hitD('D2', [(395, 368), (500, 388), (590, 402)]); low_ = back.hitD('D2', [(395, 379), (500, 399), (590, 415)])
    top = np.vstack([up, back.hitD('D8', [(60, 224), (120, 262), (180, 296), (230, 312), (330, 332), (430, 343), (600, 349), (700, 349), (770, 345), (800, 337)])]); inner = back.hitD('D8', [(796, 322), (780, 290), (752, 258), (715, 232), (670, 219), (560, 211), (440, 204), (320, 194), (212, 187)]); outer = back.hitD('D8', [(204, 176), (212, 167), (330, 171), (440, 176), (560, 180), (690, 184), (760, 196), (820, 224), (870, 268), (901, 312), (904, 332), (885, 350), (840, 364), (780, 373), (700, 379), (600, 381), (430, 378), (330, 372), (230, 358), (160, 326), (90, 283), (30, 247)])
    zc = float(top[0, 1]); zl = float(low_[0, 1]); loop = np.vstack([[[RMAX, zc]], top, inner, outer, low_[::-1], [[RMAX, zl]]]); loop = loop[np.r_[True, np.linalg.norm(np.diff(loop, axis=0), axis=1) > 1e-4]]
    add('Rear_Strip', panel(loops=[even(fillet(loop, .003, 4), .003)], gap=0., step=.006, edge=.0025, off=.0075, hem=.014, r=.0042, centre=RMAX, **skb), M['chrome'], 60)
    q = back.hitD('D8', [(300, 212), (440, 212), (600, 218), (690, 232), (735, 264), (772, 322), (640, 328), (520, 325), (440, 306), (350, 252)]); add('Rear_Reflector', panel(loops=[even(fillet(q, .006, 4), .004)], gap=0, step=.008, off=-.0015, hem=.008, r=.002, **skb), M['reflector_red'])
    # ---- two parking sensors where the photo shows them
    for i, uv in enumerate(((1189, 1643), (501, 1567))):
        r, z = A.hit([uv])[0] if i == 0 else (None, None)
        if i: o, D = ray('D', [uv]); o = o * [1, -1, 1]; D = D * [1, -1, 1]; h = land(A.P, np.stack(np.meshgrid(np.linspace(RMAX - .6, RMAX, 30), np.linspace(.45, .65, 12)), -1).reshape(-1, 2), 'D', [uv], star=False); r, z = (h[0] if len(h) else (RMAX - .3, .56))
        c = A.P(np.array([r]), np.array([z]))[0]; R = frame(A.N(np.array([r]), np.array([z]))[0]); t = np.linspace(0, 2 * np.pi, 40, endpoint=False); disc = lambda rad, h: np.c_[np.cos(t) * rad, np.sin(t) * rad, np.full(40, h)]; V = np.vstack([[[0, 0, .0012]], disc(.0085, .0010), disc(.0092, -.001)]); F = [(0, 1 + k, 1 + (k + 1) % 40) for k in range(40)] + [(1 + k, 41 + k, 41 + (k + 1) % 40, 1 + (k + 1) % 40) for k in range(40)]
        add(f'Sensor_{i}', place(Mesh(V, F), c, R), M['paint'], 40); V = np.vstack([disc(.0092, .0002), disc(.0108, .0002)]); add(f'Sensor_Ring_{i}', place(Mesh(V, [(k, 40 + k, 40 + (k + 1) % 40, (k + 1) % 40) for k in range(40)]), c, R), M['gap'], 40)
    # ---- number plate, plain badge, camera
    px_, pz_, tilt = S['plate2']; R = frame((-1., 0, np.tan(tilt))); at_ = np.array([px_, 0, pz_]); add('Rear_Plate', place(box((.500, .120, .004), [0, 0, 0], np.eye(3), .004), at_, R), M['plate']); add('Rear_Plate_Frame', place(box((.512, .131, .006), [0, 0, -.004], np.eye(3), .005), at_, R), M['satin'])
    zc = .986; xc = float(L.P(np.array([0.]), np.array([zc - float(back.ZLIP(0))]))[0, 0]); nb = L.N(np.array([0.]), np.array([zc - float(back.ZLIP(0))]))[0]; R = frame(nb); c = np.array([xc, 0, zc]) + nb * .001; t = np.linspace(0, 2 * np.pi, 97)[:-1]; ring_ = lambda r, z: np.c_[np.cos(t) * r, np.sin(t) * r, np.full(96, z)]; up = np.tile([0, 0, 1.], (96, 1)); k = .0445
    dome = [np.array([[0, 0, .0085]])] + [ring_(r, .0085 - .0040 * (r / k) ** 2) for r in np.linspace(.004, k, 14)]; F = [(0, 1 + i, 1 + (i + 1) % 96) for i in range(96)] + [(1 + j * 96 + i, 1 + (j + 1) * 96 + i, 1 + (j + 1) * 96 + (i + 1) % 96, 1 + j * 96 + (i + 1) % 96) for j in range(13) for i in range(96)]
    add('Rear_Badge', place(Mesh(np.concatenate(dome), F), c, R), M['gloss'], 60); add('Rear_Badge_Ring', place(sweep(ring_(k + .0012, .0035), up, rbox(.0060, .011, .0025, 4), closed=True), c, R), M['chrome'], 60); add('Rear_Badge_Inner', place(sweep(ring_(k * .70, .0068), up, rbox(.0016, .0024, .0006, 3), closed=True), c, R), M['chrome'], 60)
    # ---- the name and the engine letters low on the lid: our own plain strokes
    LETTERS = dict(V=(.92, [[(0, 1), (.46, 0), (.92, 1)]]), I=(0., [[(0, 0), (0, 1)]]), R=(.80, [[(0, 0), (0, 1), (.62, 1), (.80, .86), (.80, .58), (.62, .44), (.02, .44)], [(.42, .44), (.80, 0)]]), T=(.86, [[(0, 1), (.86, 1)], [(.43, 0), (.43, 1)]]), U=(.80, [[(0, 1), (0, .22), (.20, 0), (.60, 0), (.80, .22), (.80, 1)]]), S=(.78, [[(.76, .84), (.60, 1), (.18, 1), (0, .86), (0, .64), (.18, .52), (.60, .48), (.78, .36), (.78, .14), (.60, 0), (.18, 0), (.01, .16)]]))
    def write(word, y0, z0, size, gap, w):
        total = sum(LETTERS[c][0] for c in word) + gap * (len(word) - 1); x = -total / 2; out = []
        for c in word:
            for q in LETTERS[c][1]:
                q = np.array(q, float) * size; q = resample(q, .0010); f = np.arange(len(q)); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(1.6, np.minimum(f, f[::-1])[:, None] / 2.5), 1e-4)) ** 2) if c != 'V' else np.eye(len(q)); q = (g @ q) / g.sum(1, keepdims=True)
                y, z = y0 - x * size - q[:, 0], z0 + q[:, 1] - size / 2; h, d = L.marks(y); t = z - back.ZOV(y) - h - d; n = L.N(y, t); out.append(bar(L.P(y, t) + n * .0008, n, w, .0034, .0008, k=2))
            x += LETTERS[c][0] + gap
        return out
    from meshops import resample
    add('Rear_Letters', write('VIRTUS', 0., .7000, .0235, .98, .0036) + write('TSI', -.415, .6990, .0225, .34, .0044), M['chrome'], 40)
    add('Boot_Handle', box((.026, .058, .016), [float(back.FACE(.914, 0.)) + .022, 0, .906], np.eye(3), .005), M['satin'])
    # ---- mud flaps
    for n_, x, z0, z1, ya, yb, lean in (('Rear', -3.052, .158, .455, -.822, -.648, .05), ('Front', -.392, .172, .335, -.798, -.662, .03)):          # moulded flaps: round lower corners, a stiffening rib, a slight curve
        q = np.array([[ya, z1], [ya, z0], [yb, z0], [yb, z1]]); q = fillet(q, .024, 6); g_ = lambda v, d: np.stack([x - lean * (z1 - v[:, 1]) / (z1 - z0) - d + .10 * (v[:, 0] - (ya + yb) / 2) ** 2, v[:, 0], v[:, 1]], -1); r_ = inset(even(q, .006), .010); o_ = even(q, .006); n1, n2 = len(o_), len(r_)
        fan = lambda k, n, c: [(k + i, k + (i + 1) % n, c) for i in range(n)]; P = np.concatenate([g_(o_, 0.), g_(o_, .006), g_(o_.mean(0)[None], 0.), g_(o_.mean(0)[None], .006)]); M_ = Mesh(P, [(i, (i + 1) % n1, n1 + (i + 1) % n1, n1 + i) for i in range(n1)] + fan(0, n1, 2 * n1) + [f[::-1] for f in fan(n1, n1, 2 * n1 + 1)]); add(f'Mud_Flap_{n_}', both(outward(M_)), M['seal'], 30)
