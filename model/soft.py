"""Soft and moulded shapes: a solid described by its distance field, turned into a mesh with exact normals."""
import math, os
import numpy as np, bpy, openvdb as vdb
from meshops import sdf as sdf2, unit, fillet, resample, Mesh
FINE = float(os.environ.get('DRAFT', 1)); T = np.float32


def cut(a, b, r=0.):
    """Both at once, with a rounded edge."""
    if r <= 0: return np.maximum(a, b)
    return np.hypot(np.maximum(a + r, 0), np.maximum(b + r, 0)) - r + np.minimum(np.maximum(a + r, b + r), 0)


def less(a, b, r=0.): return cut(a, -b, r)
def fuse(a, b, r=0.):
    """Either one, with a filled corner."""
    if r <= 0: return np.minimum(a, b)
    h = np.maximum(r - np.abs(a - b), 0) / r; return np.minimum(a, b) - h * h * r / 4


def step(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bell(d, w): return np.exp(-(d / w) ** 2)


def dist(line, X, Y, closed=False):
    """Distance in a plane to a drawn line (points n x 2). X, Y may be open grids."""
    X, Y = np.broadcast_arrays(X, Y); shp = X.shape; q = np.stack([X.ravel(), Y.ravel()], -1).astype(T); l = np.asarray(line, T); a, b = (l, np.roll(l, -1, 0)) if closed else (l[:-1], l[1:]); best = np.full(len(q), 1e9, T)
    for i in range(0, len(q), 60000):
        p = q[i:i + 60000, None]; e = (b - a)[None]; t = np.clip(((p - a[None]) * e).sum(-1) / np.maximum((e * e).sum(-1), 1e-12), 0, 1)[..., None]; best[i:i + 60000] = np.sqrt((((a[None] + e * t) - p) ** 2).sum(-1).min(1))
    return best.reshape(shp)


class Grid:
    """A box of space cut in cells of size h, in its own frame (R: axes as columns, at: origin)."""
    def __init__(s, lo, hi, h, at=(0, 0, 0), R=None):
        s.h = h = h * FINE; s.lo = np.asarray(lo, float); s.a = [np.arange(l, u + h, h, dtype=T) for l, u in zip(lo, hi)]; s.X, s.Y, s.Z = s.a[0][:, None, None], s.a[1][None, :, None], s.a[2][None, None, :]; s.at = np.asarray(at, float); s.R = np.eye(3) if R is None else np.asarray(R, float); s.shape = tuple(len(q) for q in s.a)
    def flat(s, plane):
        """The two open axes of a plane, shaped so results spread over the third."""
        i, j = 'xyz'.index(plane[0]), 'xyz'.index(plane[1]); return [s.X, s.Y, s.Z][i], [s.X, s.Y, s.Z][j]
    def poly(s, plane, pts, r=0., seg=6):
        """Signed distance to an outline drawn in a plane, corners rounded by r."""
        p = np.asarray(pts, float); p = fillet(p, r, seg) if np.any(np.asarray(r) > 0) else p; A, B = np.broadcast_arrays(*s.flat(plane)); return sdf2(p, A.ravel(), B.ravel()).reshape(A.shape).astype(T)
    def line(s, plane, pts, closed=False): return dist(pts, *s.flat(plane), closed)
    def box(s, c, size, r=.004, R=None):
        q = [s.X - c[0], s.Y - c[1], s.Z - c[2]]
        if R is not None: R = np.asarray(R, float); q = [sum(q[j] * T(R[j, i]) for j in range(3)) for i in range(3)]
        d = [np.abs(v) - (z / 2 - r) for v, z in zip(q, size)]; o = np.sqrt(sum(np.maximum(v, 0) ** 2 for v in d)); return (o + np.minimum(np.maximum(np.maximum(d[0], d[1]), d[2]), 0) - r).astype(T)
    def ball(s, c, r): r = np.broadcast_to(np.asarray(r, float), 3); k = np.sqrt(sum(((q - a) / b) ** 2 for q, a, b in zip((s.X, s.Y, s.Z), c, r))); return ((k - 1) * r.min()).astype(T)
    def rod(s, a, b, r, r2=None, flat=False, edge=.002):
        """Cylinder or cone from a to b; round ends, or flat ones with a small rounded edge."""
        a, b = np.asarray(a, float), np.asarray(b, float); e = b - a; L = np.linalg.norm(e); e = e / L; t = (s.X - a[0]) * T(e[0]) + (s.Y - a[1]) * T(e[1]) + (s.Z - a[2]) * T(e[2]); d2 = (s.X - a[0]) ** 2 + (s.Y - a[1]) ** 2 + (s.Z - a[2]) ** 2 - t * t; q = np.sqrt(np.maximum(d2, 0)); r2 = r if r2 is None else r2; R = r + (r2 - r) * np.clip(t / L, 0, 1)
        if flat: return cut(q - R, np.abs(t - L / 2) - L / 2, edge).astype(T)
        o = np.maximum(np.maximum(-t, t - L), 0); return (np.hypot(q, o) - R).astype(T)
    def tube(s, pts, r, wave=0., pitch=.006):
        """A hose along a path; r may change along it; wave makes a ribbed one."""
        p = np.asarray(pts, float); r = np.broadcast_to(np.asarray(r, float), len(p)); out = np.full(s.shape, .05, T); L = 0.
        for i in range(len(p) - 1):
            lo, hi = np.minimum(p[i], p[i + 1]) - r.max() - .012, np.maximum(p[i], p[i + 1]) + r.max() + .012; k = [slice(max(0, int((l - q[0]) / s.h)), max(0, int((u - q[0]) / s.h) + 2)) for l, u, q in zip(lo, hi, s.a)]
            e = p[i + 1] - p[i]; n = np.linalg.norm(e)
            if any(len(range(*v.indices(m))) == 0 for v, m in zip(k, s.shape)) or n < 1e-9: L += n; continue
            X, Y, Z = s.a[0][k[0]][:, None, None] - T(p[i][0]), s.a[1][k[1]][None, :, None] - T(p[i][1]), s.a[2][k[2]][None, None, :] - T(p[i][2]); t = np.clip((X * T(e[0]) + Y * T(e[1]) + Z * T(e[2])) / T(n * n), 0, 1); d = np.sqrt((X - t * T(e[0])) ** 2 + (Y - t * T(e[1])) ** 2 + (Z - t * T(e[2])) ** 2) - (r[i] + (r[i + 1] - r[i]) * t)
            if wave: d = d + wave * np.cos((L + t * n) * T(2 * math.pi / pitch))
            out[tuple(k)] = np.minimum(out[tuple(k)], d); L += n
        return out
    def full(s, d): return np.broadcast_to(d, s.shape).astype(T)
    def mesh(s, d): return Solid(s, s.full(d))


def spline(pts, n=40):
    """A smooth path through a few points."""
    p = np.asarray(pts, float); t = np.concatenate([[0], np.cumsum(np.sqrt(np.linalg.norm(np.diff(p, axis=0), axis=1)))]); m = len(p); A = np.zeros((m, m)); B = np.zeros((m, p.shape[1])); h = np.diff(t); A[0, 0] = A[-1, -1] = 1
    for i in range(1, m - 1): A[i, i - 1], A[i, i], A[i, i + 1] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]; B[i] = 6 * ((p[i + 1] - p[i]) / h[i] - (p[i] - p[i - 1]) / h[i - 1])
    M = np.linalg.solve(A, B); f = np.linspace(0, t[-1], n); k = np.clip(np.searchsorted(t, f, side='right') - 1, 0, m - 2); a, b = (t[k + 1] - f)[:, None], (f - t[k])[:, None]; H = h[k][:, None]
    return (M[k] * a ** 3 + M[k + 1] * b ** 3) / (6 * H) + (p[k] / H - M[k] * H / 6) * a + (p[k + 1] / H - M[k + 1] * H / 6) * b


