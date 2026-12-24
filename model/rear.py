"""The rest of the body: sides, tail, roof and glass, fitted to the 3D edges found in five photos.
Side: plan outline from the front wheel to the middle of the tail, pushed in or out by d(r, z), up to the crisp edge that runs through the door handles.
Upper: everything above that edge, as a distance from an axis inside the car: windows, pillars and roof in one smooth sheet.
Heights and depths (lid, screens) are separate small sheets."""
import json, os, sys
import numpy as np
from skin import Tensor, bs, soft, ease, MATCH, S, PT, C3, SIZE, rot, build_belt
SIZE.update(D=(4096, 2304), E=(1920, 1079)); CAM = {k: np.array(v) for k, v in S['cams'].items()}; CAM['C'] = CAM['C2']
C2 = {k: np.array(v) for k, v in json.load(open(os.path.join(MATCH, 'curves2.json'))).items()}
from trace2 import px as px2, SKY, seen as seen2, T2


def ray(k, uv):
    c = CAM[k]; f = np.exp(c[6]) * SIZE[k][0]; uv = np.atleast_2d(np.asarray(uv, float)); d = np.stack([(uv[:, 0] - SIZE[k][0] / 2) / f, -(uv[:, 1] - SIZE[k][1] / 2) / f, np.ones(len(uv))], -1) @ rot(c[3:6]); return c[:3], d / np.linalg.norm(d, axis=1, keepdims=True)


# ------------------------------------------------------------------ plan outline, from the front wheel back to the middle of the tail
OUT = np.array([(.20, .8675), (.0, .8712), (-.20, .872), (-.45, .8715), (-.80, .870), (-1.2, .868), (-1.6, .866), (-2., .864), (-2.4, .861), (-2.65, .857), (-2.9, .847), (-3.1, .828), (-3.28, .796), (-3.42, .748), (-3.51, .692), (-3.575, .612), (-3.612, .51), (-3.632, .36), (-3.645, .18), (-3.649, .0)])


def _outline(n=16, keep=.03):
    """The outline as a curve whose bend only ever goes one way: the logarithm of the bend is the smooth unknown, so no hollow or bump can creep in."""
    q = np.linspace(0, 1, 3000); B = bs(q, n); L = np.linalg.norm(np.diff(OUT, axis=0), axis=1).sum()
    def curve(p, B=B, q=q): s = q * p[0]; I = lambda f, a: a + np.r_[0, np.cumsum((f[1:] + f[:-1]) / 2)] * s[1]; h = I(np.exp(B @ p[3:]), p[2]); return np.stack([I(-np.cos(h), OUT[0, 0]), I(-np.sin(h), p[1])], -1), h, s
    def miss(p):
        G, h, s = curve(p); i = ((G[None] - OUT[:, None]) ** 2).sum(-1).argmin(1); e = G[i] - OUT
        return np.r_[(e[:, 0] * np.sin(h[i]) - e[:, 1] * np.cos(h[i])) / .002, np.diff(p[3:], 3) * keep / .02, np.diff(p[3:], 2) * keep / .2, (h[-1] - np.pi / 2) / .002, G[-1, 1] / .0005, (p[3:] + 4) * .002]
    p = np.r_[L, .8675, -.02, np.interp(np.linspace(0, 1, n), [0, .55, .85, 1], [-4, -4, 1.2, -1.5])]; lam = 1.
    for _ in range(60):
        r = miss(p); J = np.stack([(miss(p + d) - r) / 1e-5 for d in np.eye(len(p)) * 1e-5], -1); H = J.T @ J; e = (r ** 2).sum()
        while lam < 1e8:
            st = np.linalg.solve(H + lam * np.diag(np.diag(H) + 1e-9), -J.T @ r)
            if (miss(p + st) ** 2).sum() < e: lam = max(lam / 4, 1e-7); p = p + st; break
            lam *= 4
        if lam >= 1e8 or np.abs(st).max() < 1e-7: break
    q = np.linspace(0, 1, 40000); G, h, s = curve(p, bs(q, n), q); G[:, 1] = -(G[:, 1] - G[-1, 1]); return s, G, np.stack([np.sin(h) * -1, -np.cos(h)], -1)


RS, RP, RN = _outline(); RMAX = RS[-1]


def plan(r):
    r = np.asarray(r, float); far = r > RMAX; q = np.where(far, 2 * RMAX - r, r); P = np.stack([np.interp(q, RS, RP[:, i]) for i in (0, 1)], -1); N = np.stack([np.interp(q, RS, RN[:, i]) for i in (0, 1)], -1); sg = np.where(far, -1, 1); P[..., 1] *= sg; N[..., 1] *= sg; return P, N


def to_rd(X):
    """r along the outline, z, and distance outside it (right side)."""
    X = np.atleast_2d(np.asarray(X, float)); i = np.concatenate([((X[c:c + 4000, None, :2] - RP[None, ::80]) ** 2).sum(-1).argmin(1) for c in range(0, len(X), 4000)]) * 80; r = RS[i]
    for _ in range(4):
        P, N = plan(r); T = np.stack([N[:, 1], -N[:, 0]], -1); r = np.clip(r + ((X[:, :2] - P) * T).sum(1) * .9, 0, RMAX)
    P, N = plan(r); return r, X[:, 2], ((X[:, :2] - P) * N).sum(1)


def r_at(x): return np.interp(-np.asarray(x, float), -RP[:int(np.argmax(RP[:, 0] < -3.5)), 0], RS[:int(np.argmax(RP[:, 0] < -3.5))])


def table(*curves, k=.05):
    """z along the outline for a chain of 3D curves."""
    a, b = [], []
    for c in curves: r, z, _ = to_rd(c); a.append(r); b.append(z)
    a, b = np.concatenate(a), np.concatenate(b); o = np.argsort(a); return a[o], b[o]


