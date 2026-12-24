"""The car's outer skin as two smooth surfaces, fitted to what was measured in the photos.
Belt: side, corner and nose; a plan outline Q(s) pushed in or out by d(s, z). Bonnet: a height z = h(x, |y|).
Sharp style lines are separate terms, so everything between them stays smooth and reflects cleanly."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); MATCH = os.path.join(HERE, '..', 'match'); sys.path.insert(0, MATCH)
from solve import rot, project, SIZE
from trace import px, ONLY_A, T, FAR, curves

SIZE.update(D=(4096, 2304), E=(1920, 1079))
S = json.load(open(os.path.join(MATCH, 'solved.json'))); CAM = {k: np.array(v) for k, v in S['cams'].items()}
C3 = {k: np.array(v) for k, v in json.load(open(os.path.join(MATCH, 'curves.json'))).items()}
PT = {k: np.array(v) for k, v in S['points'].items()}


def ray(k, uv):
    c = CAM[k]; f = np.exp(c[6]) * SIZE[k][0]; uv = np.atleast_2d(np.asarray(uv, float))
    d = np.stack([(uv[:, 0] - SIZE[k][0] / 2) / f, -(uv[:, 1] - SIZE[k][1] / 2) / f, np.ones(len(uv))], -1) @ rot(c[3:6])
    return c[:3], d / np.linalg.norm(d, axis=1, keepdims=True)


def bs(u, n, der=0):
    """Values (or derivatives) of n uniform cubic B-splines over 0..1."""
    m = n - 3; t = np.clip(np.asarray(u, float), -.5, 1.5) * m; k = np.clip(np.floor(t), 0, m - 1).astype(int); x = t - k
    if der == 0: w = [(1 - x) ** 3 / 6, (3 * x ** 3 - 6 * x ** 2 + 4) / 6, (-3 * x ** 3 + 3 * x ** 2 + 3 * x + 1) / 6, x ** 3 / 6]
    else: w = [v * m for v in (-(1 - x) ** 2 / 2, (9 * x ** 2 - 12 * x) / 6, (-9 * x ** 2 + 6 * x + 3) / 6, x ** 2 / 2)]
    B = np.zeros((len(x), n))
    for i in range(4): B[np.arange(len(x)), k + i] = w[i]
    return B


def soft(u, r): return (u + np.sqrt(u * u + r * r)) / 2                       # a rounded ramp: 0 on one side, u on the other
def ease(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * t * (t * (6 * t - 15) + 10)


class Tensor:
    """Smooth sheet over a rectangle, plus style lines whose strength varies along the first direction."""
    def __init__(self, lo, hi, nu, nv, lines=()):
        self.lo, self.hi, self.nu, self.nv, self.lines = np.array(lo, float), np.array(hi, float), nu, nv, lines; self.c = None

    def rows(self, u, v):
        a, b = (u - self.lo[0]) / (self.hi[0] - self.lo[0]), (v - self.lo[1]) / (self.hi[1] - self.lo[1])
        A, B = bs(a, self.nu), bs(b, self.nv); out = [(A[:, :, None] * B[:, None, :]).reshape(len(a), -1)]
        for ln in self.lines: out.append(bs(ln['along'](u, v), ln['n']) * ln['ramp'](u, v)[:, None])
        return np.concatenate(out, 1)

    def fit(self, u, v, d, w, fair=(1., 1.), extra=None, ease_u=None):
        A = self.rows(u, v) * w[:, None]; b = d * w; R = []; nl = self.nu * self.nv; tot = A.shape[1]
        I = np.arange(nl).reshape(self.nu, self.nv)
        def reg(ix, co, k):
            M = np.zeros((ix[0].size, tot)); 
            for i, c in zip(ix, co): M[np.arange(i.size), i.ravel()] += c * k * (1 if ease_u is None or ix[0].ndim < 2 else np.mean([ease_u[q // self.nv] for q in ix], 0).ravel())          # ease_u: some stretches may be looser than others
            R.append(M)
        for co, kk in (((1, -2, 1), .25), ((-1, 3, -3, 1), 1.)):
            m = len(co) - 1
            reg([I[j:self.nu - m + j] for j in range(m + 1)], co, fair[0] * kk); reg([I[:, j:self.nv - m + j] for j in range(m + 1)], co, fair[1] * kk)
        o = nl
        for ln in self.lines:
            i = o + np.arange(ln['n']); reg([i[:-2], i[1:-1], i[2:]], (1, -2, 1), ln.get('fair', .05)); reg([i], (1,), ln.get('small', .0005)); o += ln['n']
        R = np.concatenate(R); A2, b2 = [A, R], [b, np.zeros(len(R))]
        if extra: A2.append(extra[0]); b2.append(extra[1])
        self.c = np.linalg.lstsq(np.concatenate(A2), np.concatenate(b2), rcond=None)[0]
        return A @ self.c / w - d

    def __call__(self, u, v):
        u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); return (self.rows(u.ravel(), v.ravel()) @ self.c).reshape(u.shape) if u.size else np.zeros(u.shape)


# ------------------------------------------------------------------ the plan outline, seen from above
PLAN = np.array([(-1.20, .866), (-.80, .868), (-.45, .869), (-.10, .872), (.15, .870), (.35, .856), (.50, .818), (.625, .775), (.728, .708), (.808, .620), (.855, .515), (.884, .400), (.908, .235), (.920, .08), (.920, -.08)])


def _plan():
    n = 14; P = PLAN; t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t /= t[-1]
    for _ in range(12):
        B = bs(t, n); D = np.diff(np.eye(n), 3, axis=0) * .006; c = np.linalg.lstsq(np.vstack([B, D]), np.vstack([P, np.zeros((len(D), 2))]), rcond=None)[0]
        f = np.linspace(0, 1, 2000); G = bs(f, n) @ c; t = f[((G[None] - P[:, None]) ** 2).sum(-1).argmin(1)]
    f = np.linspace(0, 1, 60000); G = bs(f, n) @ c; k = np.argmax(G[:, 1] < 0); G = G[:k]; G[:, 1] *= -1
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=1))]); q = np.linspace(0, s[-1], 32000)
    G = np.stack([np.interp(q, s, G[:, i]) for i in (0, 1)], -1); d = np.gradient(G, q, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True)
    return q, G, np.stack([d[:, 1], -d[:, 0]], -1)


QS, QP, QN = _plan()
if QN[0, 1] > 0: QN = -QN
SMAX = QS[-1]


def plan(s):
    """Outline point and outward direction; past the centre line it continues as the mirror image."""
    s = np.asarray(s, float); far = s > SMAX; q = np.where(far, 2 * SMAX - s, s)
    P = np.stack([np.interp(q, QS, QP[:, i]) for i in (0, 1)], -1); N = np.stack([np.interp(q, QS, QN[:, i]) for i in (0, 1)], -1)
    sg = np.where(far, -1, 1); P[..., 1] *= sg; N[..., 1] *= sg; return P, N


def to_sd(X):
    """Where a point sits: s along the outline, z, and the distance d outside it. The right side only (y <= 0)."""
    X = np.atleast_2d(X); i = np.concatenate([((X[c:c + 4000, None, :2] - QP[None, ::80]) ** 2).sum(-1).argmin(1) for c in range(0, len(X), 4000)] or [np.zeros(0, int)]) * 80; s = QS[i]
    for _ in range(4):
        P, N = plan(s); T = np.stack([-N[:, 1], N[:, 0]], -1); T *= np.sign((T * (plan(np.minimum(s + 1e-3, SMAX))[0] - plan(np.minimum(s + 1e-3, SMAX) - 2e-3)[0])).sum(1))[:, None]
        s = np.clip(s + ((X[:, :2] - P) * T).sum(1) * .9, 0, SMAX)
    P, N = plan(s); return s, X[:, 2], ((X[:, :2] - P) * N).sum(1)


SZ = (.14, 1.06)
FAIR = (30., 45.)                                                            # stiffness along the car and up it
def HOLD(n): h = np.zeros((10, n)); h[:, -10:] = np.diag([25.] * 6 + [12.] * 4); return h     # the shoulder line keeps a steady strength along the wing


RF, RA = .468, .398                                                          # radius of the flare line, and of the wheel arch


def seen(p): p = np.asarray(p, float); return np.stack([p[:, 0] / 2 / .496 + 1330, (p[:, 1] / 2 + 60) / .496 + 560], -1)      # overlay picture to photo pixels
SEAM_A = seen([(325, 70), (335, 92), (355, 112), (385, 124), (440, 142), (500, 163), (560, 184), (620, 205), (670, 222), (720, 245), (770, 270), (820, 298), (870, 326), (905, 348), (920, 358)])      # bonnet to wing
SHOULDER_A = seen([(4, 118), (100, 141), (175, 159), (250, 181), (325, 208), (400, 234), (475, 259), (550, 283), (620, 304), (690, 325)])


class Belt:
    def __init__(self):
        self.nose = (np.array([0, SMAX]), np.array([.62, .60])); self.top = (np.array([0, SMAX]), np.array([.68, .663])); w = to_sd(C3['wing_crease']); o = np.argsort(w[0]); self.shoulder = (w[0][o], w[1][o]); self.t = None

    def zc(self, s): return np.interp(s, *self.nose)
    def zg(self, s): return np.maximum(np.interp(s, *self.top), self.zc(s) + .004)
    def zs(self, s):
        a, b = self.shoulder; k = (b[-1] - b[-12]) / (a[-1] - a[-12]); k0 = (b[12] - b[0]) / (a[12] - a[0])
        return np.where(s > a[-1], b[-1] + k * (s - a[-1]), np.where(s < a[0], b[0] + k0 * (s - a[0]), np.interp(s, a, b)))

    def make(self):
        s_f0, s_f1 = to_sd([[.40, -.83, .6], [.62, -.74, .6]])[0]; sh1 = self.shoulder[0][-1]
        x = lambda s: plan(s)[0][..., 0]
        lines = [dict(n=7, along=lambda s, z: (s - s_f0) / (SMAX - s_f0), ramp=lambda s, z: (soft(z - self.zc(s), .0035) - soft(z - self.zg(s), .016)) * ease(s_f0, s_f1, s), fair=4., small=.6),
                 dict(n=6, along=lambda s, z: s / sh1, ramp=lambda s, z: soft(z - self.zs(s), .012) * (1 - ease(sh1 - .12, sh1 + .06, s)), fair=4., small=.6),
                 dict(n=4, along=lambda s, z: np.clip(s / sh1, 0, 1), ramp=lambda s, z: soft(RF - np.hypot(x(s), z - .308), .010) * (1 - ease(RF + .05, RF + .15, x(s))) * (x(s) > -.8), fair=4., small=.6)]
        return Tensor((0, SZ[0]), (SMAX, SZ[1]), 22, 15, lines)

    def fit(self, data):
        X = np.concatenate([d[0] for d in data]); w = np.concatenate([np.full(len(d[0]), 1 / d[1] / np.sqrt(len(d[0]))) for d in data])
        s, z, d = to_sd(X); d = d - self.extra(s, z); self.t = self.make(); eps = np.full(24, SMAX); zz = np.linspace(*SZ, 24)
        A = self.t.rows(eps, zz) - self.t.rows(eps - .06, zz)                 # flat across the centre line
        r = self.t.fit(s, z, d, w, FAIR, (np.vstack([A * 300, HOLD(A.shape[1])]), np.r_[np.zeros(24), np.full(6, -.45 * 25), np.zeros(4)])); k = 0
        for q in data: print(f'   {q[2]:14s} off by {np.sqrt(np.mean(r[k:k + len(q[0])] ** 2)) * 1000:5.1f} mm, most {np.abs(r[k:k + len(q[0])]).max() * 1000:5.1f}'); k += len(q[0])

    def d(self, s, z):
        s = np.where(np.asarray(s) > SMAX, 2 * SMAX - np.asarray(s), s); return self.t(s, z) + self.extra(s, z)

    def extra(self, s, z): return self.blade(s, z) + self.band(s, z) + self.ledge(s, z) + self.roll(s, z)

    def band(self, s, z):
        """The ring round the wheel arch: a small rounded step out, then a face that turns in towards the tyre."""
        s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); x = plan(s)[0][..., 0]; r = np.hypot(x, z - .308); u = np.clip((RF - r) / .016, 0, 1); return -.0211 * np.tanh(soft(RF - r - .014, .004) / .088) * (np.abs(x) < .6)

    def ledge(self, s, z):
        """The shoulder line: a crisp edge with a narrow undercut below it, dying away before the lamp."""
        s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); sh1 = self.shoulder[0][-1]; h = z - self.zs(s); A = .0060 * (1 - ease(sh1 - .42, sh1 + .03, s)) * ease(.37, .66, s); w = .020
        t = np.clip(h / w + 1, 0, 1); return A * t * t * (3 - 2 * t) * np.exp(-np.maximum(h, 0) / .045)

    def roll(self, s, z):
        """The wing's top edge turns over towards the bonnet."""
        if self.seam is None: return 0.
        s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); a, b = self.seam; e = np.interp(s, a, b); on = ease(a[0] - .06, a[0] + .10, s) * (1 - ease(a[-1] - .10, a[-1], s)); return -13. * soft(np.minimum(z - e, .012) + .028, .006) ** 2 * on
    seam = None

    def blade(self, s, z):
        if not hasattr(self, 'up'):
            f = lambda n: (lambda q: np.polyfit(q[0], q[1], 2))(to_sd(C3[n])); self.up, self.dn = f('arrow_up'), f('arrow_down'); self.s_tip = float(to_sd(PT['arrow_tip'])[0][0]); self.s_door = float(to_sd(PT['arrow_top'])[0][0])
        s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); u = np.clip((self.s_tip - s) / (self.s_tip - self.s_door), 0, 1.6); tip = float(to_sd(PT['arrow_tip'])[1][0])
        q = np.minimum(u, 1); back = np.minimum(s, self.s_door); up = np.where(u >= 1, np.polyval(self.up, self.s_door) + (self.s_door - back) * .06, tip + (np.polyval(self.up, s) - tip)); dn = np.where(u >= 1, np.polyval(self.dn, self.s_door) + (self.s_door - back) * .06, np.polyval(self.dn, s))
        w = np.maximum(up - dn, 1e-4); t = (up - z) / w; r = .0022 / np.maximum(w, .004); ramp = soft(t, r) - soft(t - 1, r); fall = np.exp(-(np.maximum(dn - z, 0) / .10) ** 2)
        return np.where(u > 0, .20 * w * ramp * fall, 0.) * ease(0, .45, u)
    def P(self, s, z, off=0.):
        s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); P, N = plan(s); return np.concatenate([P + N * (self.d(s, z) + off)[..., None], z[..., None]], -1)

    def N(self, s, z, h=.0015):
        a = self.P(s + h, z) - self.P(s - h, z); b = self.P(s, z + h) - self.P(s, z - h); n = np.cross(a, b); n /= np.linalg.norm(n, axis=-1, keepdims=True)
        o = plan(s)[1]; return n * np.sign((n[..., :2] * o).sum(-1, keepdims=True))

    def hit(self, uv, k='A', off=0., lo=2.0, hi=7.5):
        """Where lines of sight from a photo first meet the skin (right side): s, z. nan if they miss."""
        o, D = ray(k, uv); t = np.linspace(lo, hi, 180); out = np.full((len(D), 2), np.nan); n = len(D)
        def gap(tt, DD): X = o + DD * tt[:, None]; s, z, d = to_sd(X); ok = (z > SZ[0]) & (z < SZ[1]) & (X[:, 1] < .02); return np.where(ok, d - off - self.d(s, np.clip(z, *SZ)), 1.), s, z
        for c in range(0, n, 60):
            DD = D[c:c + 60]; m = len(DD); g = gap(np.tile(t, m), np.repeat(DD, len(t), 0))[0].reshape(m, -1); x = (g[:, :-1] > 0) & (g[:, 1:] <= 0); has = x.any(1)
            if not has.any(): continue
            j = x.argmax(1)[has]; a, b, DD = t[j], t[j + 1], DD[has]
            for _ in range(18): mid = (a + b) / 2; q = gap(mid, DD); far = q[0] > 0; a, b = np.where(far, mid, a), np.where(far, b, mid)
            out[np.nonzero(has)[0] + c] = np.stack([q[1], q[2]], -1)
        return out


