"""Front seats and rear bench: cushions with real seams, piping, stitching, belts and buckles.
Materials: Seat_Outer (smooth), Seat_Centre and Seat_Side (perforated). The earlier car and the facelift differ only in their colours."""
from kit import *
from soft import *

HALF = np.array([1, -1.])
def sym(q): q = np.asarray(q, float); return np.vstack([q, (q * HALF)[::-1]])


# ---------------------------------------------------------------- front seat
CUSH_C = fillet(sym([[-.02, .150], [.415, .142]]), [0, .055, .055, 0], 16)                      # centre panel seen from above: x forwards from the back of the seat, y across
CUSH_P = spline([[-.02, .214], [.12, .216], [.26, .206], [.365, .176], [.418, .120]], 40)       # piping between the soft centre and the outside
BACK_C = fillet(sym([[-.02, .150], [.505, .146]]), [0, .060, .060, 0], 16)                       # the same on the backrest: z up along it, y across
BACK_P = spline([[-.02, .206], [.16, .214], [.30, .208], [.40, .184], [.470, .146]], 40)


def cushion(M, y0, name):
    g = Grid((-.07, -.30, -.17), (.56, .30, .12), .0034, at=(-1.480, y0, .575)); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y)
    plan = g.poly('xy', sym([[-.05, .235], [.10, .262], [.40, .250], [.505, .205]]), [0.02, .10, .10, .09, .09, .10, .10, .02], 8)
    c = g.poly('xy', CUSH_C); p = dist(CUSH_P, x, ay); out = g.poly('xy', np.vstack([CUSH_P, (CUSH_P * HALF)[::-1]]))
    top = .012 + .040 * step(.0, .5, x) - .030 * bell(x - .06, .10) + .050 * step(.150, .232, ay) * (1 - .55 * step(.18, .46, x)); top = top - .030 * step(.40, .52, x) ** 2
    seams = [.135, .285]                                                                      # across the centre panel
    puff = .0075 * (1 - bell(np.minimum(np.abs(c), .04), .018)) * (c < 0) + .005 * (1 - bell(np.minimum(p, .04), .016)) * (out < 0) * (c > 0); top = top + puff
    for s in seams: top = top - .0068 * bell(x - s - .010 * (ay / .15) ** 2, .0050) * (c < 0)
    top = top - .0070 * bell(c, .0042) * (x > -.03) - .0050 * bell(p, .0040)
    low = -.120 + .035 * step(.30, .5, x); d = cut(plan, z - top, .042); d = cut(d, low - z, .03)
    side = np.abs(z - (top - .052)); d = d + .0045 * bell(side, .0034) * (plan > -.045)       # seam round the outside edge
    o_ = np.vstack([CUSH_P, (CUSH_P * HALF)[::-1]]); f1, f2 = lambda q: sdf2(CUSH_C, q[:, 0], q[:, 1]), lambda q: sdf2(o_, q[:, 0], q[:, 1]); m = g.mesh(d).snap(f2, f1); L, C = m.L, m.C; up = m.n[m.F].mean(1)[:, 2] > .35; cc, co = f1(C), f2(C); w = np.where(up & (cc < 0), 1, np.where(up & (co < 0), 2, 0)); put(name, m, [M['seat_outer'], M['seat_centre'], M['seat_side']], w, L[:, :2])
    pipe(M, name + '_Piping', g, d, [CUSH_P, CUSH_P * HALF], 'xy'); stitch(M, name + '_Stitch', g, d, [offset(resample(CUSH_C, .012), .0085)], 'xy')


def float_top(g, d, q):
    """Highest point of the solid above each plan point (local coordinates, last axis)."""
    q = np.atleast_2d(q); D = g.full(d); i = np.clip(((q[:, 0] - g.lo[0]) / g.h).round().astype(int), 0, D.shape[0] - 1); j = np.clip(((q[:, 1] - g.lo[1]) / g.h).round().astype(int), 0, D.shape[1] - 1); col = D[i, j]; k = col.shape[1] - 1 - np.argmax(col[:, ::-1] <= 0, 1); a, b = col[np.arange(len(q)), k], col[np.arange(len(q)), np.minimum(k + 1, col.shape[1] - 1)]; return g.lo[2] + g.h * (k + a / np.minimum(a - b, -1e-9) * 1.)


