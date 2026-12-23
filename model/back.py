"""Boot lid, rear bumper, lower valance with its bright strip, reflectors, plate and plain badge."""
from kit import *
from cuts import *

rz = lambda q: np.c_[q[:, 1], q[:, 0] + np.interp(q[:, 1], K.g, K.zE)]
def rcut(name, k='D', smooth=1.6, part=slice(None)):
    X = C2[name][part]; r, z, _ = to_rd(X); return sm(onto(A.P, np.stack([r, z], -1), k, pixels(k, X)), smooth)
def cen(q): q = np.array(q); q[np.abs(q[:, 0] - RMAX) < .004, 0] = RMAX; return q
side_l = rcut('lid_side_low'); low_l = cen(rcut('lid_low')); low_l[0, 0] = RMAX; foot_b = sm(join_(side_l[1:-3], low_l[::-1][3:]), 2.6)          # the foot of the lid, found once on the bumper's skin so both sides of the gap agree
FOOT = A.P(*foot_b.T); i_ = int(np.argmin(np.abs(FOOT[:, 1] + .50))); EDGES['lid_side_low'], EDGES['lid_low'] = FOOT[:i_ + 1], FOOT[i_:][::-1]
TOP, FACE, LOW = lid_sheets(False, EDGES)
yl = -EDGES['lid_lip'][:, 1]; ZLIP = lambda y: np.interp(np.abs(y), yl, EDGES['lid_lip'][:, 2]); XLIP = lambda y: np.interp(np.abs(y), yl, EDGES['lid_lip'][:, 0])
yo = -C2['overhang'][:, 1]; ZOV = lambda y: np.interp(np.abs(y), yo, C2['overhang'][:, 2])


class Lid:
    """The boot lid as one sheet over (y, t): t > 0 runs forward over the top, t < 0 down the face, under the overhang and down to the foot."""
    def deep(self, y): y = np.abs(y); z = ZOV(y); return np.maximum(LOW(z, y) - FACE(z, y), 0) * (1 - ease(.27, .325, y)) + 1e-4
    def marks(self, y): h = ZLIP(y) - ZOV(y); d = self.deep(y); return h, d
    def raw(self, y, t):
        y, t = np.broadcast_arrays(np.asarray(y, float), np.asarray(t, float)); sh = y.shape; y, t = y.ravel(), t.ravel(); h, d = self.marks(y); X = np.zeros((len(y), 3)); X[:, 1] = y; a = t >= 0; b = (t < 0) & (t > -h); c = (t <= -h) & (t > -h - d); e = t <= -h - d
        X[a, 0] = XLIP(y[a]) + t[a]; X[a, 2] = TOP(X[a, 0], y[a])
        z = ZLIP(y) + t; X[b, 0] = FACE(z[b], y[b]); X[b, 2] = z[b]
        X[c, 0] = FACE(ZOV(y[c]), y[c]) + (-t[c] - h[c]); X[c, 2] = ZOV(y[c])
        z = ZOV(y) + (t + h + d); X[e, 0] = LOW(z[e], y[e]); X[e, 2] = z[e]; return X.reshape(sh + (3,))
    def P(self, y, t, off=0.):
        y, t = np.broadcast_arrays(np.asarray(y, float), np.asarray(t, float)); sh = y.shape; y, t = y.ravel(), t.ravel(); X = self.raw(y, t); h, d = self.marks(y)
        for c, e in ((0 * y, .0036), (-h, .0022), (-h - d, .0022)):
            k = np.nonzero(np.abs(t - c) < 3.2 * e)[0]
            if len(k): f = np.linspace(-1.6, 1.6, 7); g = np.exp(-f * f); g /= g.sum(); fade = np.clip(3.2 - np.abs(t[k] - c[k]) / e, 0, 1)[:, None]; m = sum(gi * self.raw(y[k], t[k] + fi * e) for gi, fi in zip(g, f)); X[k] = X[k] * (1 - fade) + m * fade
        if off: X = X + self.N(y, t) * off
        return X.reshape(sh + (3,))
    def N(self, y, t, h=.0010):
        n = np.cross(self.P(y + h, t) - self.P(y - h, t), self.P(y, t + h) - self.P(y, t - h)); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12); up = np.asarray(t) > 0; o = np.where(up[..., None], [0, 0, 1.], [-1., 0, -.2]); return n * np.sign((n * o).sum(-1, keepdims=True))
    def yt(self, X, part):
        X = np.atleast_2d(X); y = -np.abs(X[:, 1]); h, d = self.marks(y); t = X[:, 0] - XLIP(y) if part == 'top' else X[:, 2] - ZLIP(y) if part == 'face' else X[:, 2] - ZOV(y) - h - d; return np.stack([y, t], -1)
    def cut(self, name, part, k='D'): X = C2[name]; return sm(onto(self.P, self.yt(X, part), k, pixels(k, X)), 1.4)