LOW = np.concatenate([px('A1', [(160, 203), (170, 222), (200, 280), (240, 350), (290, 430), (340, 490), (390, 540), (440, 570), (500, 592), (600, 610), (700, 620), (800, 632), (900, 640), (1000, 648), (1100, 652)]),
                      px('A7', [(308, 668), (450, 640), (520, 645), (600, 650), (700, 652), (800, 650), (900, 646), (1000, 642)]), px('A2', [(400, 612), (600, 598), (690, 588)])])      # lower edge of the lamp, then of the grille


def build_belt(verbose=True):
    B = Belt(); g = PT
    P3 = lambda *a: np.array(a, float)
    data = [(P3(g['lamp_outer']), .003, 'lamp outer'), (P3(g['bonnet_lamp']), .003, 'bonnet to lamp'), (P3(g['lamp_tip']), .004, 'lamp tip'), (P3(g['lamp_bottom']), .003, 'lamp bottom'),
            (P3(g['chrome_low']), .004, 'chrome end'), (P3(g['bonnet_inner']), .006, 'bonnet inner'), (P3(g['bumper_arch']), .004, 'bumper at arch'),
            (C3['bonnet_side'][::4], .002, 'bonnet side'), (C3['lamp_top'][::8], .004, 'lamp top'), (C3['lamp_under'][::8], .004, 'lamp under'), (C3['wing_crease'][::4], .002, 'shoulder line'),
            (C3['door'][::4], .0025, 'door edge'), (C3['arch'][::3], .003, 'arch'), (C3['flare'][4:-4:3], .003, 'flare'), (C3['bumper_wing'][::8], .003, 'bumper to wing'),
            (P3((.862, -.02, .662), (.858, -.14, .662), (.848, -.26, .663), (.826, -.41, .667)), .004, 'grille low'),
            (P3((.850, -.02, .715), (.846, -.14, .715), (.836, -.26, .716), (.834, -.02, .772), (.830, -.14, .772), (.820, -.26, .773)), .004, 'grille face')]
    q = np.linspace(to_sd([[.52, -.80, .6]])[0][0], SMAX, 14); Q, N = plan(q); zc = np.interp(q, [q[0], q[-1]], [.64, .604])
    data.append((np.c_[Q, zc], .003, 'nose line'))
    for z, dd in ((.52, -.004), (.42, -.008), (.32, -.003), (.24, .003)): data.append((np.c_[Q + N * dd, np.full(14, z)], .005, f'nose at {z}'))
    q = np.linspace(to_sd([[.44, -.83, .4]])[0][0], q[0], 5); Q, N = plan(q)
    for z, dd in ((.40, -.012), (.26, -.022)): data.append((np.c_[Q + N * dd, np.full(5, z)], .008, f'side at {z}'))
    back = np.array([[x, -.858, z] for x in (-.95, -.75) for z in (.45, .60, .72)] + [[x, -.835, .30] for x in (-.95, -.75)]); data.append((back, .01, 'door'))
    near = curves()['nose_crease']['A']
    for it in range(4):
        if verbose and it == 3: print('belt')
        import io, contextlib
        with contextlib.redirect_stdout(sys.stdout if verbose and it == 3 else io.StringIO()): B.fit(data)
        h = B.hit(near); h = h[~np.isnan(h[:, 0])]; h = h[np.argsort(h[:, 0])]; o = np.polyfit((h[:, 0] - 1.6) / .5, h[:, 1], 4); a = np.linspace(h[0, 0], SMAX, 60); zz = np.polyval(o, (a - 1.6) / .5)
        B.nose = (np.r_[0, a], np.r_[zz[0], zz])
        h = B.hit(LOW); h = h[~np.isnan(h[:, 0])]; h = h[np.argsort(h[:, 0])]; k = np.linspace(h[0, 0], SMAX, 70); w = np.exp(-.5 * ((k[:, None] - h[None, :, 0]) / .045) ** 2) + 1e-9; B.top = (np.r_[0, k], np.r_[h[0, 1], (w @ h[:, 1]) / w.sum(1)])
        h = B.hit(SEAM_A); h = h[~np.isnan(h[:, 0])]; B.seam = (h[:, 0], h[:, 1]); h = B.hit(SHOULDER_A); h = h[~np.isnan(h[:, 0])]; k = np.polyfit(h[:, 0], h[:, 1], 3); k0 = np.linspace(h[0, 0], h[-1, 0], 40); B.shoulder = (k0, np.polyval(k, k0))
        data = [d if d[2] != 'nose line' else (np.c_[plan(a[::4])[0], zz[::4]], .003, 'nose line') for d in data]
    return B


