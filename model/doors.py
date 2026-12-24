"""Door cards, door edges, openings in the body with their seals, pillars, roof lining, floor, shelf and boot.
Names: Card_*, Shell_*, Seal_Door_* move with the doors; everything else stays with the body. Front = _F, rear = _R."""
from kit import *
from cuts import *
from soft import *
from soft import Mesh as _M

# ---------------------------------------------------------------- outlines of the whole door, glass and all, on the skin
_l = POST['b_m']; _a = _l[np.argsort(-_l[:, 0])]                                              # middle pillar line, top to bottom
def _ext(a, b, d): v = (b - a) / np.linalg.norm(b - a); return a - v * d, b + v * d
_ta, _tb = _ext(_a[0], _a[1], .05); _q = POST['q_l'][np.argsort(-POST['q_l'][:, 0])]; _qa, _qb = _ext(_q[0], _q[1], .05)
def ahead(p, a, b): return (p[:, 1] - (a[1] + (b[1] - a[1]) * (p[:, 0] - a[0]) / (b[0] - a[0]))) < 0
wtF = win_top[ahead(win_top, _ta, _tb)]; wtR = win_top[~ahead(win_top, _ta, _tb) & ahead(win_top, _qa, _qb)]
FULL_F = even(join_(wtF, front_door[len(wf):]), .012); FULL_R = even(join_(wtR, rear_door[len(wr):]), .012)


def shift(L, d):
    """Outline moved inwards by d (one number or one per point), the point count kept."""
    a = np.sum(L[:, 0] * np.roll(L[:, 1], -1) - np.roll(L[:, 0], -1) * L[:, 1]); t = unit(np.roll(L, -1, 0) - np.roll(L, 1, 0)); n = np.stack([-t[:, 1], t[:, 0]], -1) * np.sign(a); return L + n * np.broadcast_to(d, len(L))[:, None]


def even_out(L, k):
    """Slightly rounder outline with the same number of points."""
    n = len(L); f = np.fft.fftfreq(n); g = np.exp(-.5 * (2 * np.pi * f * k) ** 2); return np.stack([np.fft.ifft(np.fft.fft(L[:, i]) * g).real for i in (0, 1)], -1)


def strip(rows, flip=False):
    n = len(rows[0]); P = np.concatenate(rows); F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(rows) - 1) for i in range(n)]; return Mesh(P, [f[::-1] for f in F] if flip else F)


def ringed(L, prof, k=1.2):
    """A closed channel along an outline: prof holds (distance inwards, depth below the skin)."""
    a = np.sum(L[:, 0] * np.roll(L[:, 1], -1) - np.roll(L[:, 0], -1) * L[:, 1]); rows = [K.P(*(even_out(shift(L, d), k + 60 * np.max(np.abs(d))).T), -h) for d, h in prof]; return strip(rows, a > 0)


def bead_(L, d, h, w, t, N=None):
    q = even_out(shift(L, d), 2.); P = K.P(q[:, 0], q[:, 1], -h); n = K.N(q[:, 0], q[:, 1]); return bar(P, n, w, t, min(w, t) * .45, True, k=4)


# ---- how far out the skin is at a place seen from the side
_u = np.linspace(-.66, .62, 260); _r = np.linspace(.1, 3.1, 240); _U, _R = np.meshgrid(_u, _r, indexing='ij'); _S = K.P(_U.ravel(), _R.ravel()).reshape(260, 240, 3); _zz = np.linspace(.24, 1.42, 240); _Y = np.stack([np.interp(_zz, np.maximum.accumulate(_S[:, j, 2]), -_S[:, j, 1]) for j in range(240)]); _xx = np.array([np.interp(.7, np.maximum.accumulate(_S[:, j, 2]), _S[:, j, 0]) for j in range(240)])
def skin_y(x, z):
    """Half width of the car's skin at (x, z)."""
    x, z = np.broadcast_arrays(x, z); a = np.interp(-x.ravel(), -_xx, np.arange(240)); b = np.interp(z.ravel(), _zz, np.arange(240)); i, j = np.minimum(a.astype(int), 238), np.minimum(b.astype(int), 238); f, g = a - i, b - j; return (_Y[i, j] * (1 - f) * (1 - g) + _Y[i + 1, j] * f * (1 - g) + _Y[i, j + 1] * (1 - f) * g + _Y[i + 1, j + 1] * f * g).reshape(x.shape)


