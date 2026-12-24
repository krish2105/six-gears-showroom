"""Turning outlines into panels, bars and solids in Blender."""
import math, os, sys
import numpy as np, bpy
from mathutils import Matrix, Vector
from mathutils.geometry import delaunay_2d_cdt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from meshops import Mesh, join, sdf, add_hem, resample, sweep, revolve, unit, rbox, bead, fillet, outward
from skin import SMAX


DRAFT = float(os.environ.get('DRAFT', 1))                            # bigger numbers build faster, coarser meshes for checking


def inset(poly, d, fixed=None):
    """Move an outline inwards by d; points on the centre line stay on it."""
    p = np.asarray(poly, float); a = np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])
    if a < 0: p = p[::-1]
    e = unit(np.roll(p, -1, 0) - p); n = np.stack([-e[:, 1], e[:, 0]], -1); m = n + np.roll(n, 1, 0); m = m / np.maximum((m * n).sum(1, keepdims=True), .5)
    q = p + m * d
    if fixed is not None: on = np.abs(p[:, 0] - fixed) < 1e-6; q[on, 0] = fixed
    return q


def dedupe(p, eps=2e-4):
    p = np.asarray(p, float); keep = [0]
    for i in range(1, len(p)):
        if np.linalg.norm(p[i] - p[keep[-1]]) > eps: keep.append(i)
    if np.linalg.norm(p[keep[-1]] - p[0]) < eps: keep.pop()
    return p[keep]


def even(poly, step, corner=25):
    """Even spacing round a closed outline, keeping its corners."""
    p = dedupe(poly); n = len(p); a = unit(p - np.roll(p, 1, 0)); b = unit(np.roll(p, -1, 0) - p); c = np.nonzero((a * b).sum(1) < math.cos(math.radians(corner)))[0]
    if len(c) < 2: return resample(p, step, True)
    out = []
    for i, j in zip(c, np.roll(c, -1)):
        run = p[np.arange(i, j + 1 if j > i else j + n + 1) % n]; out.append(resample(run, step)[:-1])
    return np.concatenate(out)


def fill(loops, points, keep):
    """Triangles between outlines (first loop outside, others holes, or any union); keep(xy) says what stays."""
    V, E = [], []
    for l in loops: k = len(V); V += [Vector(q) for q in l]; E += [(k + i, k + (i + 1) % len(l)) for i in range(len(l))]
    V += [Vector(q) for q in points]
    v, _, f, *_ = delaunay_2d_cdt(V, E, [], 0, 1e-7); v = np.array([tuple(q) for q in v]); f = np.array(f); return v, f[keep(v[f].mean(1))]


CLEAR = 1.25                                                                 # grid points keep this many widths away from a drawn line


def grid_in(loops, step, pad=.45, rows=()):
    lo, hi = loops[0].min(0), loops[0].max(0); x, y = np.arange(lo[0], hi[0], step), np.arange(lo[1], hi[1], step * .866)
    X, Y = np.meshgrid(x, y); X = X + (np.arange(len(y)) % 2)[:, None] * step / 2; q = np.stack([X.ravel(), Y.ravel()], -1)
    rows = [(resample(np.asarray(r, float), d), d, *k) for r, d, *k in rows]                    # as close together along the line as it is wide: triangles must not reach across it
    side = [(r[:, ::-1], d) for r, d, *k in rows if k]; rows = [(r, d) for r, d, *k in rows if not k]
    for r, d in side:                                               # the same for a line that runs up the outline instead of along it
        near = (np.abs(np.interp(q[:, 1], r[:, 0], r[:, 1]) - q[:, 0]) < CLEAR * d) & (q[:, 1] > r[:, 0].min()) & (q[:, 1] < r[:, 0].max()); q = q[~near]
    q = np.concatenate([q] + [np.stack([r[:, 1] + k, r[:, 0]], -1) for r, d in side for k in (-d * .8, -d * .4, 0, d * .4, d * .8)])
    for r, d in rows:                                               # rows of points along a style line; clear the grid beside them
        near = np.abs(np.interp(q[:, 0], r[:, 0], r[:, 1]) - q[:, 1]) < CLEAR * d; near &= (q[:, 0] > r[:, 0].min()) & (q[:, 0] < r[:, 0].max()); q = q[~near]
    q = np.concatenate([q] + [np.stack([r[:, 0], r[:, 1] + k], -1) for r, d in rows for k in (-d * .8, -d * .4, 0, d * .4, d * .8)])
    d = sdf(loops[0], q[:, 0], q[:, 1])
    for h in loops[1:]: d = np.maximum(d, -sdf(h, q[:, 0], q[:, 1]))
    return q[d < -pad * step]