HUB2 = np.array([-2.651, .308]); RF2, RA2 = .487, .409
SHELF = C2['shelf']


def under(t, q, most):
    """Turns under below an edge, then eases back to the panel's own shape."""
    s = soft(t - 1, q); return s - soft(s - most, .5)


class Side:
    Z = (.14, 1.12)

    def __init__(self):
        self.front = build_belt(False)                                        # the front corner, already approved
        e = np.concatenate([C2['lid_lip'][::-1], C2['deck_edge'], C2['dn2']]); a, b = table(e); a, b = a[a > 0], b[a > 0]; g = np.linspace(a[0], a[-1], 500); f = np.interp(g, a, b); k = np.exp(-.5 * ((g[:, None] - g[None]) / np.maximum(np.minimum(.030, np.minimum(g - g[0], g[-1] - g)[:, None] / 2.5), 1e-5)) ** 2); f = (k @ f) / k.sum(1)                    # two traced pieces meet above the lamp: one calm line through both
        self.edge = (np.r_[0, g, RMAX], np.r_[b[0] + (np.interp(a[0], a, b) - np.interp(a[0] + .3, a, b)) / .3 * a[0], f, b[-1]])
        r, z, _ = to_rd(SHELF); o = np.argsort(r); self.shelf = (r[o], z[o]); r, z, _ = to_rd(C2['sill_up']); o = np.argsort(r); self.su = (r[o], z[o]); r, z, _ = to_rd(C2['sill_dn']); o = np.argsort(r); self.sd = (r[o], z[o]); low = np.interp(self.su[0], *self.sd); g = self.su[0]; w = np.interp(g, [g[0], .95, 1.25, 1.7, g[-1]], [.004, .030, .049, .064, .080]); k = np.exp(-.5 * ((g[:, None] - g[None]) / .10) ** 2); self.su = (g, low + (k @ w) / k.sum(1))       # the band starts as a line at the foot of the front door and grows towards the rear wheel
        g = np.linspace(.3, RMAX, 300); q = np.concatenate([C2['dn2'], C2['lamp2_top']]); r, z, _ = to_rd(q); r, z = np.r_[r, np.linspace(r.max(), RMAX, 12)], np.r_[z, np.full(12, z[np.argmax(r)])]; B = bs(g / RMAX, 9); D = np.diff(np.eye(9), 2, axis=0) * 2.; c = np.linalg.lstsq(np.vstack([bs(r / RMAX, 9), D]), np.r_[z, np.zeros(7)], rcond=None)[0]; self.guide = (np.r_[0, g], np.r_[(B @ c)[0] - .3 * ((B @ c)[1] - (B @ c)[0]) / (g[1] - g[0]), B @ c])
        self.t = None

    def zG(self, r): return np.interp(np.where(r > RMAX, 2 * RMAX - r, r), *self.guide)          # the shoulder line, carried on past the lamp: the panels below run along it
    def zE(self, r): r = np.asarray(r, float); return np.interp(np.where(r > RMAX, 2 * RMAX - r, r), *self.edge)
    def zsh(self, r): return np.interp(r, *self.shelf)

    def sill(self, r, z):
        """The kick along the foot of the doors: a flat band that faces up, then turns under."""
        r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float)); u, d = np.interp(r, *self.su), np.interp(r, *self.sd); a, b = self.su[0][0], self.su[0][-1]; w = np.maximum(u - d, 1e-4); on = ease(a - .01, a + .30, r) * (1 - ease(b - .14, b + .01, r)); t = (u - z) / w; q = np.minimum(.006 / w, .5); ramp = soft(t, q) - soft(t - 1, q)
        return on * w * (.30 * ramp - .34 * under(t, q, np.maximum(1.1, .070 / w)))

    def band(self, r, z):
        r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float)); x = plan(r)[0][..., 0]; h = np.hypot(x - HUB2[0], z - HUB2[1]); u = np.clip((RF2 - h) / .016, 0, 1); return -.0228 * np.tanh(soft(RF2 - h - .014, .004) / .095) * (np.abs(x - HUB2[0]) < .6)

    facets = None; tail = None                                              # the boot lid's sharp crease running out into the bumper

    def facet(self, r, z):
        if self.facets is None: return 0.
        r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float)); (g, u, d) = self.facets; u, d = np.interp(r, g, u), np.interp(r, g, d); w = np.maximum(u - d, 1e-4); on = ease(g[0] - .02, g[0] + .03, r) * (1 - ease(g[-1] - .20, g[-1] + .02, r)); t = (u - z) / w; q = .004 / np.maximum(w, .008); return on * w * (.20 * (soft(t, q) - soft(t - 1, q)) - .22 * under(t, q, 1.6))

    LEDGE = .62

    def lip(self, r, z):
        """The ledge round the tail: above the line the bumper slopes in towards the boot lid."""
        r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float)); a = self.shelf[0][0]; h = z - self.zsh(np.minimum(r, RMAX)); v = 0. if self.tail is None else (lambda g, zz: -(ease(0, .012, np.interp(r, g, zz) - z) - ease(.012, .09, np.interp(r, g, zz) - z)) * .0030 * ease(g[0], g[0] + .12, r))(*self.tail); return -self.LEDGE * (soft(h, .0045) - soft(h - .055, .030)) * ease(a + .03, a + .32, r) + v

    def extra(self, r, z): return self.sill(r, z) + self.band(r, z) + self.facet(r, z) + self.lip(r, z)

    NU, NV, STIFF, LOOSE, VR = 24, 10, (400., 24.), .02, (-.16, .82)

    def make(self):
        """The calm part of the side, over (r, depth below the shoulder line): few controls and stiff, so reflections run along the car instead of in rings."""
        a, b = self.shelf[0][0], RMAX; t = Tensor((0, self.VR[0]), (RMAX, self.VR[1]), self.NU, self.NV, [dict(n=5, along=lambda r, v: np.clip((r - a) / (b - a), 0, 1), ramp=lambda r, v: soft(self.zsh(r) - self.zG(r) + v, .007) * ease(a - .02, a + .16, r), fair=6., small=.2)]); rows = t.rows
        t.rows = lambda r, z: rows(r, self.zG(r) - z); return t

    def fit(self, verbose=True, rounds=4):
        for i in range(rounds):
            self.once(verbose and i == rounds - 1)
            up, dn = [self.hit(np.array(q, float)) for q in ([(2036, 1741), (2016, 1737), (1934, 1721), (1817, 1716), (1700, 1716), (1600, 1712), (1465, 1700)], [(2036, 1743), (1934, 1757), (1817, 1770), (1700, 1782), (1600, 1787), (1465, 1791)])]
            if not (np.isnan(up).any() or np.isnan(dn).any()): g = np.linspace(up[0, 0], up[-1, 0], 40); self.facets = (g, np.interp(g, up[:, 0], up[:, 1]), np.interp(g, dn[:, 0], dn[:, 1]))
            q = self.hit(px2('D9', [(425, 620), (520, 624), (620, 629), (700, 632), (790, 633)])); q = q[~np.isnan(q[:, 0])]; q = q[np.argsort(q[:, 0])]; self.tail = (q[:, 0], q[:, 1]) if len(q) > 2 else None
            uv = np.concatenate([p for p in seen2('shelf')['D']]); h = self.hit(uv); h = h[~np.isnan(h[:, 0])]; o = np.argsort(h[:, 0]); r, z = h[o, 0], h[o, 1]; g = np.linspace(r[0], r[-1], 60); k = np.exp(-.5 * ((g[:, None] - r[None]) / .03) ** 2) + 1e-12; zz = (k @ z) / k.sum(1); self.shelf = (np.r_[g, RMAX], np.r_[zz, zz[-1]])
        return self

    def once(self, verbose):
        f = self.front; from_s = np.concatenate([np.stack(np.meshgrid(np.linspace(.74, .92, 5), np.r_[np.linspace(.24, .80, 12)]), -1).reshape(-1, 2)]); F = f.P(from_s[:, 0], from_s[:, 1])
        from skin import to_sd
        gs, gz = np.meshgrid(np.linspace(.76, .84, 4), np.linspace(.23, .815, 14)); F = f.P(gs.ravel(), gz.ravel())
        c = C2; below = lambda q: q[q[:, 2] < self.zE(to_rd(q)[0]) + .001]; q = np.linspace(r_at(-.8), RMAX, 60); Q, N = plan(q); mid = np.linspace(r_at(-.9), r_at(-3.35), 14); M, _ = plan(mid)
        data = [(F, .0015, 'front corner'), (c['dn2'][::4], .004, 'handle line'), (c['deck_edge'][::5], .004, 'deck edge'), (c['lid_lip'][::5], .008, 'lid lip'), (c['lid_side_up'][::8], .005, 'lid side'),
                (below(c['door12'])[::4], .006, 'door gap'), (below(c['door2'])[::4], .012, 'rear door gap'), (c['arch2'][::3], .012, 'rear arch'), (c['lamp2_top'][::6], .005, 'lamp top'), (c['lamp2_front'][::6], .004, 'lamp front'), (c['lamp2_low'][::6], .006, 'lamp low'), (c['lid_low'][::6], .004, 'lid low'), (c['lid_side_low'][60::6], .008, 'lid side low'),
                (c['seam2'][::5], .010, 'seam'), (c['valance'][:90:5], .012, 'valance'), (c['valance_low'][:90:6], .020, 'valance low'),
                (np.c_[Q, np.full(60, .66)][q < r_at(-2.75)], .004, 'outline'), (np.c_[(Q + N * -.004)[22:], self.zsh(q[22:])], .008, 'ledge'), (np.c_[M + [0, .012], np.full(14, .40)], .008, 'door foot'), (np.c_[M + [0, .036], np.full(14, .24)], .010, 'sill')]
        X = np.concatenate([d[0] for d in data]); w = np.concatenate([np.full(len(d[0]), 1 / d[1] / np.sqrt(len(d[0]))) for d in data]); r, z, d = to_rd(X); self.t = self.make(); zz = np.linspace(*self.Z, 24); eps = np.full(24, RMAX); A = self.t.rows(eps, zz) - self.t.rows(eps - .06, zz)
        e = self.t.fit(r, z, d - self.extra(r, z), w, self.STIFF, (A * 300, np.zeros(24)), 1 - (1 - self.LOOSE) * ease(3.0, 3.7, np.linspace(0, RMAX, self.NU))); k = 0
        for q in data:
            n = len(q[0]); 
            if verbose: print(f'   {q[2]:14s} off by {np.sqrt(np.mean(e[k:k + n] ** 2)) * 1000:5.1f} mm, most {np.abs(e[k:k + n]).max() * 1000:5.1f}')
            k += n
        return self

    def d(self, r, z): r = np.where(np.asarray(r) > RMAX, 2 * RMAX - np.asarray(r), r); return self.t(r, z) + self.extra(r, z)
    def P(self, r, z, off=0.): r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float)); P, N = plan(r); return np.concatenate([P + N * (self.d(r, z) + off)[..., None], z[..., None]], -1)
    def N(self, r, z, h=.0015):
        a = self.P(r + h, z) - self.P(r - h, z); b = self.P(r, z + h) - self.P(r, z - h); n = np.cross(a, b); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * np.sign((n[..., :2] * plan(r)[1]).sum(-1, keepdims=True))

    def hit(self, uv, k='D', star=False, off=0., lo=2., hi=9.5):
        """Where lines of sight from a photo first meet the side: r, z."""
        o, D = ray(k, uv); m = np.array([1, -1 if star else 1, 1]); o, D = o * m, D * m; t = np.linspace(lo, hi, 260); out = np.full((len(D), 2), np.nan)
        def gap(tt, DD): X = o + DD * tt[:, None]; r, z, d = to_rd(X); ok = (z > self.Z[0]) & (z < self.Z[1]) & (X[:, 1] < .02); return np.where(ok, d - off - self.d(r, np.clip(z, *self.Z)), 1.), r, z
        for c in range(0, len(D), 40):
            DD = D[c:c + 40]; n = len(DD); g = gap(np.tile(t, n), np.repeat(DD, len(t), 0))[0].reshape(n, -1); x = (g[:, :-1] > 0) & (g[:, 1:] <= 0); has = x.any(1)
            if not has.any(): continue
            j = x.argmax(1)[has]; a, b, DD = t[j], t[j + 1], DD[has]
            for _ in range(18): q = gap((a + b) / 2, DD); far = q[0] > 0; a, b = np.where(far, (a + b) / 2, a), np.where(far, b, (a + b) / 2)
            out[np.nonzero(has)[0] + c] = np.stack([q[1], q[2]], -1)
        return out