def xz(L): P = K.P(L[:, 0], L[:, 1]); return P[:, [0, 2]]


def card(M, tag, L, x_rel, rear=False):
    """Inside of a door on the driver's side (y < 0), mirrored for the other. Drawn in side view, thickness measured from the skin."""
    B = xz(L); low = B[B[:, 1] < 1.03]; x0, x1 = low[:, 0].min(), low[:, 0].max(); top = 1.024 if not rear else 1.052; g = Grid((x0 - .01, -.80, .325), (x1 + .01, -.585, 1.10), .0040); x, y, z = g.X, g.Y, g.Z; belt = np.interp(-x, [.40, .9, 1.5, 2.1, 2.5], [.988, .998, 1.024, 1.052, 1.070]); Y = skin_y(x[:, 0, 0][:, None], z[0, 0, :][None]).astype(T)[:, None, :]; Y = np.minimum(Y, skin_y(x[:, 0, 0][:, None], np.full((1, 1), .99)).astype(T)[:, None, :] + .05)
    out = g.poly('xz', inset(even(xz(shift(L, .0)), .01), .040), .03); out = cut(out, z - belt, .014); f = lambda a: np.interp(-x, [-x1, -x0], a)
    lo = .470 if not rear else .545                                                          # height where the lower pocket begins
    t = .062 + .030 * step(.80, .985, z) + .020 * bell(z - .955, .035) - .012 * bell(z - .845, .05) + .010 * step(.66, .50, z); t = t + .012 * step(.56, .40, z)
    pk = g.poly('xz', np.array([[x0 + .16, .372], [x1 - (.24 if not rear else .16), .372], [x1 - (.22 if not rear else .14), .560], [x0 + .20, .520]]), .04) if not rear else g.poly('xz', np.array([[x0 + .40, .385], [x1 - .10, .375], [x1 - .10, .555], [x0 + .30, .545]]), .03); t = t + .040 * step(.012, -.030, pk)
    inn = Y - t; d = cut(cut(out, inn - (-y), .016), -y - (Y - .046), .004); d = less(d, cut(pk + .011, np.abs(-y - (Y - .075)) - .0135), .002)
    mid = np.array([[x0 + .045, .872], [x0 + .055, .655], [x0 + .30, .628], [x1 - .30, .615], [x1 - .135, .700], [x1 - .10, .868]]) if not rear else np.array([[x0 + .20, .895], [x0 + .255, .700], [x0 + .42, .640], [x1 - .22, .640], [x1 - .09, .720], [x1 - .07, .892]]); md = g.poly('xz', mid, .05)
    dec = np.array([[x0 + .06, .905], [x1 - .06, .880], [x1 - .05, .945], [x1 - .40, .952], [x0 + .06, .932]]) if not rear else np.array([[x0 + .16, .925], [x1 - .06, .905], [x1 - .05, .955], [x1 - .30, .965], [x0 + .16, .950]]); dc = g.poly('xz', dec, .010)
    d = d + .0045 * bell(md, .0030) + .0030 * bell(dc, .0024) - .004 * step(.0, -.02, md); m = g.mesh(d).snap(*[(lambda q, p=fillet(p_, r_, 8): sdf2(p, q[:, 0], q[:, 2])) for p_, r_ in ((mid, .05), (dec, .010))]); C_ = m.C; cx = lambda p, r: sdf2(fillet(p, r, 8), C_[:, 0], C_[:, 2]); inner_ = m.n[m.F].mean(1)[:, 1] > .15; w = np.where(inner_ & (cx(dec, .010) < 0), 2, np.where(inner_ & (cx(mid, .05) < 0), 1, 0)); hid = lambda c: -c[:, 1] > skin_y(c[:, 0], c[:, 2]) - .050; w = w[~hid(C_)]; m.drop(hid)
    [put(f'Card_{tag}_{n}', m, [M['soft_black'], M['cream'], M['decor']], w, mirror=k) for n, k in (('R', False), ('L', True))]
    at = lambda px, pz, k=0.: np.array([px, -(float(skin_y(np.array(px), np.array(pz))) - k), pz])
    # ---- arm rest and pull handle in one curved piece
    a0 = x1 - .23; a1 = x0 + .13 if not rear else x0 + .34; g = Grid((a1 - .03, -.80, .60), (a0 + .06, -.56, .92), .0032); x, y, z = g.X, g.Y, g.Z; Y = skin_y(x[:, 0, 0][:, None], z[0, 0, :][None]).astype(T)[:, None, :]; ln = spline([[a1, .690], [a1 + .16, .697], [a0 - .20, .712], [a0 - .06, .752], [a0 - .005, .845]], 60); q = np.stack(np.broadcast_arrays(x, z), -1); D = dist(ln, *g.flat('xz')); s = step(a0 - .19, a0 - .03, x); wide = .150 - .022 * s; thick = .030 - .008 * s; body = cut(D - thick, (Y - wide) - (-y), .016); body = cut(body, -y - (Y - .058)); gap = cut(g.poly('xz', [[a0 - .155, .742], [a0 - .045, .785], [a0 - .040, .905], [a0 - .155, .905]], .015), np.abs(-y - (Y - .098)) - .026, .010); m = g.mesh(less(body, gap, .008)); [put(f'Card_{tag}_Arm_{n}', m, M['cream'], mirror=k) for n, k in (('R', False), ('L', True))]
    # ---- release handle in its cup, window switches, speaker, tweeter
    hx = x1 - .225; h = at(hx, .925, .098); g = Grid((-.075, -.030, -.030), (.065, .030, .030), .0017, at=h, R=frame_y(tag)); x, y, z = g.X, g.Y, g.Z; rim_ = np.abs(g.poly('xy', [[-.062, -.019], [.056, -.019], [.056, .019], [-.062, .019]], .012)) - .0022; rim_ = cut(rim_, np.abs(z) - .004, .001); lev = cut(g.poly('xy', [[-.050, -.0085], [.048, -.0125], [.048, .0125], [-.050, .0085]], .006), np.abs(z - .004 - .16 * (x + .01)) - .0032, .002); m = g.mesh(np.minimum(rim_, lev)); [put(f'Card_{tag}_Handle_{n}', m, M['silver_edge'], mirror=k) for n, k in (('R', False), ('L', True))]; cup = Mesh(np.c_[(lambda e: h + e)(np.array([[-.062, 0, -.019], [.056, 0, -.019], [.056, 0, .019], [-.062, 0, .019]]) + [0, -.0035, 0])], [(0, 1, 2, 3)]); add(f'Card_{tag}_Handle_Cup', both(cup), M['vent'], 0)
    sx = a0 - .235 if not rear else a0 - .16; S = []; Q = []
    for i in range(4 if not rear else 1): c = at(sx - .034 * (i % 2 if not rear else 0), .7435, .118 + (.024 if i > 1 else 0)); S.append(box((.026, .018, .012), c, tilt(-8), .003))
    pad = at(sx - .017, .7365, .128); base_ = [box((.105 if not rear else .06, .056, .010), pad, np.eye(3), .004)]; add(f'Card_{tag}_Switches', (base_ + S) + [mirror_(b) for b in base_ + (S[:1])], M['plastic'], 40); add(f'Card_{tag}_Switch_Marks', [place(box((.0085, .0016, .0005), [0, 0, 0], np.eye(3), .0001), (b.P.max(0) + b.P.min(0)) / 2 + [0, 0, .0068], tilt(-8)) for b in S], M['ink'], 0)
    if not rear: speaker(M, tag, at(x1 - .165, .505, .096), .078)
    else: speaker(M, tag, at(x1 - .19, .475, .0885), .062)