L = Lid()
def ctr(q): q = np.array(q); q = q[q[:, 0] < -.006]; e = q[0] if abs(q[0, 0]) < abs(q[-1, 0]) else q[-1]; c = [[0., e[1]]]; return np.vstack([c, q]) if abs(q[0, 0]) < abs(q[-1, 0]) else np.vstack([q, c])
def side_yt(X): t, f = L.yt(X, 'top'), L.yt(X, 'face'); return np.where((X[:, 0] > XLIP(X[:, 1]))[:, None], t, f)
g_low, l_up, l_low = ctr(L.cut('glass2_low', 'top')), L.cut('lid_lamp_up', 'face'), L.cut('lid_lamp', 'low'); s_edge = sm(side_yt(np.concatenate([EDGES['lid_side_up'], EDGES['lid_side_top'][1:]])), 1.0, .004); foot_l = L.yt(FOOT, 'low'); foot_l[-1, 0] = 0.
tip = (l_up[0] + l_low[-1]) / 2; lid_loop = join_(g_low, s_edge[::-1][1:], l_up[::-1][1:-1], [tip], l_low[::-1][1:], foot_l)

val, val_low, b_low = cen(rcut('valance')), cen(rcut('valance_low')), rcut('bumper2_low'); val[0, 0] = val_low[0, 0] = RMAX
def hitD(crop, pts): h = A.hit(px2(crop, pts)); return h[~np.isnan(h[:, 0])]
val_end = hitD('D8', [(980, 262), (1040, 325), (1080, 370), (1112, 402)]); val = np.vstack([val[val[:, 0] > val_end[0, 0] + .01], val_end])
foot2 = hitD('D6', [(78, 668), (150, 664), (230, 659), (308, 654)]); arch_b = rz(bump_arch); arch_b = arch_b[arch_b[:, 1] > foot2[-1, 1] + .004]
lamp_l = rz(lamp_low)
val = sm(val, 1.8); bump_loop = join_(rz(seam2)[::-1], lamp_l[1:], foot_b, val, foot2[1:], arch_b)
val_loop = join_(val, hitD('D8', [(1000, 413), (850, 420), (720, 421), (600, 415), (450, 407), (300, 395)]), val_low[::-1][val_low[::-1][:, 0] > hitD('D8', [(300, 395)])[0, 0] + .01])
skb = dict(P=A.P, N=A.N)


def strip2(uvw, h, off=0., crop=None, r=None, k=2., tilt=0., step=.004, wide=1.):
    """A bright bar over the bumper skin behind photo-D pixels (x, y, width px)."""
    a = np.asarray(uvw, float); uv = px2(crop, a[:, :2]) if crop else a[:, :2]; q = A.hit(uv, off=off); ok = ~np.isnan(q[:, 0]); q = q[ok]; P, n = A.P(q[:, 0], q[:, 1], off), A.N(q[:, 0], q[:, 1]); w = a[ok, 2]; t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = np.linspace(0, t[-1], max(8, int(t[-1] / step))); Q = np.concatenate([P, n, w[:, None]], 1); Q = np.stack([np.interp(f, t, Q[:, i]) for i in range(7)], -1)
    s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(k * .006, s[:, None] / 2.5), 1e-5)) ** 2); Q = (g @ Q) / g.sum(1, keepdims=True); n = unit(Q[:, 3:6]); n = unit(n + np.array([0, 0, tilt])); return Q[:, :3], n, Q[:, 6] * wide


_t = np.linspace(-.35, math.pi + .35, 160)
def ringz(rad): return np.c_[r_at(HUB2[0] + rad * np.cos(_t)), HUB2[1] + rad * np.sin(_t)]
ARCHZ = [(ringz(RF2 - .008), .010), (ringz(RF2 - .020), .006)]


def build(M):
    c0 = np.linspace(-.72, 0, 200); h, d = L.marks(c0); rows = [(np.c_[c0, 0 * c0], .009), (np.c_[c0, -h], .004), (np.c_[c0, -h - d], .004)]
    cr = np.interp(np.abs(c0), -C2['lid_crease'][:, 1], C2['lid_crease'][:, 2]); rows.append((np.c_[c0, cr - ZOV(c0) - h - d], .006))
    add('Boot_Lid', panel(L.P, L.N, [lid_loop], gap=.0062, step=.0085, edge=.004, rows=rows, centre=0., hem=.013), M['paint'])
    g = np.linspace(A.shelf[0][0], RMAX, 200); add('Rear_Bumper', panel(loops=[bump_loop], gap=.0054, step=.0085, rows=[(np.c_[g, A.zsh(g)], .007)] + [(np.c_[A.facets[0], q], .005) for q in A.facets[1:]], lines=ARCHZ, centre=RMAX, **skb), M['paint'])
    add('Rear_Valance', panel(loops=[val_loop], gap=.0015, step=.012, off=-.004, centre=RMAX, hem=.06, r=.004, **skb), M['satin'])