JUMP = .26
AX, AZ = .56, .90                                                            # the axis inside the car that the upper body is measured from


CANT = [('D', px2('D3', [(80, 530), (180, 508), (270, 490), (310, 470), (370, 430), (440, 375), (540, 300), (620, 240), (700, 180), (780, 125), (860, 97), (960, 78), (1100, 68), (1250, 71)])), ('A', px2('Ae', [(520, 30), (580, 110), (640, 190), (700, 280), (760, 370), (805, 450)]))]


class Upper:
    """Distance from the axis, over (r, angle). Angle 0 looks sideways, 90 degrees straight up; the roof's middle is near 118 degrees."""
    A = (math_lo, math_hi) = (np.radians(-6), np.radians(126)); R = (0., float(r_at(-3.499)) + .10)

    NU, NV, STIFF = 24, 12, (150., 40.)

    def __init__(self, side): self.side = side; r, z, _ = to_rd(C2['up2']); o = np.argsort(r); self.u2 = (r[o], z[o]); self.t = None

    cant = None

    def ridge(self, r, a):
        if self.cant is None: return 0.
        r, a = np.broadcast_arrays(np.asarray(r, float), np.asarray(a, float)); c = np.interp(r, *self.cant); g = np.interp(r, self.cant[0], self.cantk); return -g * (soft(a - c, .006) - soft(a - c - .5, .25))

    def trace_cant(self):
        q = []
        for k, uv in CANT: h = self.hit(uv, k); q.append(h[~np.isnan(h[:, 0])])
        q = np.concatenate(q); q = q[np.argsort(q[:, 0])]; g = np.linspace(q[0, 0] - .25, q[-1, 0] + .15, 160); e = np.interp(g, q[:, 0], q[:, 1]); lo, hi = g < q[0, 0], g > q[-1, 0]; k0, k1 = np.polyfit(q[:4, 0], q[:4, 1], 1)[0], np.polyfit(q[-3:, 0], q[-3:, 1], 1)[0]; e[lo] = q[0, 1] + k0 * (g[lo] - q[0, 0]); e[hi] = q[-1, 1] + k1 * (g[hi] - q[-1, 0])
        w = np.exp(-.5 * ((g[:, None] - g[None]) / .05) ** 2); e = (w @ e) / w.sum(1); self.cant = (g, e); x = plan(g)[0][:, 0]; self.cantk = np.interp(-x, [.2, .5, .9, 1.2, 2.0, 2.4, 3.0, 3.2, 3.45], [.05, .13, .10, .06, .06, .12, .15, .12, .03])

    def polar(self, X): r, z, d = to_rd(X); return r, np.arctan2(z - AZ, d + AX), np.hypot(z - AZ, d + AX)
    def zU(self, r):
        """Height of the upper crease; at the back it runs into the deck edge."""
        r = np.asarray(r, float); a, b = self.u2; k = (b[8] - b[0]) / (a[8] - a[0]); z = np.where(r < a[0], b[0] + k * (r - a[0]), np.interp(r, a, b)); return np.maximum(z, self.side.zE(r) + .0004)

    def above(self):
        """Just above the upper crease the door turns upright again: points a little way up, set by the slope of the band below."""
        r = np.linspace(r_at(-.60), r_at(-3.0), 36); f = lambda n: (lambda q: (lambda o: [np.interp(r, q[0][o], q[i][o]) for i in (1, 2)])(np.argsort(q[0])))(to_rd(C2[n])); (zu, du), (ze, de) = f('up2'), f('dn2'); slope = (de - du) / (zu - ze); self.band_slope = slope; out = []; P, N = plan(r)
        for h in (.012, .030, .048): out.append(np.c_[P + N * (du - h * (slope - JUMP * np.interp(h, [.012, .048], [1, .9])))[:, None], zu + h])
        return np.concatenate(out)

    def fit(self, verbose=True):
        c = C2; above = lambda q: q[q[:, 2] > self.zU(to_rd(q)[0]) - .001]; T = PT
        roofy = np.array([[x, 0., z] for x, z in ((-1.035, 1.400), (-2.531, 1.398))])
        rows = [(c['up2'][::4], .0015, 'upper crease'), (c['win_low'][::4], .012, 'window foot'), (self.above(), .012, 'above crease'), (c['win_top'][::3], .002, 'window top'), (above(c['door12'])[::3], .003, 'door gap'), (above(c['door2'])[::2], .05, 'rear door gap'), (c['glass2_side'][::4], .003, 'rear glass side'), (c['lid_side_top'][::4], .002, 'lid side'), (c['deck_edge'][:90:6], .004, 'deck edge'),
                (c['screen_side'][::4], .003, 'screen side'), (c['screen_top'][::5], .003, 'screen top'), (c['glass2_top'][::5], .003, 'rear glass top'), (np.array([T['crease_door'], T['tri_front'], T['bonnet_rear'], T['pillar_b'], T['quarter_tip'], T['door2_top']]), .003, 'points')]
        F = self.side.front; from skin import to_sd
        fx, fz = np.meshgrid(np.linspace(-.52, -.40, 5), np.linspace(.888, .972, 6)); fs = to_sd(np.c_[fx.ravel(), np.full(30, -.82), fz.ravel()])[0]; rows.append((F.P(fs, fz.ravel()), .0012, 'front wing'))
        for it in range(7):
            allr = list(rows)
            if it == 3 or it == 5: self.trace_cant()
            if it: 
                for k, runs in SKY.items():
                    X = self.graze(k, np.concatenate([px2(cr, p) for cr, p in runs])); X = X[~np.isnan(X[:, 0])]
                    if len(X): allr.append((X, .02 if k == 'C' else .004, 'outline ' + k))
            X = np.concatenate([d[0] for d in allr]); X = X * [1, 1, 1]; w = np.concatenate([np.full(len(d[0]), 1 / d[1] / np.sqrt(len(d[0]))) for d in allr]); r, a, p = self.polar(np.c_[X[:, 0], -np.abs(X[:, 1]), X[:, 2]]); self.t = Tensor((self.R[0], self.A[0]), (self.R[1], self.A[1]), self.NU, self.NV)
            # the roof is level across the middle: height there does not change from side to side
            g = np.linspace(r_at(-1.0), r_at(-2.6), 24); ac = np.full(24, np.radians(117.5)); h = .02; Rm = 0.62; A0 = (self.t.rows(g, ac + h) - self.t.rows(g, ac - h)) / (2 * h); V = self.t.rows(g, ac)       # d(rho sin a)/da = 0
            flat = (A0 * np.sin(ac)[:, None] + V * np.cos(ac)[:, None]) * 60
            e = self.t.fit(r, a, p - self.ridge(r, a), w, self.STIFF, (flat, np.zeros(24)))
        k = 0
        for q in allr:
            n = len(q[0])
            if verbose: print(f'   {q[2]:14s} off by {np.sqrt(np.mean(e[k:k + n] ** 2)) * 1000:5.1f} mm, most {np.abs(e[k:k + n]).max() * 1000:5.1f}')
            k += n
        return self

    def rho(self, r, a): r, a = np.clip(r, *self.R), np.clip(a, *self.A); return self.t(r, a) + self.ridge(r, a)
    def P(self, r, a, off=0.): r, a = np.broadcast_arrays(np.asarray(r, float), np.asarray(a, float)); q = self.rho(r, a) + off; P, N = plan(r); return np.concatenate([P + N * (q * np.cos(a) - AX)[..., None], (AZ + q * np.sin(a))[..., None]], -1)

    def aU(self, r):
        """Angle of the upper crease."""
        r = np.asarray(r, float); z = self.zU(r); a = np.arcsin(np.clip((z - AZ) / .5, -.9, .9))
        for _ in range(14): a = np.arcsin(np.clip((z - AZ) / self.rho(r, a), -.95, .95))
        return a

    def aC(self, r):
        """Angle where the sheet reaches the middle of the car."""
        r = np.asarray(r, float); y = plan(r)[0][..., 1]; a = np.full(r.shape, 2.05)
        for _ in range(12): a = np.arccos(np.clip((AX + y * 1. * np.sign(plan(r)[1][..., 1]) * 1. * -1 * -1 if False else (AX - np.abs(y))) / self.rho(r, a), -.95, .95))
        return a

    def inside(self, X): return (X[:, 0] < -.35) & (X[:, 0] > -3.4) & (np.abs(X[:, 1]) < .80) & (X[:, 2] > 1.02)
    def over(self, X):
        """Radial distance above the sheet (both halves of the car)."""
        r, a, p = self.polar(np.c_[X[:, 0], -np.abs(X[:, 1]), X[:, 2]]); return p - self.rho(r, a), r, a

    def graze(self, k, uv):
        """The point on each line of sight that comes nearest to the upper body from outside, between the two screens."""
        o, D = ray(k, uv); out = []
        for DD in D:
            t = np.linspace(2.5, 9.5, 500); X = o + DD * t[:, None]; X = X[self.inside(X)]
            if len(X): x = X[:, 0]; ya = np.abs(X[:, 1]); lim = np.where(x > -1.1, np.interp(-x, -C2['screen_side'][::-1, 0][::-1], -C2['screen_side'][:, 1][::-1][::-1]) if False else np.interp(x, C2['screen_side'][:, 0], -C2['screen_side'][:, 1]), np.where(x < -2.55, np.interp(-x, -C2['glass2_side'][:, 0], -C2['glass2_side'][:, 1]), 0.)); X = X[ya >= lim - .002]
            if not len(X): out.append([np.nan] * 3); continue
            g = self.over(X)[0]; i = int(np.argmin(g)); out.append(X[i] if 0 < i < len(X) - 1 else [np.nan] * 3)
        return np.array(out).reshape(-1, 3)

    def hit(self, uv, k='D', star=False, off=0., lo=2., hi=9.5):
        o, D = ray(k, uv); m = np.array([1, -1 if star else 1, 1]); o, D = o * m, D * m; t = np.linspace(lo, hi, 360); out = np.full((len(D), 2), np.nan)
        for i, DD in enumerate(D):
            X = o + DD * t[:, None]; ok = (X[:, 1] < .02) & (X[:, 1] > -.95) & (X[:, 2] > .93) & (X[:, 0] < .15) & (X[:, 0] > -3.56); g, r, a = self.over(X); g = np.where(ok, g - off, 1.); j = np.nonzero((g[:-1] > 0) & (g[1:] <= 0))[0]
            if len(j): q = g[j[0]] / (g[j[0]] - g[j[0] + 1]); X1 = X[j[0]] * (1 - q) + X[j[0] + 1] * q; _, r1, a1 = self.over(X1[None]); out[i] = r1[0], a1[0]
        return out