def front_face(g, d, q):
    """The same along the first axis: q holds (z, y)."""
    q = np.atleast_2d(q); D = g.full(d); i = np.clip(((q[:, 0] - g.lo[2]) / g.h).round().astype(int), 0, D.shape[2] - 1); j = np.clip(((q[:, 1] - g.lo[1]) / g.h).round().astype(int), 0, D.shape[1] - 1); col = D[:, j, i].T; k = col.shape[1] - 1 - np.argmax(col[:, ::-1] <= 0, 1); a, b = col[np.arange(len(q)), k], col[np.arange(len(q)), np.minimum(k + 1, col.shape[1] - 1)]; return g.lo[0] + g.h * (k + a / np.minimum(a - b, -1e-9))


def smooth1(v, k=4): w = np.exp(-.5 * (np.arange(-3 * k, 3 * k + 1) / k) ** 2); w /= w.sum(); return np.convolve(np.pad(v, 3 * k, mode='edge'), w, 'valid')
def offset(q, d): q = np.asarray(q, float); t = unit(np.gradient(q, axis=0)); return q + np.stack([-t[:, 1], t[:, 0]], -1) * d


def on_top(g, d, q, plane, lift):
    q = resample(np.asarray(q, float), .004)
    if plane == 'xy': h = smooth1(float_top(g, d, q)); L = np.c_[q, h + lift]
    else: h = smooth1(front_face(g, d, q)); L = np.c_[h + lift, q[:, 1], q[:, 0]]
    return L


def pipe(M, name, g, d, lines, plane, r=.0024, mat='piping'):
    ms = []
    for q in lines:
        L = on_top(g, d, q, plane, .0012); n = np.tile([0, 0, 1.] if plane == 'xy' else [1., 0, 0], (len(L), 1)); a = np.linspace(0, 2 * np.pi, 8, endpoint=False); ms.append(sweep(L, n, np.stack([np.cos(a), np.sin(a)], -1) * r))
    m = join(ms); add(name, Mesh(m.P @ g.R.T + g.at, m.F), M[mat], 60)


def stitch(M, name, g, d, lines, plane, pitch=.0062, dash=.0040, r=.00062):
    P, F = [], []; box = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * r
    for q in lines:
        L = resample(on_top(g, d, q, plane, .0002), .0010); T_ = unit(np.gradient(L, axis=0)); up = np.array([0, 0, 1.]) if plane == 'xy' else np.array([1., 0, 0]); k = int(pitch / .001); n = int(dash / .001)
        for i in range(2, len(L) - n - 2, k):
            a, b = L[i], L[i + n]; t = unit(b - a); s = unit(np.cross(t, up)); u = np.cross(s, t); o = len(P)
            for f, c in ((0, a - u * r * 1.2), (.3, a * .7 + b * .3 + u * r * .5), (.7, a * .3 + b * .7 + u * r * .5), (1, b - u * r * 1.2)): P += [c + s * x + u * y for x, y in box]
            for j in range(3): F += [(o + j * 4 + e, o + j * 4 + (e + 1) % 4, o + j * 4 + 4 + (e + 1) % 4, o + j * 4 + 4 + e) for e in range(4)]
    P = np.array(P); add(name, Mesh(P @ g.R.T + g.at, F), M['stitch'], 80)


