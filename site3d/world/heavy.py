"""A city bus, a painted lorry and an auto-rickshaw, built from curved panels, with soft shadow in every corner. All shapes and liveries are our own.
blender -b --factory-startup -P heavy.py      -> build/heavy.npz (kind_V, _N, _C, _F; colour in the first three numbers, what it is made of + how much sky it sees in the fourth)"""
import sys, os, json, math, time; H = os.path.dirname(os.path.abspath(__file__)); import bpy, numpy as np; from mathutils.bvhtree import BVHTree; from mathutils import Vector
B = os.path.join(H, '..', 'build'); MATT, PAINT, GLASS, METAL, HEAD, TAIL, LIT = range(7); t0 = time.time(); rng = np.random.default_rng(4); bpy.ops.wm.read_factory_settings(use_empty=True)
BLACK, RUBBER, DARKG, STEEL, WHITE = (.022, .022, .024), (.017, .017, .018), (.012, .015, .018), (.42, .43, .45), (.72, .70, .65); P = []
def add(v, f, col, kind=MATT): P.append((np.asarray(v, float), [tuple(q) for q in f], tuple(col), kind))
def cells(G, mat, close=False): # a net of points; mat(i, j) names each cell
    G = np.asarray(G, float); a, b = G.shape[:2]; D = {}; [D.setdefault(mat(i, j), []).append((i * b + j, (i + 1) % a * b + j, (i + 1) % a * b + j + 1, i * b + j + 1)) for i in range(a if close else a - 1) for j in range(b - 1)]
    for m, f in D.items():
        if m is None: continue
        f = np.array(f); u, k = np.unique(f, return_inverse=True); add(G.reshape(-1, 3)[u], k.reshape(-1, 4), *m)
def box(lo, hi, col, kind=MATT, r=.012): # a block with softened edges
    lo, hi = np.minimum(lo, hi).astype(float), np.maximum(lo, hi).astype(float); r = min(r, *(hi - lo) * .3); q, f = [], []; n = 0; S = [(0, 1, 2), (1, 2, 0), (2, 0, 1)]; idx = {}
    for a, b, c in S:
        for s in (0, 1):
            for x, y in ((0, 0), (1, 0), (1, 1), (0, 1)): p = np.empty(3); p[a] = (lo, hi)[s][a]; p[b] = lo[b] + r if x == 0 else hi[b] - r; p[c] = lo[c] + r if y == 0 else hi[c] - r; idx[a, s, x, y] = len(q); q.append(p)
            k = [idx[a, s, *e] for e in ((0, 0), (1, 0), (1, 1), (0, 1))]; f.append(k if s else k[::-1])
    for a, b, c in S: # the twelve softened edges, then the eight corners
        for s in (0, 1):
            for t in (0, 1): k = [idx[a, s, t, 0], idx[a, s, t, 1], idx[b, t, 1, s], idx[b, t, 0, s]]; f.append(k if s == t else k[::-1])
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1): k = [idx[0, x, y, z], idx[1, y, z, x], idx[2, z, x, y]]; f.append(k if (x + y + z) % 2 else k[::-1])
    add(q, f, col, kind)