class Sheet:
    """A height or depth over two flat directions, the same on both sides of the car: value(a, |b|)."""
    def __init__(self, lo, hi, n, data, fair, lines=(), extra=None, name='', verbose=True):
        self.t = Tensor(lo, hi, n[0], n[1], lines); self.e = extra; A = np.concatenate([d[0] for d in data]); w = np.concatenate([np.full(len(d[0]), 1 / d[1] / np.sqrt(len(d[0]))) for d in data]); u, v, h = A[:, 0], np.abs(A[:, 1]), A[:, 2]
        g = np.linspace(lo[0], hi[0], 20); sym = self.t.rows(g, np.full(20, .05)) - self.t.rows(g, np.full(20, -.05)) if lo[1] < 0 else np.zeros((1, self.t.rows(u[:1], v[:1]).shape[1])); r = self.t.fit(u, v, h - (extra(u, v) if extra else 0), w, fair, (sym * 300, np.zeros(len(sym)))); k = 0
        if verbose: print(name, ' '.join(f'{q[2]} {np.sqrt(np.mean(r[a:a + len(q[0])] ** 2)) * 1000:.1f}/{np.abs(r[a:a + len(q[0])]).max() * 1000:.1f}' for q, a in zip(data, np.cumsum([0] + [len(d[0]) for d in data])[:-1])), 'mm')
    def __call__(self, a, b): a, b = np.broadcast_arrays(np.asarray(a, float), np.asarray(b, float)); v = self.t(a, np.abs(b)); return v + (self.e(a, np.abs(b)) if self.e else 0)