LEAN = 21.
def backrest(M, y0, name):
    g = Grid((-.13, -.31, -.05), (.14, .31, .70), .0036, at=(-1.485, y0, .580), R=tilt(LEAN)); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y)
    plan = g.poly('zy', sym([[-.04, .225], [.10, .262], [.38, .264], [.56, .222], [.660, .150]]), [.03, .12, .16, .10, .06, .06, .10, .16, .12, .03], 8)
    c = g.poly('zy', BACK_C); p = dist(BACK_P, z, ay); outl = np.vstack([BACK_P, (BACK_P * HALF)[::-1]]); out = g.poly('zy', outl)
    f = .030 + .018 * bell(z - .20, .16) + .058 * step(.148, .236, ay) * (1 - .85 * step(.34, .56, z)) - .020 * step(.50, .67, z)
    f = f + .0080 * (1 - bell(np.minimum(np.abs(c), .04), .018)) * (c < 0) + .005 * (1 - bell(np.minimum(p, .04), .016)) * (out < 0) * (c > 0); f = f - .0068 * bell(z - .385 + .012 * (ay / .15) ** 2, .0050) * (c < 0) - .0070 * bell(c, .0042) * (z > -.03) - .0050 * bell(p, .0040) * (z < .468)
    rear = -.078 + .020 * step(.40, .66, z) + .010 * (ay / .26) ** 2; d = cut(plan, x - f, .040); d = cut(d, rear - x, .032); d = d + .0045 * bell(x - (f - .050), .0034) * (plan > -.05) * (ay > .12)
    pocket = g.poly('zy', sym([[.06, .165], [.33, .170]]), .03); d = d + .0050 * bell(pocket, .0032) * (x < rear + .02); d = np.where((pocket < 0) & (x < rear + .02) & (z > .30), d - .004 * step(.30, .33, z), d)
    f1, f2 = lambda q: sdf2(BACK_C, q[:, 2], q[:, 1]), lambda q: sdf2(outl, q[:, 2], q[:, 1]); m = g.mesh(d).snap(f2, f1); L, C = m.L, m.C; fr = m.n[m.F].mean(1)[:, 0] > .3; cc, co = f1(C), f2(C); w = np.where(fr & (cc < 0), 1, np.where(fr & (co < 0) & (C[:, 2] < .47), 2, 0)); put(name, m, [M['seat_outer'], M['seat_centre'], M['seat_side']], w, L[:, [2, 1]])
    pipe(M, name + '_Piping', g, d, [BACK_P, BACK_P * HALF], 'zy'); stitch(M, name + '_Stitch', g, d, [offset(resample(BACK_C, .012), .0085)], 'zy')
    headrest(M, g.at + g.R @ np.array([-.022, 0, .765]), LEAN - 7, name + '_Head', .128, .094, M['seat_outer'], [.072, g.at + g.R @ np.array([-.020, 0, .60])])


def headrest(M, at, lean, name, hw, hh, mat, posts, thick=.052):
    g = Grid((-.09, -.16, -.13), (.09, .16, .13), .0032, at=at, R=tilt(lean)); x, y, z = g.X, g.Y, g.Z; pl = g.poly('zy', sym([[-hh, hw * .90], [-.02, hw], [hh * .8, hw * .93], [hh, hw * .70]]), [.035, .06, .05, .035, .035, .05, .06, .035], 7); f = thick - .010 * (np.abs(y) / hw) ** 2 - .016 * step(.0, hh, z); r = -thick * .80 + .018 * step(-.02, hh, z)
    d = cut(cut(pl, x - f, .034), r - x, .030); d = d + .0040 * bell(np.abs(np.abs(y) - hw * .80), .0030) * (np.abs(x) < .2) * (pl > -.05); put(name, g.mesh(d), mat)
    s, foot = posts; top = np.asarray(at) + g.R @ np.array([0, 0, -hh + .02]); add(name + '_Posts', [tube_(np.array([foot + [0, k * s, 0], top + [0, k * s, 0]]), .0060) for k in (-1, 1)], M['chrome'], 60); add(name + '_Sockets', [revolve_at([(.0125, -.004), (.0125, .004), (.007, .006)], foot + np.array([0, k * s, 0]) + (top - foot) * .34, top - foot) for k in (-1, 1)], M['plastic'], 40)


def tube_(P, r, k=14): a = np.linspace(0, 2 * np.pi, k, endpoint=False); P = np.asarray(P, float); t = unit(P[-1] - P[0]); n = np.cross(t, [0, 1., 0]); n = n if np.linalg.norm(n) > .2 else np.cross(t, [1., 0, 0]); return sweep(P, np.tile(unit(n), (len(P), 1)), np.stack([np.cos(a), np.sin(a)], -1) * r)
def revolve_at(prof, at, axis, seg=24): m = revolve(prof, seg); z = unit(np.asarray(axis, float)); x = unit(np.cross(z, [0, 1., 0.1])); R = np.stack([np.cross(z, x), x, z], 1); return Mesh(m.P[:, [0, 1, 2]] @ (R @ AX).T + np.asarray(at), m.F)
def _axis():
    """Which way meshops.revolve turns its profile."""
    m = revolve([(.01, 0.), (.01, 1.)], 8); i = int(np.argmax(np.ptp(m.P, axis=0))); E = np.zeros((3, 3)); j = [k for k in range(3) if k != i]; E[2, i] = 1; E[0, j[0]] = 1; E[1, j[1]] = 1; return E
AX = _axis()