def lathe(prof, at, axis, mats, n=28): # turned parts: prof = (along the axis, radius)
    at = np.array(at, float); w = np.array(axis, float); u = np.cross(w, (0, 0, 1) if abs(w[2]) < .9 else (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(w, u); G = [[at + w * s + r * (u * math.cos(a) + v * math.sin(a)) for s, r in prof] for a in np.arange(n) * 2 * math.pi / n]; cells(G, lambda i, j: mats[j], True)
def tube(path, r, col, kind=MATT, n=8):
    path = [np.array(p, float) for p in path]
    for a, b in zip(path, path[1:]): d = b - a; l = np.linalg.norm(d); lathe([(0, 0), (0, r), (l, r), (l, 0)], a, d / l, [(col, kind)] * 3, n)
def wheel(x, y, r, w, rim, holes=8, kind=METAL): # y: outer face of the tyre
    s = math.copysign(1, y); ty = [(-w, r * .58), (-w, r * .93), (-w * .88, r), (-w * .12, r), (0, r * .94), (-.012, r * .80), (-.004, r * .72), (-.022, r * .60)]; m = [(RUBBER, MATT)] * 7; lathe(ty, (x, y, r), (0, s, 0), m, 36)
    lathe([(-.022, r * .60), (-.012, r * .575), (-.05, r * .54), (-.085, r * .36), (-.05, r * .30), (-.01, r * .24), (.02, r * .20), (.028, r * .10), (.028, 0)], (x, y, r), (0, s, 0), [(rim, kind)] * 8, 36)
    for i in range(holes): a = i * 2 * math.pi / holes; lathe([(0, .0), (0, r * .055)], (x + r * .45 * math.cos(a), y - s * .058, r + r * .45 * math.sin(a)), (0, s, 0), [(BLACK, MATT)], 10); lathe([(0, r * .022), (.02, r * .02), (.02, 0)], (x + r * .27 * math.cos(a + .2), y - s * .03, r + r * .27 * math.sin(a + .2)), (0, s, 0), [(STEEL, METAL)] * 2, 6)
def arch(x, y, r, col=BLACK): # the dark opening around a wheel, with a lip
    s = math.copysign(1, y); a = np.linspace(-.42, math.pi + .42, 26); c = [(x, y + s * .003, r * .9)] + [(x + r * math.cos(t), y + s * .003, r * .9 + r * math.sin(t)) for t in a]; f = [(0, i, i + 1) if s < 0 else (0, i + 1, i) for i in range(1, len(c) - 1)]; add(c, f, (.006, .006, .006))
    G = [[(x + q * math.cos(t), y + s * h, r * .9 + q * math.sin(t)) for q, h in ((r, 0), (r * 1.0, .018), (r * 1.09, .018), (r * 1.10, 0))] for t in a]; cells(G if s > 0 else G[::-1], lambda i, j: (col, MATT))
def words(text, size, at, col, face='x-', kind=MATT, depth=.004):
    c = bpy.data.curves.new('t', 'FONT'); c.body = text; c.size = size; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.extrude = depth; c.resolution_u = 2; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); m = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v = np.array([q.co[:] for q in m.vertices]); f = [tuple(p.vertices) for p in m.polygons]; bpy.data.objects.remove(o)
    v = np.stack([-v[:, 2], -v[:, 0], v[:, 1]], -1) if face == 'x-' else np.stack([v[:, 2], v[:, 0], v[:, 1]], -1) if face == 'x+' else np.stack([v[:, 0], -v[:, 2], v[:, 1]], -1) if face == 'y-' else np.stack([-v[:, 0], v[:, 2], v[:, 1]], -1); add(v + np.array(at, float), f, col, kind)
def shell(xs, half, front, back, mat, fmat, bmat, cols=14): # sides and roof from half(x) = [(y, z) from the sill to the middle of the roof], closed at both ends by curved panels
    H_ = [np.array(half(x), float) for x in xs]; n = len(H_[0]); fx = lambda k, y, z, w: k(z) - (abs(y) / max(w, .01)) ** 6 * .16
    G = [[(x if 0 < i < len(xs) - 1 else (fx(front, h[j, 0], h[j, 1], h[0, 0]) if i else back(h[j, 1]) + (abs(h[j, 0]) / h[0, 0]) ** 6 * .10), h[j, 0], h[j, 1]) for j in range(n)] for i, (x, h) in enumerate(zip(xs, H_))]
    cells(G[::-1], lambda i, j: mat(len(xs) - 2 - i, j)); cells([[(p[0], -p[1], p[2]) for p in r] for r in G], lambda i, j: mat(i, j)); s = np.linspace(-1, 1, cols + 1)
    for h, k, m, sg in ((H_[-1], front, fmat, 1), (H_[0], back, bmat, -1)): w = h[0, 0]; g = [[((fx(k, h[j, 0] * e, h[j, 1], w) if sg > 0 else k(h[j, 1]) + (abs(h[j, 0] * e) / w) ** 6 * .10), h[j, 0] * e, h[j, 1]) for j in range(n)] for e in (s if sg > 0 else s[::-1])]; cells(g, lambda i, j: m(i if sg > 0 else cols - 1 - i, j))
def round_top(w, zs, top, r): # a side going up through the given heights, then a rounded roof edge
    a = np.linspace(0, math.pi / 2, 6); return [(w - .03 * max(0, z - 1.2), z) for z in zs] + [(w - .03 * (top - r - 1.2) - r + r * math.cos(t), top - r + r * math.sin(t)) for t in a] + [(w * .45, top + .025), (0, top + .035)]
out = {}
def done(name):
    global P
    V, C, T, N, K = [], [], [], [], []; n = 0; allv, allf = [], []; m = 0
    for v, f, col, kind in P: allv += [Vector(q) for q in v]; allf += [tuple(int(i) + m for i in q) for q in f]; m += len(v)
    tree = BVHTree.FromPolygons(allv, allf); g = np.arange(48) + .5; ph = np.arccos(1 - 2 * g / 48); th = math.pi * (1 + 5 ** .5) * g; D = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1); DV = [Vector(d) for d in D]; memo = {}
    for v, f, col, kind in P:
        tri = np.array([t for q in f for t in ([(q[0], q[i], q[i + 1]) for i in range(1, len(q) - 1)])]); fn = np.cross(v[tri[:, 1]] - v[tri[:, 0]], v[tri[:, 2]] - v[tri[:, 0]]); ok = np.linalg.norm(fn, axis=1) > 1e-9; tri, fn = tri[ok], fn[ok]; un = fn / np.linalg.norm(fn, axis=1)[:, None]; at = {}
        for t, q in enumerate(tri):
            for i in q: at.setdefault(tuple(np.round(v[i], 4)), []).append(t)
        seen = {}
        for t, q in enumerate(tri):
            for i in q:
                near = [k for k in at[tuple(np.round(v[i], 4))] if un[k] @ un[t] > .78]; nn = fn[near].sum(0); nn /= np.linalg.norm(nn); key = (int(i), *np.round(nn, 2))
                if key not in seen:
                    seen[key] = n; n += 1; p = v[i]; mk = (*np.round(p, 2), *np.round(nn, 1))
                    if mk not in memo: o = Vector(p + nn * .012); c = D @ nn; s = sum(float(w) * (1 if d[2] >= 0 else .55 * min(1, .1 + max(abs(p[1] + d[1] * p[2] / max(-d[2], .05)) - 1.2, 0) + max(abs(p[0] + d[0] * p[2] / max(-d[2], .05)) - LEN / 2, 0))) for w, d in zip(c, DV) if w > .03 and tree.ray_cast(o, d, 5.)[0] is None); memo[mk] = min(1, s / max(1e-6, c[c > .03].sum()) * 1.25)
                    V.append(p); N.append(nn); C.append((*col, (kind + .06 + .88 * memo[mk] ** .7) / 8))
                T.append(seen[key])
    out[name + '_V'], out[name + '_N'], out[name + '_C'], out[name + '_F'] = np.array(V, np.float32), np.array(N, np.float32), np.array(C, np.float32), np.array(T, np.uint32); print('KIND', name, len(T) // 3, 'triangles', out[name + '_V'].min(0).round(2), out[name + '_V'].max(0).round(2), f'{time.time() - t0:.0f} s', flush=True); P = []
W1 = (1., 1., 1.)
# ---------------------------------------------------------------- the bus
LEN = 11.; zs = [.40, .52, .98, 1.10, 1.36, 1.42, 2.22, 2.28, 2.44]; NZ = len(zs); wins = [-4.95 + i * 1.27 for i in range(8)]; xs = sorted({-5.46, -5.28, *[w for w in wins], *[w + 1.16 for w in wins], 5.18, 5.30, 5.46})
half = lambda x: round_top(1.25, zs, 3.02, .24); cream = (.74, .68, .52); inside = {round(w, 3) for w in wins}
side = lambda i, j: ((.015, .018, .02), GLASS) if j == 5 and round(xs[i], 3) in inside else (cream, MATT) if j in (2, 4, 5, 6) else (cream, MATT) if j >= 8 else (W1, PAINT)
fr = lambda z: 5.46 - .10 * max(0, z - 1.2) ** 1.3; bk = lambda z: -5.46 + .03 * max(0, z - 1.2)
shell(xs, half, fr, bk, side, lambda i, j: ((.015, .018, .02), GLASS) if j in (4, 5, 6) and i not in (0, 13) else (cream, MATT) if j == 2 or j >= 9 else (W1, PAINT), lambda i, j: ((.015, .018, .02), GLASS) if j == 5 and 2 < i < 11 else (cream, MATT) if j in (2, 4, 6) or j >= 8 else (W1, PAINT))
for s in (1, -1): # window frames, half-open panes, bars, rub rails
    for w in wins:
        y = s * (1.25 - .03 * .62); [box((w + a, y - s * .02, 1.40), (w + a + .045, y + s * .012, 2.25), (.10, .10, .11), METAL) for a in (-.02, .56, 1.135)]; [box((w, y - s * .02, z), (w + 1.16, y + s * .012, z + .035), (.10, .10, .11), METAL) for z in (1.395, 2.225)]; [tube([(w + .02, y + s * .02, z), (w + 1.14, y + s * .02, z)], .009, (.45, .45, .46), METAL, 6) for z in (1.58, 1.74)]
    for z in (.98, 1.10): box((-5.3, s * 1.245, z - .014), (5.2, s * 1.268, z + .014), (.55, .55, .56), METAL)
    for x in np.arange(-4.6, 5., 1.27): box((x - .012, s * 1.247, .44), (x + .012, s * 1.256, .96), (.30, .30, .31))
    for x in (3.45, -3.05): arch(x, s * 1.252, .56); wheel(x, s * 1.262, .49, .30, (.42, .43, .44))
    tube([(5.30, s * 1.18, 2.55), (5.72, s * 1.40, 2.45), (5.72, s * 1.40, 2.20)], .016, BLACK); box((5.66, s * 1.30, 1.72), (5.74, s * 1.52, 2.20), BLACK, r=.03)
    for z, r in ((.80, .125), (.80, .0)): lathe([(0, .15), (.05, .14), (.055, .12), (.03, .0)], (5.40, s * .92, .82), (1, 0, 0), [(STEEL, METAL), (STEEL, METAL), ((1, .95, .86), HEAD)], 24)
    lathe([(0, .07), (.04, .065), (.045, 0)], (5.42, s * .66, .82), (1, 0, 0), [((.8, .3, .03), MATT)] * 2, 16); [lathe([(0, .075), (.03, .07), (.036, 0)], (-5.45, s * 1.02, z), (-1, 0, 0), [(c, k)] * 2, 18) for z, c, k in ((.86, (1, .05, .03), TAIL), (1.06, (.8, .3, .03), MATT))]
box((5.44, -.74, .60), (5.475, .74, 1.02), (.03, .03, .033), r=.03); [box((5.47, -.70, z), (5.49, .70, z + .022), (.62, .62, .63), METAL) for z in (.66, .74, .82, .90)]; box((5.38, -1.22, .36), (5.60, 1.22, .58), (.05, .05, .055), r=.05); box((-5.60, -1.22, .36), (-5.40, 1.22, .58), (.05, .05, .055), r=.05)
box((5.24, -.78, 2.50), (5.36, .78, 2.84), BLACK, r=.03); words('STATION ROAD  21', .19, (5.365, 0, 2.67), (1., .55, .10), 'x+', LIT, .002); box((5.395, -.02, 1.36), (5.45, .02, 2.42), (.08, .08, .085)); [tube([(5.455, s * .12, 1.40), (5.43, s * .66, 1.86)], .012, BLACK) for s in (1, -1)]
words('CITY BUS', .20, (-5.475, 0, 1.22), (.75, .72, .62)); words('KEEP DISTANCE', .12, (-5.49, 0, .80), (.85, .82, .72)); [tube([(-5.52, y, .62), (-5.52, y, 3.02), (-5.2, y, 3.10)], .014, STEEL, METAL) for y in (-.98, -.66)]; [tube([(-5.52, -.98, z), (-5.52, -.66, z)], .010, STEEL, METAL) for z in np.arange(.75, 3., .3)]
[box((x, -.45, 3.05), (x + .8, .45, 3.15), (.62, .60, .55), r=.05) for x in (-3.6, -.4, 2.6)]; [tube([(-4.6, s * .92, 3.13), (4.4, s * .92, 3.13)], .014, STEEL, METAL) for s in (1, -1)]; [box((x, -1.1, .22), (x + .9, 1.1, .5), (.03, .03, .03)) for x in (-5.2, -1.6, .6, 4.3)]; box((-5.1, -1.0, .40), (5.1, 1.0, .46), (.02, .02, .02))
box((3.98, 1.246, .46), (4.92, 1.262, 2.34), (.05, .05, .055)); [box((x, 1.258, .56), (x + .40, 1.272, 2.26), (.015, .018, .02), GLASS) for x in (4.02, 4.48)]; done('bus')
# ---------------------------------------------------------------- the lorry
LEN = 7.8; R_, Yw, Bl, Gr, Wd = (.50, .035, .025), (.78, .42, .02), (.03, .11, .38), (.03, .26, .10), (.30, .15, .055); zs = [.70, .95, 1.42, 1.50, 2.24, 2.32]; xs = [1.98, 2.18, 2.98, 3.08, 3.55, 3.62]
shell(xs, lambda x: round_top(1.14, zs, 2.62, .14), lambda z: 3.74 - .06 * max(0, z - 1.4), lambda z: 1.98, lambda i, j: (DARKG, GLASS) if j == 3 and i in (1, 3) else ((1, 1, 1), PAINT), lambda i, j: (DARKG, GLASS) if j == 3 and i not in (0, 13) else (Yw, MATT) if j == 1 else ((1, 1, 1), PAINT), lambda i, j: ((1, 1, 1), PAINT))
box((3.60, -1.17, .50), (3.96, 1.17, .76), (.70, .70, .69), METAL, .05); [box((3.955, -1.1 + i * .22, .52), (3.965, -.99 + i * .22, .74), (Yw, R_)[i % 2]) for i in range(11)]; box((3.70, -.72, .84), (3.80, .72, 1.34), (.035, .035, .04), r=.03); [box((3.79, -.70, z), (3.815, .70, z + .03), (.66, .66, .67), METAL) for z in (.90, 1.00, 1.10, 1.20)]
box((2.6, -1.16, 2.60), (3.86, 1.16, 2.66), Yw); box((3.72, -1.14, 2.62), (3.84, 1.14, 3.02), Yw, r=.03); words('SAFAR', .30, (3.846, 0, 2.82), R_, 'x+'); [lathe([(0, .07), (.004, 0)], (3.844, s * y, 2.82), (1, 0, 0), [(c, MATT)], 8) for s in (1, -1) for y, c in ((.72, Gr), (.92, Bl))]; box((3.70, -.02, 1.46), (3.755, .02, 2.36), (.9, .5, .05))
for s in (1, -1):
    lathe([(0, .15), (.05, .14), (.055, .12), (.03, 0)], (3.74, s * .92, 1.06), (1, 0, 0), [(STEEL, METAL), (STEEL, METAL), ((1, .95, .86), HEAD)], 24); tube([(3.55, s * 1.10, 2.25), (3.95, s * 1.38, 2.2), (3.95, s * 1.38, 1.7)], .015, STEEL, METAL); box((3.90, s * 1.28, 1.66), (3.96, s * 1.48, 2.16), BLACK, r=.03); tube([(3.80, s * .12, 1.52), (3.76, s * .62, 1.95)], .012, BLACK)
    box((2.22, s * 1.138, 1.20), (2.95, s * 1.146, 1.36), Yw); tube([(2.30, s * 1.16, 1.28), (2.46, s * 1.16, 1.28)], .016, STEEL, METAL); box((2.2, s * .82, .42), (2.9, s * 1.16, .50), STEEL, METAL)
    for x in (2.78,): arch(x, s * 1.142, .58, Yw); wheel(x, s * 1.13, .50, .27, (.60, .10, .04), 8, MATT)
    for x in (-1.95, -3.02): wheel(x, s * 1.13, .50, .25, (.60, .10, .04), 8, MATT); wheel(x, s * .86, .50, .24, (.10, .08, .07), 1, MATT)
    for k in range(5): z = 1.16 + k * .31; box((-3.92, s * 1.12, z), (1.80, s * 1.17, z + .285), (Wd, (.34, .06, .03), (.28, .14, .05), (.05, .13, .30), Wd)[k], r=.008)
    for x in np.linspace(-3.9, 1.72, 9): box((x, s * 1.165, 1.02), (x + .075, s * 1.215, 2.74), R_ if s else Yw, r=.01)
    for z in (1.10, 2.70): box((-3.95, s * 1.12, z), (1.84, s * 1.225, z + .07), Yw, r=.01)
    [lathe([(0, .10), (.006, 0)], (x, s * 1.172, 1.93), (0, s, 0), [((Yw, (.85, .82, .75))[i % 2], MATT)], 10) for i, x in enumerate(np.linspace(-3.5, 1.4, 8))]; box((-3.98, s * .86, .78), (-3.93, s * 1.10, 1.0), (1, .05, .03), TAIL, .015); box((-3.98, s * .72, .78), (-3.93, s * .85, 1.0), (.8, .3, .03), r=.015); box((-3.50, s * .70, .16), (-3.47, s * 1.12, .60), (.02, .02, .02))
for k in range(5): z = 1.16 + k * .31; box((-3.96, -1.16, z), (-3.90, 1.16, z + .285), (Bl, Yw, R_, Yw, Bl)[k], r=.008)
box((1.78, -1.16, 1.1), (1.84, 1.16, 2.72), Wd); box((-3.9, -1.16, 1.02), (1.84, 1.16, 1.14), (.09, .055, .035)); [box((-3.8, y, .72), (3.4, y + .09, 1.02), (.035, .035, .035)) for y in (-.45, .36)]; box((-4.02, -1.12, .52), (-3.94, 1.12, .66), (.6, .6, .6), r=.02); [box((-4.03, -1.1 + i * .22, .53), (-4.018, -.99 + i * .22, .65), (R_, (.8, .78, .7))[i % 2]) for i in range(11)]; [box((x, -.6, .3), (x + .7, .6, .8), (.03, .03, .03)) for x in (-.9, .4)]
words('HORN OK PLEASE', .235, (-3.966, 0, 1.92), (.85, .80, .66)); words('USE DIPPER AT NIGHT', .125, (-3.966, 0, 1.30), Yw); words('GREAT  INDIA', .17, (-3.966, 0, 2.55), Yw); [box((-3.975, s * 1.02, 1.12), (-3.955, s * 1.10, 2.72), Yw, r=.006) for s in (1, -1)]
x_ = np.linspace(-3.98, 1.86, 30); y_ = np.linspace(-1.20, 1.20, 21); bump = rng.random((8, 5)); q = lambda i, j: float(np.interp(j / 20 * 4, range(5), [np.interp(i / 29 * 7, range(8), bump[:, k]) for k in range(5)])); cells([[(x, y, 2.74 + .36 * (1 - (abs(y) / 1.2) ** 3) * min(1, 3 * min(i, 29 - i) / 29 + .35) + .13 * q(i, j) * (1 - (y / 1.2) ** 2) + .012 * math.sin(i * 1.9) - (.16 if j in (0, 20) else 0)) for j, y in enumerate(y_)] for i, x in enumerate(x_)], lambda i, j: ((.055, .075, .06), MATT)); [tube([(x, -1.21, 2.62), (x, -.8, 3.06), (x, 0, 3.24), (x, .8, 3.06), (x, 1.21, 2.62)], .010, (.60, .55, .42)) for x in (-3.0, -1.7, -.4, .9)]; done('lorry')
# ---------------------------------------------------------------- the auto-rickshaw
LEN = 2.7; GN, YL, CV = (.012, .15, .055), (.72, .36, .012), (.016, .016, .017); S = [(-1.26, .60, .34, .80), (-1.18, .655, .30, .92), (-.55, .665, .27, .94), (-.10, .66, .27, .90), (.02, .64, .27, .42), (.52, .60, .27, .42), (.62, .575, .27, .80), (.92, .47, .30, .90), (1.12, .33, .40, .92), (1.22, .20, .50, .88)] # x, half width, floor, top
def ring(x, w, lo, hi, r=.07): return [(x, w - r, lo), (x, w - r * .3, lo + r * .3), (x, w, lo + r), (x, w, (lo + hi) / 2), (x, w, hi - .02), (x, w - .02, hi)]
G = [ring(*s) for s in S]; cells(G[::-1], lambda i, j: (GN, MATT) if j < 4 else (YL, MATT)); cells([[(p[0], -p[1], p[2]) for p in r] for r in G], lambda i, j: (GN, MATT) if j < 4 else (YL, MATT))
for i, sg in ((0, -1), (-1, 1)): r = np.array(G[i]); g = [[(p[0] + sg * .05 * (1 - e * e), p[1] * e, p[2]) for p in r] for e in np.linspace(-sg * -1, sg * -1, 9)][::1]; cells(g if sg > 0 else g, lambda a, j: (GN, MATT))
top = [(-1.22, .56, 1.60, .10), (-1.05, .64, 1.70, .12), (-.4, .665, 1.745, .12), (.2, .655, 1.745, .12), (.62, .62, 1.70, .10), (.80, .59, 1.635, .06)]; a = np.linspace(0, math.pi / 2, 6); roof = [[(x, w * k[0] - (0 if k[0] == 1 else 0) - (r - r * math.cos(t)) * 0 - r + r * math.cos(t), z - r + r * math.sin(t)) for t in a for k in ((1,),)] + [(x, w * .5, z + .02), (x, 0, z + .028)] for x, w, z, r in top]
roof = [[(r[0][0], r[0][1] + .004, r[0][2] - .22)] + r for r in roof]; cells(roof[::-1], lambda i, j: (YL, MATT) if j == 0 else (CV, MATT)); cells([[(p[0], -p[1], p[2]) for p in r] for r in roof], lambda i, j: (YL, MATT) if j == 0 else (CV, MATT))
bk_ = [[(-1.23 - .02 * (z > 1.1), y, z) for z in (.78, .95, 1.12, 1.42, 1.52, 1.63)] for y in np.linspace(.58, -.58, 9)]; cells(bk_, lambda i, j: (DARKG, GLASS) if j == 2 and 1 < i < 6 else (CV, MATT)); [cells([[(x, s * y, z) for z in (.90, 1.15, 1.52)] for x, y in (((-1.24, .58), (-1.0, .655), (-.62, .665)) if s < 0 else ((-.62, .665), (-1.0, .655), (-1.24, .58)))], lambda i, j: (CV, MATT)) for s in (1, -1)]
for s in (1, -1): tube([(-.58, s * .655, .92), (-.56, s * .65, 1.56)], .02, YL); tube([(.60, s * .57, .78), (.74, s * .575, 1.56)], .022, YL); box((-1.33, s * .40, .60), (-1.29, s * .55, .76), (1, .05, .03), TAIL, .015); box((-1.33, s * .29, .60), (-1.29, s * .39, .76), (.8, .3, .03), r=.015); wheel(-.86, s * .60, .235, .11, (.50, .50, .50), 4); arch(-.86, s * .668, .27); tube([(.74, s * .57, 1.25), (.86, s * .74, 1.27)], .008, STEEL, METAL); box((.84, s * .70, 1.18), (.87, s * .86, 1.32), BLACK, r=.02)
cells([[(.66 + .105 * (z - .82) / .5 + .03 * (1 - (y / .57) ** 2), y, z) for z in (.80, .86, 1.46, 1.54)] for y in np.linspace(-.57, .57, 11)], lambda i, j: (DARKG, GLASS) if j == 1 and 0 < i < 9 else (YL, MATT)); wheel(1.02, .05, .235, .10, (.5, .5, .5), 4); [tube([(1.02, s * .085, .235), (.96, s * .085, .62)], .022, STEEL, METAL) for s in (1, -1)]; G = [[(1.02 + .29 * math.cos(t), y, .235 + .29 * math.sin(t)) for y in (.09, .05, -.05, -.09)] for t in np.linspace(.1, math.pi - .3, 14)]; cells(G[::-1], lambda i, j: (GN, MATT))
lathe([(0, .10), (.05, .095), (.056, .082), (.035, 0)], (1.20, 0, .72), (1, 0, 0), [(STEEL, METAL), (STEEL, METAL), ((1, .95, .86), HEAD)], 22); box((-1.20, -.60, .28), (.6, .60, .33), (.05, .05, .05)); box((-1.05, -.60, .55), (-.55, .60, .70), (.05, .045, .04), r=.05); box((-1.18, -.60, .66), (-1.02, .60, 1.12), (.05, .045, .04), r=.05); box((-.08, -.30, .55), (.26, .30, .68), (.05, .045, .04), r=.05); box((-.12, -.30, .66), (-.04, .30, .96), (.05, .045, .04), r=.04); tube([(.72, 0, .75), (.56, 0, 1.0)], .02, BLACK); tube([(.55, -.30, 1.02), (.55, .30, 1.02)], .015, BLACK); box((-1.37, -.56, .36), (-1.30, .56, .46), STEEL, METAL, .02); box((-1.325, -.24, .50), (-1.30, .24, .62), (.75, .55, .05)); words('HORN PLEASE', .10, (-1.268, 0, 1.03), (.80, .74, .60)); words('AUTO', .13, (-1.285, 0, .86), YL)
box((-1.18, -.20, .30), (-.62, .20, .62), (.03, .03, .03)); done('rickshaw'); np.savez_compressed(f'{B}/heavy.npz', **out)