def _front():
    """The bonnet's front edge as a smooth x(|y|): straight steps between traced points would show as stripes in the paint."""
    f = C3['bonnet_front']; g = np.linspace(0, .80, 4001); o = np.argsort(-f[:, 1]); x = np.interp(g, -f[o, 1], f[o, 0]); k = np.exp(-.5 * (np.arange(-450, 451) * .0002 / .022) ** 2); k /= k.sum(); return g, np.convolve(np.r_[x[450:0:-1], x, 2 * x[-1] - x[-2:-452:-1]], k, 'valid')


FRONT = _front()


class Bonnet:
    """z = h(x, |y|). The soft ridge runs from the windscreen pillar to the inner end of the lamp."""
    LO, HI = (-.42, -.12), (1.62, .84); XR = (-.42, .84)

    def __init__(self): self.ridge = (np.array([-.6, .79, 1.]), np.array([.588, .466, .447])); self.t = None
    def yr(self, x): return np.interp(x, *self.ridge)
    def follow(self):
        h = self.hit(RIDGE_A); h = h[~np.isnan(h[:, 0])]; k = np.polyfit(h[:, 0], np.abs(h[:, 1]), 2); x = np.linspace(h[:, 0].min(), h[:, 0].max(), 30); y = np.polyval(k, x); g = (y[1] - y[0]) / (x[1] - x[0]); self.ridge = (np.r_[x[0] - .3, x, x[-1] + .15], np.r_[y[0] - .3 * g, y, y[-1] + .15 * np.polyval(np.polyder(k), x[-1])])
    def warp(self, x, y):
        xf = np.interp(np.abs(y), *FRONT); return x + .34 * np.exp(np.minimum((x - xf) / .075, 1.2))
    def make(self):
        t = Tensor(self.LO, self.HI, 10, 7, [dict(n=6, along=lambda u, y: (u + .42) / 2.04, ramp=lambda u, y: soft(np.abs(y) - self.yr(self._x), .005), fair=.10, small=.03)]); rows = t.rows
        def warped(x, y): self._x = x; return rows(self.warp(x, y), y)
        t.rows = warped; return t
    edge = None

    def yi(self, x): return np.interp(x, [-.42, -.2, .1, .4, .65, .84], [.475, .432, .366, .288, .214, .150])          # the inner pair of creases, closing towards the badge

    def dome(self, x, y):
        """The raised middle of the bonnet: a crisp edge, then a shallow fall that eases back into the panel."""
        q = np.abs(y) - self.yi(x); return -.085 * (soft(q, .006) - soft(q - .06, .035)) * (1 - ease(.08, .34, q)) * ease(-.40, -.16, x) * (1 - ease(.60, .80, x))

    def h(self, x, y):
        x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); z = self.t(x, np.abs(y)) + self.dome(x, y)
        if self.edge is None: return z
        E, r = self.edge; q = np.stack([x.ravel(), -np.abs(y).ravel()], -1); out = np.zeros(len(q))
        for i in range(0, len(q), 4000):
            d2 = ((q[i:i + 4000, None] - E[None]) ** 2).sum(-1); w = np.exp(-(d2 - d2.min(1, keepdims=True)) / .055 ** 2); f = np.clip(np.sqrt(d2.min(1)) / .30, 0, 1)
            out[i:i + 4000] = (w * r).sum(1) / w.sum(1) * (1 - f) ** 2 * (1 + 2 * f)
        return z + out.reshape(z.shape)

    def settle(self, belt=None):
        side = C3['bonnet_side'] if belt is None else edge_line(belt); E = np.concatenate([side, C3['bonnet_front'][::-1][1::2]]); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]); f = np.arange(0, t[-1], .004); E = np.stack([np.interp(f, t, E[:, i]) for i in range(3)], -1); k = np.exp(-.5 * (np.arange(-24, 25) / 7.) ** 2); k /= k.sum()
        E = np.stack([np.convolve(np.r_[2 * E[0, i] - E[24:0:-1, i], E[:, i], 2 * E[-1, i] - E[-2:-26:-1, i]], k, 'valid') for i in range(3)], -1); r = E[:, 2] - self.h(E[:, 0], E[:, 1]); self.edge = (E[:, :2], np.convolve(np.pad(r, 24, 'edge'), k, 'valid'))
    def P(self, x, y, off=0.): x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); return np.stack([x, y, self.h(x, y) + off], -1)
    def N(self, x, y, e=.0015):
        gx, gy = (self.h(x + e, y) - self.h(x - e, y)) / (2 * e), (self.h(x, y + e) - self.h(x, y - e)) / (2 * e); n = np.stack([-gx, -gy, np.ones_like(gx)], -1); return n / np.linalg.norm(n, axis=-1, keepdims=True)

    def inside(self, X):
        """Over the bonnet itself: between the windscreen, its side edges and the grille."""
        y = np.abs(X[:, 1]); side = np.interp(X[:, 0], C3['bonnet_side'][:, 0], -C3['bonnet_side'][:, 1]); f = C3['bonnet_front']; o = np.argsort(-f[:, 1]); front = np.interp(y, -f[o, 1], f[o, 0])
        return (y < np.where(X[:, 0] < .467, side, 1)) & (X[:, 0] < front) & (X[:, 0] > REAR(y)) & (y < .74)

    def graze(self, k, uv):
        """The point on each line of sight that comes nearest to the bonnet from above."""
        o, D = ray(k, uv); out = []
        for DD in D:
            t = np.linspace(1.5, 8.5, 700); X = o + DD * t[:, None]; ok = self.inside(X)
            if not ok.any(): out.append([np.nan] * 3); continue
            X = X[ok]; out.append(X[np.argmin(X[:, 2] - self.h(X[:, 0], X[:, 1]))])
        return np.array(out)

    def hit(self, uv, k='A', side=-1):
        o, D = ray(k, uv); t = np.linspace(2., 8.5, 900); out = np.full((len(D), 3), np.nan)
        for i, DD in enumerate(D):
            X = o + DD * t[:, None]; ok = (X[:, 0] > self.XR[0]) & (X[:, 0] < self.XR[1]) & (np.abs(X[:, 1]) < self.HI[1]); g = np.where(ok, X[:, 2] - self.h(np.clip(X[:, 0], *self.XR), np.clip(X[:, 1], -.84, .84)), 1.); j = np.nonzero((g[:-1] > 0) & (g[1:] <= 0))[0]
            if len(j): q = g[j[0]] / (g[j[0]] - g[j[0] + 1]); out[i] = X[j[0]] * (1 - q) + X[j[0] + 1] * q
        return out


