"""Tail lamps in two parts, split at the boot gap: smoked cover, dark housing, bright bar, red and grey light fields, black end piece with fins."""
from kit import *
from cuts import *
import back

L0 = {**C2, **EDGES}; dep = lambda q: q[:, [2, 1, 0]]


class Inner:
    """The part on the boot lid: a sheet through its own outline, a little proud in the middle. Over (y, z)."""
    def __init__(self):
        q = np.concatenate([L0['lid_lamp_up'], L0['lid_lamp']]); y, z = q[:, 1], q[:, 2] - .90; f = lambda y, z: np.stack([np.ones_like(y), y, z, y * y, y * z, z * z, y ** 3, y * y * z], -1); self.f = f; self.c = np.linalg.lstsq(np.vstack([f(y, z), np.eye(8) * .002]), np.r_[q[:, 0], np.zeros(8)], rcond=None)[0]; self.res = np.abs(f(y, z) @ self.c - q[:, 0]).max()
    def x(self, y, z): y, z = np.broadcast_arrays(np.asarray(y, float), np.asarray(z, float)); return (self.f(y.ravel(), z.ravel() - .90) @ self.c).reshape(y.shape)
    def N(self, y, z, e=.002): gy, gz = (self.x(np.asarray(y) + e, z) - self.x(np.asarray(y) - e, z)) / (2 * e), (self.x(y, np.asarray(z) + e) - self.x(y, np.asarray(z) - e)) / (2 * e); n = np.stack([-np.ones_like(gy), gy, gz], -1); return n / np.linalg.norm(n, axis=-1, keepdims=True)
    def P(self, y, z, off=0.): y, z = np.broadcast_arrays(np.asarray(y, float), np.asarray(z, float)); X = np.stack([self.x(y, z), y, z], -1); return X + self.N(y, z) * off if np.any(off) else X


I = Inner(); gi = np.stack(np.meshgrid(np.linspace(-.60, -.30, 40), np.linspace(.80, 1.0, 30), indexing='ij'), -1).reshape(-1, 2)
class Outer:
    P, N = staticmethod(A.P), staticmethod(A.N)
O = Outer(); go = np.stack(np.meshgrid(np.linspace(float(r_at(-3.10)), float(r_at(-3.499)) + .12, 60), np.linspace(.80, 1.0, 30), indexing='ij'), -1).reshape(-1, 2)


def put(S, pts, off=0.):
    """Photo pixels (lamp close-up) to places on a surface sunk by `off`."""
    a = np.asarray(pts, float)[:, :2]; return land(lambda p, q: S.P(p, q, off), gi if S is I else go, 'D', px2('D9', a), n=16)


def patch(name, S, pts, off, mat, rad=0., hem=.004, r=.0010, step=.008, clip=None):
    q = put(S, pts, off); q = even(fillet(q, rad, 5) if rad else q, .004); return add(name, panel(S.P, S.N, [q], gap=0., step=step, edge=.003, off=off, hem=hem, r=r), mat)


def rod(name, S, pts, h, off, mat, step=.004, r=None, tilt=0.):
    """A bar whose thickness follows the photo: points are (x, y, width px)."""
    a = np.asarray(pts, float); q = put(S, a, off); P, n = S.P(q[:, 0], q[:, 1], off), S.N(q[:, 0], q[:, 1]); w = a[:len(q), 2] * .00052; t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = np.linspace(0, t[-1], max(6, int(t[-1] / step))); Q = np.concatenate([P, n, w[:, None]], 1); Q = np.stack([np.interp(f, t, Q[:, i]) for i in range(7)], -1); n = unit(Q[:, 3:6] + [0, 0, tilt]); ref = Q[:, 6].max(); return add(name, both(bar(Q[:, :3], n, ref, h, r, scale=np.stack([Q[:, 6] / ref, np.ones(len(Q))], -1))), mat)