def base(M, y0, inner):
    """Plastic skirt, rails, adjuster and belt buckle."""
    g = Grid((-.10, -.29, -.24), (.50, .29, .02), .0045, at=(-1.480, y0, .575)); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y); prof = g.poly('xz', [[-.075, -.02], [-.06, -.150], [.05, -.185], [.38, -.165], [.44, -.075], [.40, -.055]], .03); d = cut(np.maximum(prof, 0) + np.minimum(prof, 0), np.abs(ay - .232) - .020, .008)
    lever = g.box((.10, (.255 if inner < 0 else -.255), -.115), (.15, .012, .020), .006); recl = g.box((-.03, (.256 if inner < 0 else -.256), -.085), (.030, .014, .075), .006, tilt(18)); d = fuse(fuse(d, lever, .004), recl, .004); put('Seat_Skirt_%d' % (y0 > 0), g.mesh(d), M['plastic'])
    add('Seat_Rails_%d' % (y0 > 0), [box((.62, .038, .030), [-1.27, y0 + s * .195, .362], np.eye(3), .004) for s in (-1, 1)] + [box((.05, .036, .10), [-1.27 + a, y0 + s * .195, .415], np.eye(3), .004) for s in (-1, 1) for a in (-.17, .13)], M['metal'])
    b = np.array([-1.505, y0 - inner * .272, .615]); R = np.array([[.94, 0, -.34], [0, 1, 0], [.34, 0, .94]]); add('Buckle_%d' % (y0 > 0), [box((.030, .022, .085), b, R, .006), box((.016, .010, .13), b - R[:, 2] * .10, R, .004)], M['plastic']); add('Buckle_Red_%d' % (y0 > 0), box((.022, .0165, .012), b + R[:, 2] * .040, R, .003), M['buckle'])