def lid_sheets(verbose=True, edges=None):
    c = {**C2, **(edges or {})}; swap = lambda q: q[:, [0, 1, 2]]; tilt = S['plate2']
    top = Sheet((-3.62, -.10), (-3.00, .72), (8, 6), [(c['lid_lip'][::4], .001, 'lip'), (c['glass2_low'][::4] - [0, 0, .003], .0015, 'glass'), (c['lid_side_top'][::4], .0015, 'side')], (8., 8.), name='lid top', verbose=verbose)
    dep = lambda q: q[:, [2, 1, 0]]                                          # depth x over (z, y)
    face = Sheet((.80, -.10), (1.12, .72), (6, 7), [(dep(c['lid_lip'][::4]), .001, 'lip'), (dep(c['overhang'][::4]), .001, 'overhang'), (dep(c['lid_lamp_up'][::5]), .0015, 'lamp'), (dep(c['lid_side_up'][::5]), .001, 'side'), (dep(c['lid_lamp'][::6]), .002, 'lamp low'), (np.array([[.987, 0, -3.583]]), .003, 'badge')], (7., 7.), name='lid face', verbose=verbose)
    crease = lambda y: np.interp(np.abs(y), -c['lid_crease'][:, 1], c['lid_crease'][:, 2]); pz = lambda z: tilt[0] + (z - tilt[1]) * np.tan(tilt[2]) + .013
    low = Sheet((.62, -.10), (.94, .72), (8, 9), [(dep(c['lid_crease'][:90:4]), .002, 'crease'), (dep(c['lid_low'][::5]), .0008, 'foot'), (dep(c['lid_side_low'][::4]), .0008, 'side'), (np.array([[z, y, pz(z)] for z in (.78, .83, .88, .905) for y in (0, .12, .24)]), .003, 'plate'), (dep(c['lid_lamp'][:100:8]) + [0, 0, .007], .003, 'lamp')], (4., 4.),
                [dict(n=4, along=lambda z, y: y / .72, ramp=lambda z, y: soft(crease(y) - z, .004), fair=1., small=.1)], extra=lambda z, y: .0034 * (ease(0, .012, crease(y) - z) - ease(.012, .09, crease(y) - z)), name='lid foot', verbose=verbose)
    return top, face, low