def edge_line(belt, n=60):
    """The seam between wing and bonnet in space, exactly where the photo shows it."""
    a, b = belt.seam; t = np.concatenate([[0], np.cumsum(np.hypot(np.diff(a), np.diff(b)))]); f = np.linspace(0, t[-1], n); q = np.stack([np.interp(f, t, a), np.interp(f, t, b)], -1); e = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(.022, e[:, None] / 2.5), 1e-5)) ** 2); q = (g @ q) / g.sum(1, keepdims=True); return belt.P(q[:, 0], q[:, 1])


def REAR(y): return -.335 + .050 * np.clip(np.abs(y) / .70, 0, 1.2) ** 2.2          # the edge by the windscreen, bowed back in the middle


EDGE_B = px('B1', [(330, 156), (400, 162), (500, 178), (600, 194), (700, 211), (800, 232), (900, 262), (1000, 306), (1060, 338)])   # top edge of the bonnet from the side
EDGE_A = np.concatenate([px('A14', [(1000, 78), (1100, 104), (1190, 133)]), px('A10', [(300, 18), (380, 90), (440, 150), (490, 215), (530, 278)])])  # its far edge in the angled photo
EDGE_A2 = px('A14', [(100, 79), (200, 73), (400, 69), (650, 61), (850, 56)])                                                  # the edge by the windscreen
EDGE_C = px('C1', [(330, 281), (400, 277), (500, 275), (600, 275), (690, 275)])
RIDGE_A = px('A14', [(60, 140), (150, 168), (250, 207), (350, 248), (450, 292), (520, 326), (600, 366), (680, 415)])