# ---------------------------------------------------------------- rear bench
def bench(M):
    g = Grid((-.06, -.70, -.20), (.56, .70, .12), .0050, at=(-2.470, 0, .590)); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y); plan = g.poly('xy', sym([[-.05, .665], [.36, .668], [.470, .600], [.482, .0]]), [.02, .11, .09, .0, .0, .09, .11, .02], 8); by = np.abs(ay - .385)      # distance from the middle of each outer place
    def loop(q, k): return fillet(np.vstack([np.asarray(q) * [1, 1] + [0, k * .385]]), [0, .05, .05, 0], 16)
    Cn = [[-.07, .160], [.385, .150], [.385, -.150], [-.07, -.160]]; c = np.minimum(*[g.poly('xy', loop(Cn, k)) for k in (-1, 1)]); PI = spline([[-.07, .215], [.16, .214], [.30, .196], [.395, .150]], 30); p = np.minimum(dist(PI, x, by), 9)
    top = -.004 + .050 * step(0, .48, x) - .012 * bell(by, .12) + .012 * step(.18, .27, by) + .014 * bell(ay, .10); top = top - .035 * step(.38, .50, x) ** 2; top = top + .008 * (1 - bell(np.minimum(np.abs(c), .04), .018)) * (c < 0)
    for s in (.125, .255): top = top - .0060 * bell(x - s, .0052) * (c < 0)
    top = top - .0068 * bell(c, .0046) - .0055 * bell(p, .0044) - .0075 * bell(ay - .150, .0050) * (x < .47); d = cut(cut(plan, z - top, .048), -.17 - z, .03); d = d + .0050 * bell(z - (top - .060), .0040) * (plan > -.05); B = np.vstack([PI, (PI * HALF)[::-1]]); L1 = [loop(Cn, k) for k in (-1, 1)]; f1, f2 = lambda q: np.minimum(*[sdf2(l, q[:, 0], q[:, 1]) for l in L1]), lambda q: sdf2(B, q[:, 0], np.abs(np.abs(q[:, 1]) - .385)); m = g.mesh(d).snap(f2, f1); C = m.C; up = m.n[m.F].mean(1)[:, 2] > .35
    cc, co = f1(C), f2(C); put('Rear_Cushion', m, [M['seat_outer'], M['seat_centre'], M['seat_side']], np.where(up & (cc < 0), 1, np.where(up & (co < 0), 2, 0)), m.L[:, :2]); PL = [np.c_[PI[:, 0], k * .385 + s * PI[:, 1]] for k in (-1, 1) for s in (-1, 1)]; pipe(M, 'Rear_Cushion_Piping', g, d, PL, 'xy'); stitch(M, 'Rear_Cushion_Stitch', g, d, [offset(resample(loop(Cn, k), .012), .0095) for k in (-1, 1)], 'xy')
    # ---- backrest
    g = Grid((-.12, -.70, -.06), (.13, .70, .64), .0050, at=(-2.485, 0, .610), R=tilt(25)); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y); by = np.abs(ay - .385); plan = g.poly('zy', sym([[-.05, .655], [.42, .650], [.555, .585], [.560, .0]]), [.02, .13, .06, 0, 0, .06, .13, .02], 8); Cn = [[-.07, .158], [.455, .150], [.455, -.150], [-.07, -.158]]; c = np.minimum(*[g.poly('zy', loop(Cn, k)) for k in (-1, 1)]); PI = spline([[-.07, .212], [.18, .214], [.33, .200], [.430, .158]], 30); p = dist(PI, z, by)
    f = .036 + .016 * bell(z - .16, .14) - .010 * bell(by, .13) + .016 * step(.17, .27, by) * (1 - .7 * step(.3, .5, z)) + .012 * bell(ay, .11) - .022 * step(.44, .57, z); f = f + .008 * (1 - bell(np.minimum(np.abs(c), .04), .018)) * (c < 0) - .0065 * bell(z - .345, .0052) * (c < 0) - .0068 * bell(c, .0046) - .0055 * bell(p, .0044) - .0075 * bell(ay - .150, .0050); f = f - .012 * bell(y + .150, .0032)      # the 60:40 split
    d = cut(cut(plan, x - f, .040), -.075 - x, .02); arm = g.poly('zy', sym([[.02, .118], [.40, .118]]), .02); d = d + .0055 * bell(arm, .0034) * (x > .0); B2 = np.vstack([PI, (PI * HALF)[::-1]]); L2 = [loop(Cn, k) for k in (-1, 1)]; f1, f2 = lambda q: np.minimum(*[sdf2(l, q[:, 2], q[:, 1]) for l in L2]), lambda q: sdf2(B2, q[:, 2], np.abs(np.abs(q[:, 1]) - .385)); m = g.mesh(d).snap(f2, f1); C = m.C; fr = m.n[m.F].mean(1)[:, 0] > .3; cc, co = f1(C), f2(C); put('Rear_Back', m, [M['seat_outer'], M['seat_centre'], M['seat_side']], np.where(fr & (cc < 0), 1, np.where(fr & (co < 0), 2, 0)), m.L[:, [2, 1]])
    PL = [np.c_[PI[:, 0], k * .385 + s * PI[:, 1]] for k in (-1, 1) for s in (-1, 1)]; pipe(M, 'Rear_Back_Piping', g, d, PL, 'zy'); stitch(M, 'Rear_Back_Stitch', g, d, [offset(resample(loop(Cn, k), .012), .0095) for k in (-1, 1)], 'zy')
    for i, y0 in enumerate((-.385, 0, .385)): headrest(M, g.at + g.R @ np.array([-.018, y0, .628]), 14, f'Rear_Head_{i}', .122 if y0 else .105, .066, M['seat_outer'], [.062, g.at + g.R @ np.array([-.020, y0, .52])], .046)
    # ---- belts, buckles, child-seat clips
    B = []; web = lambda pts, n: Mesh(*(lambda m: (m.P, m.F))(sweep(spline(pts, 26), np.tile(unit(np.array(n, float)), (26, 1)), rbox(.046, .0016, .0006, 2))))
    F0 = lambda z_, y_, lift=.004: g.at + g.R @ np.array([float(front_face(g, d, [[z_, y_]])[0]) + lift, y_, z_])
    for s in (-1, 1): B.append(web([F0(.535, s * .545, .003), F0(.42, s * .565), F0(.22, s * .600), F0(.03, s * .628), np.array([-2.44, s * .655, .560])], [1, 0, .4]))
    B.append(web([F0(.545, .075, .003), F0(.40, .100), F0(.20, .140), F0(.03, .165)], [1, 0, .4])); add('Rear_Belts', B, M['belt'], 50); T0 = [(-2.425, k, .628) for k in (-.225, .145, .225)]; R = tilt(-32); add('Rear_Buckles', [box((.026, .050, .072), t, R, .006) for t in T0], M['plastic']); add('Rear_Buckles_Red', [box((.012, .040, .012), np.array(t) + R[:, 2] * .034 + R[:, 0] * .009, R, .003) for t in T0], M['buckle'])
    add('Child_Seat_Clips', [box((.012, .052, .040), [-2.425, k, .640], tilt(20), .010) for k in (-.505, -.305, .305, .505)], M['plastic'])


def build(M):
    for y0 in (-.365, .365):
        s = 1 if y0 < 0 else -1; k = 'R' if y0 < 0 else 'L'; cushion(M, y0, 'Seat_Cushion_' + k); backrest(M, y0, 'Seat_Back_' + k); base(M, y0, -s)
    bench(M)