def build(M):
    import rear
    r0 = lambda q: rz(q); rz = back.rz
    out = np.concatenate([rz(lamp_top), rz(lamp_front)[1:], rz(lamp_low)[1:]]); edge = K.P(lid_side_up[:, 0], lid_side_up[:, 1])      # outer part: the body side of the boot gap closes it
    inn = np.concatenate([L0['lid_lamp_up'][::4][:, 1:], L0['lid_lamp'][::4][1:-1][:, 1:]]); inn = inn if True else inn
    for n, S, l, dp in (('Outer', O, out, .052), ('Inner', I, inn, .040)):
        l = even(fillet(even(l, .006), .010, 5), .004); kw = dict(P=S.P, N=S.N)
        add(f'Tail_Cover_{n}', panel(loops=[l], gap=.0046, step=.008, hem=.008, r=.0038, off=.0006, **kw), M['tail_cover']); a, b = S.P(l[:, 0], l[:, 1], -.004), S.P(*inset(l, .010).T, -dp); m = len(l); l2 = inset(l, .003); a = S.P(l2[:, 0], l2[:, 1], -.004)
        add(f'Tail_Wall_{n}', both(Mesh(np.concatenate([a, b]), [(i, (i + 1) % m, m + (i + 1) % m, m + i) for i in range(m)])), M['housing']); add(f'Tail_Back_{n}', panel(loops=[l], gap=.004, step=.012, hem=0, off=-dp + .002, **kw), M['housing'])
        add(f'Tail_Rim_{n}', panel(loops=[l, inset(l, .0075)], gap=.0052, step=.004, hem=0, off=-.0018, **kw), M['gloss'])
    # ---- outer part
    rod('Tail_Bar_Outer', O, [(463, 259, 32), (520, 260, 32), (600, 261, 31), (660, 261, 30), (700, 259, 26), (722, 253, 17), (736, 247, 6)], .016, -.010, M['bright'], r=.0055, tilt=.35)
    patch('Tail_Red_Outer', O, [(463, 279), (560, 280), (660, 281), (712, 273), (742, 250), (775, 218), (808, 190), (893, 184), (880, 240), (868, 300), (862, 318), (760, 319), (640, 317), (463, 316)], -.016, M['tail_red'], .004, step=.006)
    patch('Tail_Grey_Outer', O, [(472, 324), (640, 326), (690, 333), (758, 362), (640, 362), (480, 360)], -.016, M['tail_grey'], .004, step=.006); rod('Tail_Grey_Edge', O, [(460, 319, 5), (560, 319, 5), (640, 321, 6), (690, 329, 6), (725, 344, 5), (760, 362, 3)], .006, -.010, M['brow'], r=.0008)
    patch('Tail_Red_Low', O, [(735, 325), (860, 322), (884, 366), (815, 367), (780, 358)], -.016, M['tail_red'], .003, step=.006); patch('Tail_Bar_Low', O, [(484, 382), (650, 382), (800, 381), (898, 379), (922, 404), (760, 408), (490, 407)], -.017, M['tail_smoke'], .003, step=.006)
    patch('Tail_Top_Outer', O, [(520, 184), (640, 180), (800, 180), (762, 212), (735, 236), (540, 238)], -.026, M['tail_smoke'], .006, step=.006); [patch(f'Tail_Cup_{i}', O, [(x, 190), (x + 52, 188), (x + 46, 226), (x + 6, 228)], -.020, M['tail_smoke'], .008, step=.005) for i, x in enumerate((556, 622, 688))]
    patch('Tail_End', O, [(905, 180), (1000, 170), (1100, 150), (1185, 142), (1215, 160), (1208, 215), (1150, 312), (1080, 398), (980, 405), (925, 392), (885, 330), (888, 250)], -.010, M['gloss'], .008, hem=.02, r=.004)
    patch('Tail_End_Step', O, [(1085, 178), (1192, 172), (1206, 205), (1158, 292), (1098, 366), (1042, 318), (1054, 238)], -.0045, M['gloss'], .010, hem=.006, r=.003)
    for i, (a, b) in enumerate((((1077, 213), (1183, 200)), ((1068, 243), (1190, 224)), ((1059, 273), (1172, 255)), ((1050, 303), (1152, 288)))): rod(f'Tail_Fin_{i}', O, [(*a, 4), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 9), (*b, 5)], .006, -.0015, M['chrome'], r=.0012, tilt=.4)
    # ---- inner part, on the lid
    rod('Tail_Bar_Inner', I, [(92, 246, 8), (130, 250, 22), (200, 254, 26), (300, 257, 29), (412, 258, 31)], .016, -.009, M['bright'], r=.0055, tilt=.35)
    patch('Tail_Red_Inner', I, [(128, 266), (260, 273), (412, 277), (412, 314), (320, 310), (236, 304)], -.014, M['tail_red'], .003, step=.006); patch('Tail_Grey_Inner', I, [(246, 310), (330, 314), (414, 318), (420, 356), (350, 346)], -.014, M['tail_grey'], .003, step=.006); patch('Tail_Low_Inner', I, [(366, 356), (424, 362), (430, 394)], -.016, M['tail_smoke'], .002, step=.006)
    patch('Tail_Top_Inner', I, [(150, 196), (260, 188), (412, 184), (412, 232), (280, 230), (130, 226)], -.024, M['tail_smoke'], .004, step=.006); [rod(f'Tail_Rib_{i}', I, [(x, 200, 7), (x + 22, 222, 7)], .008, -.012, M['reflector'], r=.001) for i, x in enumerate((164, 188, 212, 236, 258))]