def trails(q, lines):
    """Clear the grid beside any drawn line and lay neat rows of points along it instead."""
    for l, d in lines:
        l = resample(np.asarray(l, float), d); t = unit(np.gradient(l, axis=0)); n = np.stack([-t[:, 1], t[:, 0]], -1); lo, hi = l.min(0) - CLEAR * d, l.max(0) + CLEAR * d; near = ((q > lo) & (q < hi)).all(1); i = np.nonzero(near)[0]; kill = np.zeros(len(q), bool)
        for c in range(0, len(i), 3000): j = i[c:c + 3000]; kill[j] = ((q[j, None] - l[None]) ** 2).sum(-1).min(1) < (CLEAR * d) ** 2
        q = np.concatenate([q[~kill]] + [l + n * d * k for k in (-.8, -.4, 0, .4, .8)])
    return q


def panel(P, N, loops, gap=.0035, step=.008, edge=.004, rows=(), hem=.013, r=.0016, centre=None, half=True, off=0., lines=(), ring=False):
    step, edge = step * DRAFT, edge * min(DRAFT, 1.6)
    """A body panel: a piece of a surface with a real gap round it and rolled, folded edges. P(u, v), N(u, v) give the surface."""
    L = [even(inset(loops[0], gap / 2, centre), edge)] + [even(inset(h, -gap / 2, centre), edge) for h in loops[1:]]
    def keep(c):
        d = sdf(L[0], c[:, 0], c[:, 1])
        for h in L[1:]: d = np.maximum(d, -sdf(h, c[:, 0], c[:, 1]))
        return d < 0
    deep = lambda q: np.max([sdf(L[0], q[:, 0], q[:, 1])] + [-sdf(h, q[:, 0], q[:, 1]) for h in L[1:]], 0)
    if ring:                                                        # two calm rows of points just inside every edge: light and shade then follow the edge instead of zigzagging along it
        q = grid_in(L, step); q = q[deep(q) < -3.4 * edge]; N_ = np.concatenate([inset(l, edge * k * (1 if i == 0 else -1), centre) for i, l in enumerate(L) for k in (1.1, 2.4)]); e = -deep(N_); on = np.concatenate([np.full(len(l), edge * k) for l in L for k in (1.1, 2.4)]); q = np.concatenate([q, N_[e > on * .9]]); lines = [(r[0], r[1]) for r in rows] + list(lines)
    else: q = grid_in(L, step, rows=rows)
    if lines: q = trails(q, lines); q = q[deep(q) < -.3 * min(step, edge)]
    v, f = fill(L, q, keep); used = np.unique(f); m = np.full(len(v), -1); m[used] = np.arange(len(used)); v, f = v[used], m[f]
    X, n = P(v[:, 0], v[:, 1]), N(v[:, 0], v[:, 1])
    if centre is not None: X[np.abs(v[:, 0] - centre) < 1e-6, 1] = 0; n[np.abs(v[:, 0] - centre) < 1e-6, 1] = 0
    if off: X = X + n * off
    flip = (np.cross(X[f[:, 1]] - X[f[:, 0]], X[f[:, 2]] - X[f[:, 0]]) * n[f[:, 0]]).sum(1) < 0; f[flip] = f[flip][:, ::-1]
    me = Mesh(X, f.tolist(), n)
    if hem: me = add_hem(me, r, hem)
    return me.whole() if centre is not None else (both(me) if half else me)


def both(m):
    """The part and its mirror image."""
    q = m.mirrored(); return Mesh(np.concatenate([m.P, q.P]), m.F + [tuple(i + len(m.P) for i in f) for f in q.F], None if m.N is None else np.concatenate([m.N, q.N]), None if m.M is None else list(m.M) * 2)