def screens(verbose=True, edges=None):
    c = {**C2, **(edges or {})}; a, b = c['glass2_top'], c['glass2_low']; mid = lambda p, q, rise, ys: np.array([[p[0] + (q[0] - p[0]) * t, y, p[2] + (q[2] - p[2]) * t + rise * 4 * t * (1 - t)] for t in (.25, .5, .75) for y in ys])
    back = Sheet((-3.24, -.10), (-2.46, .72), (8, 7), [(a[::4], .001, 'top'), (b[::4], .001, 'foot'), (c['glass2_side'][::3], .001, 'side'), (mid(a[0], b[0], .016, (0, .2)), .004, 'bulge')], (4., 4.), name='rear window', verbose=verbose)
    s = c['screen_side']; s = s[s[:, 0] < -.30]; foot = np.array([[-.225 - .16 * (y / .66) ** 2, y, .997 + .012 * (y / .66) ** 2] for y in np.linspace(0, .56, 9)])
    front = Sheet((-1.16, -.10), (-.16, .76), (9, 7), [(c['screen_top'][::4], .001, 'top'), (s[::3], .001, 'side'), (foot, .004, 'foot'), (mid(c['screen_top'][0], foot[0], .022, (0, .2)), .005, 'bulge')], (4., 4.), name='windscreen', verbose=verbose)
    return front, back