def mirror_(m): q = m.mirrored(); return Mesh(q.P, q.F)
def frame_y(tag): return np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]])


def speaker(M, tag, c, r):
    """A round mesh of small holes: raised ring, dark disc with a dotted face."""
    R = frame([0, 1., 0]); from dash import revolve_z; add(f'Card_{tag}_Speaker_Ring', both(place(revolve_z([(r - .004, .0), (r - .001, .0035), (r + .003, .0030), (r + .005, -.004)], 56), c, R)), M['plastic'], 40); a = np.linspace(0, 2 * np.pi, 56, endpoint=False); P = np.c_[np.cos(a) * (r - .003), np.sin(a) * (r - .003), np.zeros(56)]; me = both(place(Mesh(P, [tuple(range(56))]), c, R)); o = add(f'Card_{tag}_Speaker', me, M['mesh'], 0); l = o.data.uv_layers.new(name='uv'); uv = np.concatenate([P[:, :2]] * 2); idx = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get('vertex_index', idx); l.data.foreach_set('uv', uv[idx].astype(np.float32).ravel())


def shells(M):
    """Edges of the doors and the openings they close."""
    for tag, L in (('F', FULL_F), ('R', FULL_R)):
        X = K.P(L[:, 0], L[:, 1]); up = step(.96, 1.04, X[:, 2]); near_b = bell(np.minimum.reduce([np.abs(X[:, 0] - x) for x in np.interp(X[:, 2], [.35, .8, 1.04, 1.41], [-1.545, -1.51, -1.585, -1.655])[None]]), .05); th = .050 - .026 * up             # door edge, thinner round the glass
        prof = [(np.full(len(L), .0032), np.full(len(L), .011)), (.0036, th * .55), (.0046, th - .003), (.0080, th), (.0255, th + .001), (.0275, th + .003), (.034, th + .010 * (1 - up) + .002), (.060 - .022 * up, th + .012 * (1 - up) + .002)]
        add(f'Shell_{tag}', both(ringed(L, prof)), M['paint'], 40)
        b = .030 * near_b; add(f'Seal_Door_{tag}', both(bead_(L, .0165, th + .003, .0085, .0100)), M['seal'], 60)
        jam = [(-.0028, .011), (-.0030, .030 - .010 * up), (.0100 + b, .036 - .008 * up), (.0120 + b, .064 - .020 * up), (.0140 + b, .070 - .020 * up), (.030 + b, .072 - .020 * up), (.032 + b, .080 - .016 * up)]; add(f'Jamb_{tag}', both(ringed(L, [(np.broadcast_to(p, len(L)), q) for p, q in jam])), M['paint'], 40)
        add(f'Jamb_Seal_{tag}', both(bead_(L, .0310 + b, .068 - .020 * up, .017, .019)), M['seal'], 60)
        # inner trim lip from the seal towards the cabin: pale above the waist, black below
        lip = ringed(L, [(np.broadcast_to(p, len(L)), q) for p, q in ((.034 + b, .082 - .016 * up), (.0345 + b, .100 - .016 * up), (.030 + b, .118 - .010 * up), (.004 - .02 * up + b * .3, .128 - .008 * up))]); c = np.array([lip.P[list(f)].mean(0)[2] for f in lip.F]); a = [lip.F[i] for i in np.nonzero(c > 1.0)[0]], [lip.F[i] for i in np.nonzero(c <= 1.0)[0]]; add(f'Lip_Top_{tag}', both(Mesh(lip.P, a[0])), M['cream'], 50); add(f'Lip_Low_{tag}', both(Mesh(lip.P, a[1])), M['plastic'], 50)
    # sill plates and the hinge straps
    S = []
    for a, b in ((-.62, -1.44), (-1.68, -2.10)): x = np.linspace(a, b, 24); S.append(bar(np.stack([x, -np.interp(x, [-2.1, -.6], [.752, .752]), np.full(24, .4025)], -1), np.tile([0, .10, 1.], (24, 1)), .050, .006, .002))
    add('Sill_Plates', both(join(S)), M['plastic'], 50)