def plate(polys, step, top, depth, edge=.003, bevel=.0010, flare=0.):
    """Union of flat outlines: a shaped top face with bevelled edges and walls running down to `depth(xy)`.
    Returns the top (with its bevel) and the walls. Everything is in the outline's own plane, z towards the viewer."""
    L = [even(p, edge) for p in polys]; allp = np.concatenate(L); lo, hi = allp.min(0), allp.max(0)
    inside = lambda c: np.min([sdf(l, c[:, 0], c[:, 1]) for l in L], 0)
    X, Y = np.meshgrid(np.arange(lo[0], hi[0], step), np.arange(lo[1], hi[1], step)); q = np.stack([X.ravel(), Y.ravel()], -1); q = q[inside(q) < -.5 * step]
    v, f = fill(L, q, lambda c: inside(c) < 0); a = v[f]; w = (a[:, 1, 0] - a[:, 0, 0]) * (a[:, 2, 1] - a[:, 0, 1]) - (a[:, 1, 1] - a[:, 0, 1]) * (a[:, 2, 0] - a[:, 0, 0]); f = f[np.abs(w) > 1e-12]; w = w[np.abs(w) > 1e-12]; f[w < 0] = f[w < 0][:, ::-1]
    e = {}
    for t in f.tolist():
        for i, j in ((0, 1), (1, 2), (2, 0)): e[(t[i], t[j])] = 1
    B = [(i, j) for i, j in e if (j, i) not in e]; out = {}
    for i, j in B:
        d = v[j] - v[i]; n = np.array([d[1], -d[0]]) / max(np.linalg.norm(d), 1e-9)
        for k in (i, j): out[k] = out.get(k, 0) + n
    ids = list(out); pos = {k: i for i, k in enumerate(ids)}; nn = unit(np.array([out[k] for k in ids])); b = v[ids]; n0 = len(v); z = top(v); zb = z[ids]
    P = np.concatenate([np.c_[v, z], np.c_[b + nn * bevel * .7, zb - bevel * .3], np.c_[b + nn * bevel, zb - bevel]]); F = f.tolist(); m = len(ids)
    for i, j in B: a_, b_ = pos[i], pos[j]; F += [(j, i, n0 + a_, n0 + b_), (n0 + b_, n0 + a_, n0 + m + a_, n0 + m + b_)]
    T = Mesh(P, F); zd = np.minimum(depth(b), zb - bevel - .001); W = Mesh(np.concatenate([np.c_[b + nn * bevel, zb - bevel], np.c_[b + nn * (bevel + flare), zd]]), [(pos[j], pos[i], m + pos[i], m + pos[j]) for i, j in B]); return T, W


def bar(P, N, w, h, r=None, closed=False, scale=None, k=3):
    """A bar with rounded edges along a path; w across, h outwards."""
    r = min(w, h) * .3 if r is None else r; return sweep(P, N, rbox(w, h, r, k), closed, scale=scale)


def box(size, at, R=np.eye(3), r=.002):
    x, y, z = size; m = sweep(np.array([[0, 0, -z / 2], [0, 0, z / 2]]), np.array([[1., 0, 0], [1, 0, 0]]), rbox(y, x, min(r, x * .45, y * .45), 3)); return Mesh(m.P @ np.asarray(R).T + np.asarray(at), m.F)


def place(m, at, R): return Mesh(m.P @ np.asarray(R).T + np.asarray(at), m.F, None if m.N is None else m.N @ np.asarray(R).T)


def frame(n, up=(0, 0, 1.)):
    """Axes for something facing n: right, up, outwards (as matrix columns)."""
    n = unit(np.asarray(n, float)); r = unit(np.cross(up, n)); return np.stack([r, np.cross(n, r), n], 1)


def add(name, m, mat, smooth=35, coll=None):
    if isinstance(m, (list, tuple)): m = join([Mesh(q.P, q.F) for q in m]) if any(q.N is None for q in m) else join(list(m))
    me = bpy.data.meshes.new(name); me.from_pydata(m.P.tolist(), [], m.F); me.update(); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); me.materials.append(mat)
    if m.M is not None and mat.name == 'Paint': me.materials.append(bpy.data.materials['Gap']); me.polygons.foreach_set('material_index', np.array(m.M, dtype=np.int32))
    if m.N is not None: me.normals_split_custom_set_from_vertices(unit(m.N).tolist())
    elif smooth: me.set_sharp_from_angle(angle=math.radians(smooth))
    o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o); return o