class Solid:
    """The surface of a distance field: local points L, world points P, faces F (n x 4), normals N."""
    def __init__(s, g, d):
        v = vdb.FloatGrid(1.); v.copyFromArray(d); P, F = v.convertToQuads(0.); s.g = g; s.L = g.lo + P * g.h; n = np.empty((len(P), 3))
        for i in range(3): e = np.zeros(3); e[i] = .9; n[:, i] = s.at(d, P + e) - s.at(d, P - e)
        n = unit(n); s.F = np.asarray(F, np.int64); a, b, c = (P[s.F[:, k]] for k in (0, 1, 2))
        if len(F) and (np.cross(b - a, c - a) * n[s.F[:, 0]]).sum(1).mean() < 0: s.F = s.F[:, ::-1]
        if np.linalg.det(g.R) < 0: s.F = s.F[:, ::-1]
        s.n = n; s.P = s.L @ g.R.T + g.at; s.N = n @ g.R.T; s.C = s.L[s.F].mean(1) if len(F) else np.zeros((0, 3))
    def snap(s, *fs):
        """Pull points that lie close to a colour line onto it, so the line is smooth. fs: distance to each line from local points."""
        for f in fs:
            e = 4e-4; d = f(s.L); k = np.nonzero(np.abs(d) < .62 * s.g.h)[0]; p = s.L[k]; G = np.stack([(f(p + v) - f(p - v)) / (2 * e) for v in np.eye(3) * e], -1); G -= (G * s.n[k]).sum(1, keepdims=True) * s.n[k]; q = (G * G).sum(1, keepdims=True); m = d[k][:, None] * G / np.maximum(q, .2); s.L[k] = p - m
        s.P = s.L @ s.g.R.T + s.g.at; s.C = s.L[s.F].mean(1); return s
    def drop(s, bad):
        """Leave out faces nobody can ever see (bad: a test on their middles)."""
        s.F = s.F[~bad(s.C)]; u = np.unique(s.F); m = np.full(len(s.P), -1); m[u] = np.arange(len(u)); s.F = m[s.F]; s.P, s.N, s.L, s.n = s.P[u], s.N[u], s.L[u], s.n[u]; s.C = s.L[s.F].mean(1); return s
    @staticmethod
    def at(d, p):
        m = np.array(d.shape) - 1.001; p = np.clip(p, 0, m); i = p.astype(int); f = (p - i).astype(T); out = 0.
        for k in range(8): o = [(k >> j) & 1 for j in range(3)]; w = np.prod([f[:, j] if o[j] else 1 - f[:, j] for j in range(3)], axis=0); out = out + w * d[i[:, 0] + o[0], i[:, 1] + o[1], i[:, 2] + o[2]]
        return out