def lining(M):
    """Roof lining with visors, lamps, grab handles, mirror; pillars; floor and shelf."""
    # roof: follows the outside skin; stops at the glass, the rear window and the sunroof opening
    sr = inset(sun, -.018, K.UC)
    roof_edge = win_top[win_top[:, 1] > .98][::-1]                       # front to back above the doors
    q = roof_edge[(roof_edge[:, 1] > 1.10) & (roof_edge[:, 1] < 2.86)]; front = np.array([[K.UC, float(r_at(np.array([-.935]))[0])], across(.30, -.930), across(.52, -.915)]); back = np.array([across(.50, -2.585), across(.28, -2.615), [K.UC, float(r_at(np.array([-2.625]))[0])]]); loop = join_(front, q + [.012, 0], back)
    add('Headliner', panel(loops=[loop, sr], gap=0, step=.022, off=-.036, centre=K.UC, hem=.010, r=.004, P=K.P, N=K.N), M['roof'])
    rows = []
    for d, h in ((-.018, .036), (-.010, .040), (.004, .034), (.006, .012)): e = inset(sun, d, K.UC); e = e[e[:, 0] < K.UC - 1e-6]; e = np.stack([np.interp(np.linspace(0, 1, 90), np.linspace(0, 1, len(e)), e[:, i]) for i in (0, 1)], -1); P = K.P(e[:, 0], e[:, 1], -h); rows.append(np.concatenate([P, (P * [1, -1, 1])[::-1]]))
    add('Sunroof_Frame', strip(rows, True), M['roof'], 60)
    # screen pillars: a moulded cover from the dashboard up to the roof
    pillar_a(M)
    from dash import revolve_z
    # middle pillar: upper cover with belt guide, lower cover
    t = np.linspace(0, 1, 26)[:, None]; hi, lw = np.array([-1.650, -.482, 1.372]), np.array([-1.590, -.652, 1.02]); c = hi + (lw - hi) * t + np.stack([0 * t[:, 0], -.012 * np.sin(np.pi * t[:, 0]), 0 * t[:, 0]], -1); add('Pillar_B', both(bar(c, np.tile(unit(np.array([.03, .90, -.30])), (26, 1)), .168, .036, .015, k=5)), M['cream'], 60); lo2 = np.array([-1.560, -.700, .42]); c = lw + (lo2 - lw) * t + np.stack([0 * t[:, 0], -.020 * np.sin(np.pi * t[:, 0]), 0 * t[:, 0]], -1); add('Pillar_B_Low', both(bar(c, np.tile([0, 1., 0], (26, 1)), .150, .034, .014, k=5)), M['soft_black'], 60)
    g = np.array([-1.632, -.500, 1.262]); add('Belt_Guide', both(join([box((.074, .022, .040), g + [.012, .004, .002], np.eye(3), .009), box((.058, .030, .012), g + [.014, .006, -.014], np.eye(3), .004), box((.030, .020, .085), g + [.012, -.010, .040], np.eye(3), .008)])), M['plastic'], 40); web = lambda pts, n: (lambda m: Mesh(m.P, m.F))(sweep(spline(pts, 30), np.tile(unit(np.array(n, float)), (30, 1)), rbox(.047, .0016, .0006, 2))); add('Front_Belts', both(join([web([g + [.016, .010, .002], [-1.612, -.552, 1.02], [-1.560, -.620, .72], [-1.535, -.655, .46]], [.2, 1, 0])])), M['belt'], 60); add('Belt_Tongue', both(box((.006, .060, .040), [-1.578, -.608, .800], np.eye(3), .004)), M['metal'], 40)
    # rear quarter and shelf
    # rear quarter: the same skin, set inwards, from the small window back to the rear glass and down to the shelf
    lowu = lambda r: np.array([float(np.interp(1.050, np.maximum.accumulate((Q := K.P(np.linspace(-.3, .5, 200), np.full(200, v)))[:, 2]), np.linspace(-.3, .5, 200))) for v in np.atleast_1d(r)])
    a_ = win_top[win_top[:, 1] > 2.50]; a_ = a_[np.argsort(a_[:, 1])] + [.012, 0]; b_ = win_low[win_low[:, 1] > 2.735]; b_ = b_[np.argsort(-b_[:, 1])] - [.012, 0]; gs = glass_side[np.argsort(glass_side[:, 0])]; gs = gs[gs[:, 0] < K.UC - .20]; gs = gs[K.P(gs[:, 0], gs[:, 1])[:, 2] > 1.065]; r_ = np.linspace(2.735, gs[0, 1] - .010, 14); L_ = join_(a_, np.array([[a_[-1, 0] - .01, a_[-1, 1] + .014]]), b_, np.c_[lowu(r_), r_], gs - [0, .010], np.array([[gs[-1, 0], 2.50]])); add('Pillar_C', panel(loops=[L_], gap=0, step=.018, off=-.040, hem=.012, r=.004, P=K.P, N=K.N), M['cream'])
    add('Parcel_Shelf', box((.56, 1.22, .020), [-2.935, 0, 1.050], np.eye(3), .008), M['carpet']); add('Shelf_Speakers', both(place(revolve_z([(0, .002), (.074, .002), (.080, .006), (.086, .0)], 48), [-2.90, -.40, 1.0605], np.eye(3))), M['mesh_dark'], 40); add('High_Brake_Light', [box((.045, .23, .032), [-3.030, 0, 1.075], tilt(20), .008)], M['plastic']); add('High_Brake_Lens', [box((.006, .20, .014), [-3.052, 0, 1.080], tilt(20), .002)], M['tail_red'])
    # mirror with its sensor housing, lamps, visors, grab handles
    g = Grid((-.030, -.135, -.045), (.045, .135, .045), .0024, at=(-.925, 0, 1.262), R=tilt(-14)); x, y, z = g.X, g.Y, g.Z; d = cut(g.poly('yz', [[-.122, -.026], [.122, -.026], [.118, .030], [.06, .035], [-.06, .035], [-.118, .030]], .016), np.abs(x - .010) - .016 + .25 * (y * y) , .010); put('Mirror_Case', g.mesh(g.full(d)), M['plastic']); p = fillet(np.array([[-.115, -.021], [.115, -.021], [.111, .025], [.057, .029], [-.057, .029], [-.111, .025]]), .013, 5); add('Mirror_Inside', Mesh((np.c_[np.full(len(p), -.0062), p]) @ tilt(-14).T + [-.925, 0, 1.262], [tuple(range(len(p)))[::-1]]), M['cabin_mirror'], 0); add('Mirror_Arm', [box((.10, .046, .060), [-.880, 0, 1.318], tilt(-32), .014), tube_l([-.915, 0, 1.268], [-.885, 0, 1.31], .010)], M['plastic'], 50)
    lamp = np.array([-1.035, 0, 1.392]); R = tilt(0); R = np.array([[.985, 0, -.17], [0, 1, 0], [.17, 0, .985]]).T; add('Roof_Lamp', [box((.115, .150, .018), lamp, R, .007)], M['cream']); add('Roof_Lamp_Lens', [box((.050, .046, .004), lamp + R @ np.array([.012, s * .040, -.0085]), R, .002) for s in (-1, 1)], M['lamp_lens']); add('Roof_Lamp_Keys', [box((.018, .024, .005), lamp + R @ np.array([-.036, s * .030, -.0095]), R, .002) for s in (-1.5, 0, 1.5)], M['plastic'])
    for s in (-1, 1):
        g = Grid((-.095, -.185, -.014), (.085, .185, .014), .0032, at=(-1.015, s * .355, 1.362), R=np.array([[.965, 0, -.26], [0, 1, 0], [.26, 0, .965]]).T); d = cut(g.poly('xy', [[-.078, -.172], [.070, -.172], [.070, .172], [-.078, .172]], .022), np.abs(g.Z) - .0075, .006); put(f'Visor_{"R" if s < 0 else "L"}', g.mesh(g.full(d)), M['roof'])
    for x in (-1.40, -2.16):
        k = .505 if x > -2 else .500; P = spline([[x + .085, -k - .015, 1.372], [x + .070, -k + .022, 1.346], [x, -k + .030, 1.336], [x - .070, -k + .022, 1.346], [x - .085, -k - .015, 1.372]], 30); add(f'Grab_{int(-x * 10)}', both(bar(P, np.tile([0, .6, -.8], (30, 1)), .020, .012, .005, k=4)), M['cream'], 60)