def build_bonnet(verbose=True, belt=None):
    B = Bonnet(); side, front = C3['bonnet_side'] if belt is None else edge_line(belt), C3['bonnet_front']; data = [(side[::3], .0015, 'side edge'), (front[::3], .002, 'front edge')]; m = [1, -1, 1]
    def fit(rows):
        X = np.concatenate([r[0] for r in rows]); w = np.concatenate([np.full(len(r[0]), 1 / r[1] / np.sqrt(len(r[0]))) for r in rows]); B.t = B.make()
        x = np.linspace(-.40, .80, 16); sym = B.t.rows(x, np.full(16, .06)) - B.t.rows(x, np.full(16, -.06)); hold = np.zeros((6, sym.shape[1])); hold[:, -6:] = np.eye(6) * 40; r = B.t.fit(X[:, 0], np.abs(X[:, 1]), X[:, 2], w, (30., 30.), (np.vstack([sym * 300, hold]), np.r_[np.zeros(16), np.full(6, -.16 * 40)])); k = 0
        if fit.say:
            print('bonnet')
            for q in rows: print(f'   {q[2]:14s} off by {np.sqrt(np.mean(r[k:k + len(q[0])] ** 2)) * 1000:5.1f} mm, most {np.abs(r[k:k + len(q[0])]).max() * 1000:5.1f}'); k += len(q[0])
    fit.say = False; g = np.array([(x, y) for x in np.linspace(-.3, .74, 9) for y in np.linspace(0, .52, 5)]); zc = np.interp(g[:, 0], [-.33, -.1, .15, .27, .39, .52, .64, .74], [1.028, 1.012, .990, .975, .957, .934, .906, .868]); crown = (np.c_[g, zc - .025 * (g[:, 1] / .6) ** 2], .006, 'start'); fit(data + [crown])
    for it in range(8):
        rows = list(data) + [(crown[0], .005, 'start')]
        for k, uv, w, n in (('A', EDGE_A, .012, 'far edge'), ('A', EDGE_A2, .008, 'screen edge')):
            g = B.graze(k, uv); g = g[~np.isnan(g[:, 0])]
            if len(g): rows.append((g * [1, 1, 1], w, n))
        if it in (3, 5): B.follow()
        fit.say = verbose and it == 7; fit(rows)
    B.settle(belt); return B