class Skin:
    """Side, the band between the two creases and the upper body as one sheet over (u, r): u = 0 on the crease through the door handles, UC in the middle of the roof."""
    UC = 1.0; mid = None

    def __init__(self, verbose=False):
        self.S = Side().fit(verbose); self.U = Upper(self.S).fit(verbose); g = self.g = np.linspace(0, RMAX, 1400); self.zE = self.S.zE(g); self.PE = self.S.P(g, self.zE); q = np.minimum(g, self.U.R[1]); self.a0 = self.U.aU(q); self.PU = self.U.P(q, self.a0); self.fix = (self.PE + [0, 0, .0004] - self.PU) * ease(3.42, 3.74, g)[:, None]; self.PU += self.fix                    # towards the boot the two creases run together: the sheet above is drawn onto the edge below, without a step
        self.w = np.maximum(np.linalg.norm(self.PU - self.PE, axis=1), .0004); self.a1 = np.where((g > r_at(-.75)) & (g < r_at(-2.75)), self.U.aC(g), 0); i = np.nonzero(self.a1)[0]; self.a1 = np.interp(g, g[i], self.a1[i]); e = .004; A, B = self.raw(np.full(len(g), self.UC - e), g), self.raw(np.full(len(g), self.UC - 1e-6), g); m = (A[:, 2] - B[:, 2]) / np.maximum(B[:, 1] - A[:, 1], 1e-6); self.mid = np.clip(np.where(self.a1 > 0, m, 0), -.3, .3)      # leftover slope on the centre line, taken out so both halves of the roof meet flat

    def raw(self, u, r):
        r = np.where(r > RMAX, 2 * RMAX - r, r); i = lambda a: np.interp(r, self.g, a) if a.ndim == 1 else np.stack([np.interp(r, self.g, a[:, k]) for k in range(3)], -1); w = i(self.w); out = np.zeros(u.shape + (3,)); lo, hi = u <= 0, u >= w; mid = ~(lo | hi)
        if lo.any(): out[lo] = self.S.P(r[lo], i(self.zE)[lo] + u[lo])
        if mid.any(): t = (u / w)[mid, None]; out[mid] = i(self.PE)[mid] * (1 - t) + i(self.PU)[mid] * t
        if hi.any():
            a0, a1 = i(self.a0)[hi], i(self.a1)[hi]; da = (a1 - a0) * (u[hi] - w[hi]) / (self.UC - w[hi]); Q = self.U.P(r[hi], a0 + da); t = np.clip(da / .55, 0, 1); Q = Q + i(self.fix)[hi] * ((1 - t) ** 3 * (1 + 3 * t))[:, None]
            if self.mid is not None: L = .34; t = np.clip(np.abs(Q[:, 1]) / L, 0, 1); Q[:, 2] -= i(self.mid)[hi] * L * t * (1 - t) ** 2
            out[hi] = Q
        return out

    def P(self, u, r, off=0.):
        u, r = np.broadcast_arrays(np.asarray(u, float), np.asarray(r, float)); sh = u.shape; u, r = u.ravel(), r.ravel(); X = self.raw(u, r); w = np.interp(np.where(r > RMAX, 2 * RMAX - r, r), self.g, self.w)
        for c, e in ((np.zeros_like(w), .0018), (w, .0026)):                     # the creases are rounded, not knife-sharp
            k = np.nonzero(np.abs(u - c) < 3.2 * e)[0]
            if len(k): f = np.linspace(-1.6, 1.6, 7); g = np.exp(-f * f); g /= g.sum(); fade = np.clip(3.2 - np.abs(u[k] - c[k]) / e, 0, 1)[:, None]; m = sum(gi * self.raw(u[k] + fi * e, r[k]) for gi, fi in zip(g, f)); X[k] = X[k] * (1 - fade) + m * fade
        if np.any(off): X = X + self.N(u, r) * np.reshape(np.broadcast_to(off, sh), -1)[:, None]
        return X.reshape(sh + (3,))

    def N(self, u, r, h=.0010):
        u, r = np.broadcast_arrays(np.asarray(u, float), np.asarray(r, float)); a = self.P(u, r + h) - self.P(u, r - h); b = self.P(u + h, r) - self.P(u - h, r); n = np.cross(a, b); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12); X = self.P(u, r); o = np.concatenate([plan(r)[1] * .6, np.clip((X[..., 2:] - .9) * 2.2, 0, 2)], -1); return n * np.sign((n * o).sum(-1, keepdims=True))

    def uv(self, X):
        """(u, r) of points on or near the skin (right side)."""
        X = np.atleast_2d(np.asarray(X, float)); r, z, d = to_rd(X); zE = np.interp(r, self.g, self.zE); u = z - zE; w = np.interp(r, self.g, self.w); _, a, p = self.U.polar(X); a0, a1 = np.interp(r, self.g, self.a0), np.interp(r, self.g, self.a1); up = a > a0; E, Uu = [np.stack([np.interp(r, self.g, q[:, k]) for k in range(3)], -1) for q in (self.PE, self.PU)]; t = np.clip(((X - E) * (Uu - E)).sum(1) / w ** 2, 0, 1) * w
        return np.stack([np.where(z <= zE, u, np.where(up & (r < self.U.R[1] - .05), w + (a - a0) / (a1 - a0) * (self.UC - w), t)), r], -1)