def pillar_a(M):
    """One moulded cover from the edge of the windscreen round to the door seal, from the dashboard up under the roof lining, with its tweeter."""
    import cuts; from dash import revolve_z; n = 130; t = np.linspace(0, 1, n)
    at_x = lambda Q, x: np.stack([np.interp(-x, np.sort(-Q[:, 0]), Q[np.argsort(-Q[:, 0]), i]) for i in range(3)], -1)
    side = np.asarray(cuts.C2['screen_side'], float); rail = win_top[(win_top[:, 1] > 1.02) & (win_top[:, 1] < 2.2)]; rail = K.P(rail[:, 0] + .014, rail[:, 1], -.037); far = -1.640; Q = np.concatenate([side[side[:, 0] > -.965], rail[(rail[:, 0] < -1.075) & (rail[:, 0] > far - .05)]])
    X = K.P(FULL_F[:, 0], FULL_F[:, 1]); up = step(.96, 1.04, X[:, 2]); lip = K.P(*(even_out(shift(FULL_F, .004 - .02 * up), 2.4).T), -(.128 - .008 * up)); lip = lip[(lip[:, 2] > .99) & (lip[:, 0] < -.44)]
    xs = np.linspace(side[:, 0].max(), far, n); S = at_x(Q, xs); E = at_x(lip, xs - np.interp(-xs, [.37, 1.0, 1.35, 1.64], [.116, .125, .03, 0.]))
    g = np.exp(-.5 * ((t[:, None] - t[None]) / .030) ** 2); g /= g.sum(1, keepdims=True); base = lambda Q: Q[:1] + (Q[-1:] - Q[:1]) * t[:, None]; S, E = [base(q) + g @ (q - base(q)) for q in (S, E)]
    ax = unit(np.gradient(S + E, axis=0)); ch = unit(E - S); nn = np.cross(ax, ch); nn = unit(nn * np.sign(nn[:, 1:2])); w = np.linalg.norm(E - S, axis=1)[:, None]; k = np.interp(-xs, [.37, .6, .95, 1.15, 1.64], [.8, 1., .8, .45, .40])[:, None]
    P0, P1, P2, P3 = S + nn * .012, S + nn * .046 * k + ch * w * .10, E - ch * w * .30 + nn * .040 * k, E + nn * .002; v = np.linspace(0, 1, 22)
    rows = [S - nn * .002] + [P0 * (1 - q) ** 3 + 3 * P1 * q * (1 - q) ** 2 + 3 * P2 * q * q * (1 - q) + P3 * q ** 3 for q in v] + [E - nn * .010 + ch * .004]; G = np.stack(rows, 1)                       # along the pillar, across it
    G = np.concatenate([G[:1] - [0, 0, .085], G]); a, b = G.shape[:2]; F = [(i * b + j, i * b + j + 1, (i + 1) * b + j + 1, (i + 1) * b + j) for i in range(a - 1) for j in range(b - 1)]; P = G.reshape(-1, 3); f = F[len(F) // 2]; flip = np.dot(np.cross(P[f[1]] - P[f[0]], P[f[3]] - P[f[0]]), nn[n // 2]) < 0
    add('Pillar_A', both(Mesh(P, [q[::-1] for q in F] if flip else F)), M['cream'], 60); i, j = int(a * .10), int(b * .46); at_ = G[i, j]; nt = unit(np.cross(G[i + 1, j] - G[i - 1, j], G[i, j + 1] - G[i, j - 1])); nt = nt * np.sign(nt[1]); add('Tweeter', both(place(revolve_z([(0, .0035), (.016, .0030), (.0185, .0010), (.0190, -.004)]), at_, frame(nt))), M['mesh_dark'], 40)


def tube_l(a, b, r): from console import tube; return tube(a, b, r)


def floor(M):
    """Carpet with its tunnel, bulkhead, mats with ribs, and the boot."""
    g = Grid((-2.56, -.775, .28), (-.36, .775, .60), .0090); x, y, z = g.X, g.Y, g.Z; ay = np.abs(y); tun = .150 * step(.165, .095, ay); f = .352 + tun + .30 * np.maximum(0, x + .66) + .24 * step(-2.02, -2.16, x) * 1.; f = np.maximum(f, .352 + .060 * step(.700, .745, ay)); m = g.mesh(g.full(np.maximum(z - f, .300 - z))); m.drop(lambda c: c[:, 2] < .310); put('Carpet', m, M['carpet'])
    q = np.linspace(-.76, .76, 77); h = np.linspace(-.31, .31, 32); H_, Q_ = np.meshgrid(h, q, indexing='ij'); R_ = tilt(-18); bk = np.stack([0 * H_, Q_, H_], -1).reshape(-1, 3) @ np.asarray(R_).T + [-.395, 0, .70]; F = np.array([(i * 77 + j, i * 77 + j + 1, (i + 1) * 77 + j + 1, (i + 1) * 77 + j) for i in range(31) for j in range(76)]); c = bk[F].mean(1); F = F[(np.abs(c[:, 1]) < skin_y(c[:, 0], c[:, 2]) - .030) & ((np.hypot(c[:, 0], c[:, 2] - .308) > .47) | (np.abs(c[:, 1]) < .50))]; add('Bulkhead', [Mesh(bk, F.tolist()), Mesh(bk - [.004, 0, 0], F[:, ::-1].tolist())], M['carpet'])
    for tag, x0, x1, yy in (('F', -.92, -.560, .425), ('R', -2.06, -1.80, .420)):
        g = Grid((x0 - .02, -.70, .345), (x1 + .02, -.16, .385), .0030 if DRAFT <= 1 else .0040); x, y, z = g.X, g.Y, g.Z; o = g.poly('xy', [[x0, -.675], [x1, -.655], [x1, -.205], [x0, -.185]], .035); rib = .0022 * np.maximum(0, np.sin(x * 2 * np.pi / .0165)) ** .5 * step(-.028, -.034, o) if tag == 'R' else .0022 * np.maximum(0, np.sin(y * 2 * np.pi / .0165)) ** .5 * step(-.028, -.034, o); edge = .0030 * step(-.020, -.012, o); top = .3585 + rib + edge; d = cut(cut(o, z - top, .0015), .3535 - z); m = g.mesh(g.full(d)); m.drop(lambda c: c[:, 2] < .3545); [put(f'Mat_{tag}_{n}', m, M['mat_'], mirror=k) for n, k in (('R', False), ('L', True))]
    # ---- covers over the rear wheels, between the back seat and the door openings
    g = Grid((-3.00, .485, .34), (-2.08, .790, 1.052), .0080); x, y, z = g.X, g.Y, g.Z; Y = skin_y(x[:, 0, 0][:, None], z[0, 0, :][None]).astype(T)[:, None, :]; hub = np.hypot(x + 2.651, z - .300); inner_ = .640 - .125 * step(.520, .470, hub) ; lim = np.interp(z[0, 0], [.34, .55, .80, 1.05], [-2.18, -2.32, -2.47, -2.50])[None, None, :]; d = cut(inner_ - y, x - lim, .02); d = np.maximum(d, y - (Y - .062)); m = g.mesh(g.full(d)); keep = lambda c: (c[:, 1] > skin_y(c[:, 0], c[:, 2]) - .066) | (c[:, 2] < .352) | (c[:, 0] < -2.99) | (c[:, 2] > 1.045); m.drop(keep); [put('Wheel_Cover_' + n, m, M['carpet'], mirror=k) for n, k in (('L', False), ('R', True))]
    # ---- boot: a carpeted box
    z0 = .455
    fl = Mesh([[-2.69, -.52, z0], [-3.47, -.52, z0], [-3.47, .52, z0], [-2.69, .52, z0]], [(0, 1, 2, 3)]); wallr = Mesh([[-2.69, -.52, z0], [-3.47, -.52, z0], [-3.47, -.56, .80], [-3.26, -.60, 1.02], [-2.69, -.52, 1.04]], [(4, 3, 2, 1, 0)]); front = Mesh([[-2.69, -.52, z0], [-2.69, .52, z0], [-2.75, .52, 1.045], [-2.75, -.52, 1.045]], [(0, 1, 2, 3)]); rear = Mesh([[-3.47, -.52, z0], [-3.47, .52, z0], [-3.480, .555, .700], [-3.480, -.555, .700]], [(3, 2, 1, 0)]); add('Boot_Carpet', [fl, both(wallr), front, rear], M['carpet'], 20)
    S = []
    for i in range(7): S.append(box((.0045, .74, .0030), [-3.492 - i * .0085, 0, .7065 + .0], np.eye(3), .001))
    add('Boot_Sill', [box((.070, .80, .012), [-3.512, 0, .699], np.eye(3), .005)] + S, M['plastic'], 40)
    # the painted channel between the rear window and the lid, down to the shelf
    Y = np.linspace(-.60, .60, 61); xf = np.interp(np.abs(Y), [0, .2, .4, .55, .60], [-3.188, -3.177, -3.144, -3.100, -3.082]); zt = np.interp(np.abs(Y), [0, .4, .6], [1.147, 1.142, 1.134]); row = lambda dx, dz: np.stack([xf + dx, Y, zt + dz], -1)
    add('Jamb_Boot', strip([row(.030, .004), row(.012, -.004), row(.008, -.034), row(-.002, -.044), row(-.036, -.046), row(-.044, -.052), row(-.046, -.105)]), M['paint'], 60); add('Boot_Roof', strip([row(-.046, -.103), np.c_[np.full(61, -2.76), Y, np.full(61, 1.032)]]), M['carpet'], 30)
    add('Boot_Lamp', [box((.050, .008, .022), [-2.98, -.555, .93], np.eye(3), .003)], M['lamp_lens'])
    H = []
    for s in (-1, 1): H.append(sweep(spline([[-2.86, s * .455, .985], [-2.95, s * .455, .93], [-3.10, s * .455, .930], [-3.20, s * .455, .985], [-3.24, s * .455, 1.045]], 40), np.tile([0, 1., 0], (40, 1)), rbox(.020, .016, .005, 3)))
    add('Boot_Hinge', H, M['paint'], 60)


def build(M):
    card(M, 'F', FULL_F, None); card(M, 'R', FULL_R, None, True); shells(M); lining(M); floor(M)