if __name__ == '__main__':
    B = build_belt(); print('strength of the nose, shoulder and flare lines', np.round(B.t.c[-17:], 2)); print('outline length', round(SMAX, 3), 'nose line z', np.round(B.zc(np.linspace(1.2, SMAX, 6)), 3))
    # how far the skin's edges land from the same edges in the photo, on both sides of the car
    from curves3d import to_line
    for k, s0, sg, tr in (('near', 1.35, 1, curves()['nose_crease']['A']), ('far', 1.45, -1, curves()['nose_crease']['A*'])):
        a = np.linspace(s0, SMAX, 200); L = project(CAM['A'], B.P(a, B.zc(a)) * [1, sg, 1], SIZE['A']); e = np.linalg.norm(to_line(tr, L), axis=1); print('nose line', k, np.round(e, 1))
    zz = np.linspace(.2, .66, 24); a = np.linspace(.9, SMAX, 400)
    print('far edge of the nose in the photo', [(round(z, 2), int(project(CAM['A'], B.P(a, z) * [1, -1, 1], SIZE['A'])[:, 0].max())) for z in (.62, .55, .45, .3, .24)], 'wanted 3770, 3773, 3745, 3772')
    H = build_bonnet(); print('height on the centre line', [(x, round(float(H.h(np.array(x), np.array(0.))), 3)) for x in (-.33, -.1, .2, .5, .7, .82)]); print('ridge', np.round(H.yr(np.array([-.3, 0, .3, .6, .78])), 3), 'strength', np.round(H.t.c[-6:], 3))
    a = np.linspace(0, 1, 7); q = C3['bonnet_side'][(a * 79).astype(int)]; s_, z_, d_ = to_sd(q); print('step between wing and bonnet, mm', np.round((d_ - B.d(s_, z_)) * 1000, 1), np.round((q[:, 2] - H.h(q[:, 0], q[:, 1])) * 1000, 1))