def put(name, m, mats, which=None, uv=None, mirror=False, move=None):
    """A Solid as a Blender object. which: material number for each face; uv: metres on the surface for each point."""
    P, N, F = m.P.copy(), m.N.copy(), m.F
    if move is not None: P = P + np.asarray(move)
    if mirror: P[:, 1] *= -1; N[:, 1] *= -1; F = F[:, ::-1]
    me = bpy.data.meshes.new(name); n = len(F); me.vertices.add(len(P)); me.vertices.foreach_set('co', P.astype(T).ravel()); me.loops.add(n * 4); me.loops.foreach_set('vertex_index', F.astype(np.int32).ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 4, 4, dtype=np.int32))
    me.update(calc_edges=True); me.polygons.foreach_set('use_smooth', np.ones(n, bool))
    for k in (mats if isinstance(mats, (list, tuple)) else [mats]): me.materials.append(k)
    if which is not None: me.polygons.foreach_set('material_index', np.asarray(which, np.int32))
    if uv is not None: l = me.uv_layers.new(name='uv'); l.data.foreach_set('uv', np.asarray(uv, T)[F.ravel()].ravel())
    me.validate(); me.normals_split_custom_set_from_vertices(N.tolist()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def tilt(deg, at=(0, 0, 0)):
    """Axes leaning back by an angle: x forwards out of the seat, y across, z up along it."""
    a = math.radians(deg); return np.array([[math.cos(a), 0, -math.sin(a)], [0, 1, 0], [math.sin(a), 0, math.cos(a)]])


class Bend:
    """A path in the car's side plane (x, z). Shapes are drawn flat as (s along it, y across, h above it) and follow the bends."""
    def __init__(s, pts, n=400): s.c = spline(pts, n); d = np.linalg.norm(np.diff(s.c, axis=0), axis=1); s.s = np.concatenate([[0], np.cumsum(d)]); s.L = s.s[-1]; t = unit(np.gradient(s.c, axis=0)); s.t = t; s.n = np.stack([t[:, 1], -t[:, 0]], -1); s.n *= np.sign(s.n[n // 2, 1])
    def at(s, q):
        q = np.atleast_2d(np.asarray(q, float)); f = lambda a: np.stack([np.interp(q[:, 0], s.s, a[:, i]) for i in (0, 1)], -1); c, t, n = f(s.c), unit(f(s.t)), unit(f(s.n)); over = (np.minimum(q[:, 0], 0) + np.maximum(q[:, 0] - s.L, 0))[:, None]; c = c + t * over; p = c + n * q[:, 2:3]; return np.c_[p[:, 0], q[:, 1], p[:, 1]], t, n
    def solid(s, m):
        P, t, n = s.at(m.L); N = m.n; m.P = P; m.N = np.c_[t[:, 0] * N[:, 0] + n[:, 0] * N[:, 2], N[:, 1], t[:, 1] * N[:, 0] + n[:, 1] * N[:, 2]]; k = m.F[:200]; e = np.cross(P[k[:, 1]] - P[k[:, 0]], P[k[:, 2]] - P[k[:, 0]])
        if len(k) and (e * m.N[k[:, 0]]).sum(1).mean() < 0: m.F = m.F[:, ::-1]
        return m
    def mesh(s, m): P, t, n = s.at(m.P); return Mesh(P, m.F)
    def frame(s, q): P, t, n = s.at([q]); return P[0], np.array([[t[0, 0], 0, n[0, 0]], [0, 1, 0], [t[0, 1], 0, n[0, 1]]])
