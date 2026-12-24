"""Underneath: pressed floor, engine tray, fuel tank, exhaust with two silencers, rear axle beam, springs and dampers, sill flanges. Seen in shade below the car and in the mirror floor."""
from kit import *

ez = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1)); AXLE = -2.651


def pan():
    """One pressed sheet from the nose to behind the boot, narrower between the wheels."""
    x = np.arange(.70, -3.40, -.03); v = np.linspace(-1, 1, 61); half = .74 - .20 * np.maximum(1 - ez(.36, .46, np.abs(x)), 1 - ez(.36, .46, np.abs(x - AXLE))); half = np.where(x > .42, .60, np.where(x < -3.08, .62, half)); X, Vv = np.meshgrid(x, v, indexing='ij'); Y = Vv * half[:, None]
    z = .205 + .05 * ez(.45, .70, X) + .17 * ez(-2.16, -2.42, X) * 1. + .02 * ez(-3.1, -3.4, X); tunnel = (1 - ez(.09, .15, np.abs(Y))) * ez(-.42, -.60, X) * (1 - ez(-2.1, -2.3, X)); z = z + .085 * tunnel; rib = np.cos(Y * 2 * np.pi / .115) * .5 + .5; z = z + .009 * ez(.35, .75, rib) * (np.abs(Y) > .17) * ez(-.55, -.62, X) * (1 - ez(-2.0, -2.07, X)); z = z + .008 * ez(.4, .7, np.cos(X * 2 * np.pi / .16) * .5 + .5) * ez(-2.5, -2.58, X)
    z = z + .05 * ez(.94, 1., np.abs(Vv)); n, m = X.shape; F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; return Mesh(np.stack([X, Y, z], -1).reshape(-1, 3), F)


def smooth_path(p, n=80):
    p = np.asarray(p, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]); f = np.linspace(0, t[-1], n); q = np.stack([np.interp(f, t, p[:, i]) for i in range(3)], -1); s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(.05, s[:, None] / 2.5), 1e-5)) ** 2); return (g @ q) / g.sum(1, keepdims=True)


def tube(p, r, n=14, k=80):
    q = smooth_path(p, k) if len(p) > 2 else np.linspace(*np.asarray(p, float), 4); d = np.gradient(q, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); up = np.array([.13, .21, 1.]); u = np.cross(d, up); u /= np.linalg.norm(u, axis=1, keepdims=True); w = np.cross(d, u); a = np.linspace(0, 2 * np.pi, n, endpoint=False); P = (q[:, None] + r * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None])).reshape(-1, 3); m = len(q)
    return outward(Mesh(P, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple(range((m - 1) * n, m * n))]))


def can(c, axis, L, ra, rb, k=40):
    """A silencer: oval drum with domed, rolled ends. axis 0 lies along the car, 1 across it."""
    s = np.array([(-1, .0), (-1, .55), (-.985, .86), (-.965, 1.03), (-.945, 1.03), (-.935, .99), (0, 1.), (.935, .99), (.945, 1.03), (.965, 1.03), (.985, .86), (1, .55), (1, .0)]); a = np.linspace(0, 2 * np.pi, k, endpoint=False); P = []
    for u, q in s: o = np.stack([np.full(k, u * L / 2), np.cos(a) * ra * max(q, .01), np.sin(a) * rb * max(q, .01)], -1); P.append(o if axis == 0 else o[:, [1, 0, 2]])
    m = len(s); return outward(Mesh(np.concatenate(P) + np.asarray(c), [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for i in range(m - 1) for j in range(k)]))


def build(M):
    add('Underbody', outward(pan()) if False else pan(), M['liner'], 40)
    add('Exhaust', [tube([(-.30, .02, .235), (-.7, .02, .240), (-1.05, .02, .240)], .024), can((-1.32, .02, .243), 0, .52, .085, .050), tube([(-1.56, .02, .240), (-2.05, .02, .238), (-2.30, .10, .250), (-2.56, .22, .318), (-2.80, .28, .325), (-2.98, .22, .310)], .024), can((-3.13, -.02, .300), 1, .56, .100, .066), tube([(-3.13, -.24, .300), (-3.22, -.36, .300), (-3.30, -.41, .285), (-3.345, -.42, .245)], .021, k=30)], M['exhaust'], 40)
    v = np.array([(-.050, .030), (-.012, -.030), (.012, -.030), (.050, .030), (.040, .030), (.008, -.018), (-.008, -.018), (-.040, .030)]); y = np.linspace(-.56, .56, 24); P = np.concatenate([np.stack([np.full(24, -2.47) + a, y, .292 + b * (1 - .35 * np.abs(y / .56) ** 4)], -1) for a, b in v]); beam = Mesh(P, [(i * 24 + j, i * 24 + j + 1, ((i + 1) % 8) * 24 + j + 1, ((i + 1) % 8) * 24 + j) for i in range(8) for j in range(23)])
    add('Rear_Axle', [outward(beam), both(tube([(-2.18, -.57, .315), (-2.40, -.575, .295), (-2.62, -.60, .305), (-2.70, -.63, .308)], .030, k=30)), both(can((AXLE, -.665, .308), 1, .06, .055, .055, 24)), both(can((-2.60, -.50, .318), 1, .13, .062, .012, 24))], M['cast'], 40)
    a = np.linspace(0, 2 * np.pi * 5.2, 190); add('Rear_Springs', both(tube(np.stack([-2.60 + .052 * np.cos(a), -.50 + .052 * np.sin(a), .325 + .20 * a / a[-1]], -1), .0062, 8, 190)), M['spring'], 60)
    add('Rear_Dampers', [both(tube([(-2.79, -.60, .235), (-2.76, -.575, .42)], .023)), both(tube([(-2.765, -.58, .40), (-2.735, -.555, .62)], .010))], M['cast'], 40)
    add('Fuel_Tank', box((.44, .92, .10), [-2.02, -.02, .222], np.eye(3), .030), M['liner'], 40)
    add('Sill_Flange', [both(box((1.70, .0030, .034), [-1.36, -.722, .196], np.eye(3), .001))] + [both(box((.075, .012, .020), [x, -.722, .182], np.eye(3), .003)) for x in (-.62, -2.05)], M['dark'])
    add('Front_Arms', [both(tube([(.02, -.30, .222), (.01, -.50, .205), (0., -.665, .208)], .021, k=24)), both(tube([(-.26, -.32, .225), (-.12, -.50, .206), (0., -.665, .208)], .017, k=24))], M['cast'], 40)