def land(P, guess, k, uv, star=False, n=12):
    """Newton steps: the surface parameters whose point sits exactly behind a photo pixel. guess: grid of parameters to start from."""
    m = np.array([1, -1 if star else 1, 1]); c = CAM[k]
    def pr(X): q = (X * m - c[:3]) @ rot(c[3:6]).T; f = np.exp(c[6]) * SIZE[k][0]; return np.stack([SIZE[k][0] / 2 + f * q[..., 0] / q[..., 2], SIZE[k][1] / 2 - f * q[..., 1] / q[..., 2]], -1), q[..., 2]
    uv = np.atleast_2d(np.asarray(uv, float)); G = P(guess[:, 0], guess[:, 1]); h = .002; a, b = P(guess[:, 0] + h, guess[:, 1]) - G, P(guess[:, 0], guess[:, 1] + h) - G; nrm = np.cross(a, b); cen = np.array([-1.5, 0, .7]); nrm *= np.sign((nrm * (G - cen)).sum(1))[:, None]; face = (nrm * (c[:3] * m - G)).sum(1) > 0; G2, dep = pr(G); G2[~face] = 1e9; out = []
    d = ((uv[:, None] - G2[None]) ** 2).sum(-1); near = d < (d.min(1)[:, None] + 1) * 6; j = np.where(near, dep[None], 1e9).argmin(1); p = guess[j].astype(float)
    for _ in range(n):
        X = P(p[:, 0], p[:, 1]); f = pr(X)[0] - uv; J = np.stack([(pr(P(p[:, 0] + h, p[:, 1]))[0] - pr(X)[0]) / h, (pr(P(p[:, 0], p[:, 1] + h))[0] - pr(X)[0]) / h], -1); det = J[:, 0, 0] * J[:, 1, 1] - J[:, 0, 1] * J[:, 1, 0]; det = np.where(np.abs(det) < 1e-3, 1e-3, det); s = np.stack([(J[:, 1, 1] * f[:, 0] - J[:, 0, 1] * f[:, 1]) / det, (J[:, 0, 0] * f[:, 1] - J[:, 1, 0] * f[:, 0]) / det], -1); p = p - np.clip(s, -.05, .05)
    return p[np.linalg.norm(pr(P(p[:, 0], p[:, 1]))[0] - uv, axis=1) < 4]


def onto(P, q0, k, uv, star=False, n=14):
    """Slide points over a surface until they sit exactly behind the photo pixels uv, starting from q0."""
    m = np.array([1, -1 if star else 1, 1]); c = CAM[k]; W, H = SIZE[k]; f = np.exp(c[6]) * W; R = rot(c[3:6]); p = np.array(q0, float); h = .0015
    def pr(X): q = (X * m - c[:3]) @ R.T; return np.stack([W / 2 + f * q[..., 0] / q[..., 2], H / 2 - f * q[..., 1] / q[..., 2]], -1)
    for _ in range(n):
        a = pr(P(p[:, 0], p[:, 1])); e = a - uv; A, B = (pr(P(p[:, 0] + h, p[:, 1])) - a) / h, (pr(P(p[:, 0], p[:, 1] + h)) - a) / h; det = A[:, 0] * B[:, 1] - B[:, 0] * A[:, 1]; det = np.where(np.abs(det) < 1e2, 1e2 * np.where(det < 0, -1, 1), det); p = p - np.clip(np.stack([(B[:, 1] * e[:, 0] - B[:, 0] * e[:, 1]) / det, (A[:, 0] * e[:, 1] - A[:, 1] * e[:, 0]) / det], -1), -.02, .02)
    bad = (np.linalg.norm(pr(P(p[:, 0], p[:, 1])) - uv, axis=1) > 3) | (np.linalg.norm(p - q0, axis=1) > .08); 
    if bad.any(): i, g = np.arange(len(p)), ~bad; d = p - q0; p[bad] = np.asarray(q0)[bad] + (np.stack([np.interp(i[bad], i[g], d[g, c]) for c in (0, 1)], -1) if g.sum() > 1 else 0)          # a point that got lost moves with its neighbours
    return p


def pixels(k, X, star=False):
    m = np.array([1, -1 if star else 1, 1]); c = CAM[k]; W, H = SIZE[k]; f = np.exp(c[6]) * W; q = (np.asarray(X) * m - c[:3]) @ rot(c[3:6]).T; return np.stack([W / 2 + f * q[..., 0] / q[..., 2], H / 2 - f * q[..., 1] / q[..., 2]], -1)


if __name__ == '__main__':
    import time; t0 = time.time(); K = Skin(True); A, U = K.S, K.U; print(round(time.time() - t0, 1)); lid_sheets(); screens()
    X = np.concatenate([C2['win_top'][::20], C2['door2'][::20], C2['up2'][::30]]); q = K.uv(X); print('round trip, mm', np.round(np.linalg.norm(K.P(q[:, 0], q[:, 1]) - X, axis=1) * 1000, 1)); print('band width', np.round(np.interp([r_at(x) for x in (-.45, -1.5, -2.5, -3.1, -3.3, -3.45)], K.g, K.w), 4))
    gg = np.stack(np.meshgrid(np.linspace(-.6, .95, 60), np.linspace(.3, RMAX, 160)), -1).reshape(-1, 2); t1 = time.time(); q = land(K.P, gg, 'D', np.concatenate(seen2('door2')['D'])); print('landed', len(q), 'of', len(np.concatenate(seen2('door2')['D'])), round(time.time() - t1, 1), 's')
    r = np.array([r_at(x) for x in (-.5, -1.0, -1.5, -2., -2.5, -2.8, -3.1, -3.3)]); a = U.aU(r); print('crease angle', np.degrees(a).round(1), 'middle angle', np.degrees(U.aC(r)).round(1))
    print('roof height on the centre line', [(x, round(float(U.P(r_at(x), U.aC(r_at(np.array([x]))))[0, 2]), 3)) for x in (-1.0, -1.3, -1.6, -1.9, -2.2, -2.5)]); print('widest', np.round(A.P(np.linspace(r_at(-.5), r_at(-3.2), 7), .6)[:, 1], 3))
