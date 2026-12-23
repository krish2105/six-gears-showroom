"""Light stand-ins for the other traffic: a saloon and a tall estate from our own body, an auto-rickshaw, a lorry and a bus. Colour in the first three numbers, what it is made of in the fourth.
blender -b --factory-startup -P traffic.py      -> build/traffic.npz"""
import sys, os, json, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
import bpy, numpy as np; from mathutils.bvhtree import BVHTree; from mathutils import Vector
B = os.path.join(H, '..', 'build'); Z = np.load(f'{B}/car.npz'); J = json.load(open(f'{B}/car.json')); MATT, PAINT, GLASS, METAL, HEAD, TAIL, LIT = range(7); bpy.ops.wm.read_factory_settings(use_empty=True)
KIND = dict(paint=(PAINT, (1, 1, 1), 2300, ['Paint']), glass=(GLASS, (.02, .025, .03), 420, ['Window_Glass', 'Windscreen_Clear', 'Side_Glass']), dark=(MATT, (.012, .012, .013), 900, ['Gloss_Black', 'Satin_Black', 'Piano_Black', 'Window_Trim', 'Liner', 'Inner_Black', 'Lamp_Black', 'Smoked_Metal', 'Tail_Smoke']), chrome=(METAL, (.55, .56, .58), 260, ['Chrome', 'Satin_Aluminium']), plate=(MATT, (.62, .62, .58), 24, ['Plate']), head=(HEAD, (1, .97, .9), 90, ['Light_Guide', 'Projector_Lens', 'Reflector']), tail=(TAIL, (1, .05, .03), 110, ['Tail_Red', 'Bright_Bar', 'Reflector_Red']), tyre=(MATT, (.018, .018, .019), 560, ['Tyre']), rim=(METAL, (.34, .35, .36), 520, ['Machined', 'Wheel_Black', 'Disc']))
def gather(names):
    V, F, n = [], [], 0
    for m in J['meshes']:
        part, mat = m.split('|')
        if mat not in names or part.startswith('Simple'): continue
        v = Z[m + '|V'][:, :3].astype(float); f = Z[m + '|I'].reshape(-1, 3).astype(int)
        if part[:5] in ('Spin_', 'Steer'): at = [np.array(J['pivots'][k]['at']) for k in (('RR', 'FR') if part.endswith('RR') else ('RL', 'FL'))]
        else: at = [np.zeros(3)]
        for a in at: V.append(v + a); F.append(f + n); n += len(v)
    return np.concatenate(V), np.concatenate(F)
def thin(V, F, target, cell=0):
    if len(F) <= target: return V, F
    def merge(V, F, cell): # neighbouring points become one: thin rims and screws vanish, the shape stays
        key = np.floor(V / cell + .5).astype(int); u, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.reshape(-1); cnt = np.bincount(inv); W = np.stack([np.bincount(inv, V[:, i]) / cnt for i in range(3)], -1); G = inv[F]; G = G[(G[:, 0] != G[:, 1]) & (G[:, 1] != G[:, 2]) & (G[:, 0] != G[:, 2])]; return W, G[np.unique(np.sort(G, 1), axis=0, return_index=True)[1]]
    if cell:
        while len(F) > target * 1.6 and cell < .2: V, F = merge(V, F, cell); cell *= 1.25
        if len(F) <= target: return V, F
    me = bpy.data.meshes.new('t'); me.from_pydata(V.tolist(), [], F.tolist()); o = bpy.data.objects.new('t', me); bpy.context.scene.collection.objects.link(o); w = o.modifiers.new('w', 'WELD'); w.merge_threshold = .0015; d = o.modifiers.new('d', 'DECIMATE'); d.ratio = target / len(F); e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m = e.to_mesh(); m.calc_loop_triangles(); v = np.empty(len(m.vertices) * 3); m.vertices.foreach_get('co', v); f = np.empty(len(m.loop_triangles) * 3, int); m.loop_triangles.foreach_get('vertices', f); bpy.data.objects.remove(o); return v.reshape(-1, 3), f.reshape(-1, 3)
part = {k: thin(*gather(n), t * 7) for k, (_, _, t, n) in KIND.items()}
allV, allF, own, n = [], [], [], 0
for i, (k, (v, f)) in enumerate(part.items()): allV.append(v); allF.append(f + n); own += [i] * len(f); n += len(v)
V, F, own = np.concatenate(allV), np.concatenate(allF), np.array(own); tree = BVHTree.FromPolygons([Vector(q) for q in V], F.tolist()); g = np.arange(26) + .5; ph = np.arccos(1 - 2 * g / 26); th = math.pi * (1 + 5 ** .5) * g; D = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1); D = [Vector(d) for d in D if d[2] > -.25]; mid = V[F].mean(1); see = np.zeros(len(F), bool)
for i, c in enumerate(mid):
    c = Vector(c)
    for d in D:
        if tree.ray_cast(c + d * .004, d, 6.)[0] is None: see[i] = True; break
print('SEEN', see.sum(), 'of', len(see)); out = {}; tri = []
for i, (k, (kind, col, t, _)) in enumerate(KIND.items()): v, f = part[k]; f = f[see[own == i]]; u, inv = np.unique(f, return_inverse=True); v, f = thin(v[u], inv.reshape(-1, 3), t, 0 if k == 'paint' else .012); tri.append((v, f, col, kind)); print(k, len(f), end='  ')
def bake(tri, name, warp=lambda p: p, smooth=True):
    P, N, C, I, n = [], [], [], [], 0
    for v, f, col, kind in tri:
        v = warp(np.asarray(v, float).copy()); f = np.asarray(f); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        if smooth: q = np.zeros_like(v); [np.add.at(q, f[:, j], fn) for j in range(3)]; q /= np.maximum(np.linalg.norm(q, axis=1), 1e-9)[:, None]
        else: v = v[f].reshape(-1, 3); q = np.repeat(fn / np.maximum(np.linalg.norm(fn, axis=1), 1e-9)[:, None], 3, 0); f = np.arange(len(v)).reshape(-1, 3)
        P.append(v); N.append(q); C.append(np.tile([*col, kind / 8], (len(v), 1))); I.append(f + n); n += len(v)
    out[name + '_V'], out[name + '_N'], out[name + '_C'], out[name + '_F'] = np.concatenate(P).astype(np.float32), np.concatenate(N).astype(np.float32), np.concatenate(C).astype(np.float32), np.concatenate(I).astype(np.uint32); print('\nKIND', name, len(out[name + '_F']), 'triangles', out[name + '_V'].min(0).round(2), out[name + '_V'].max(0).round(2))
mid_ = lambda p: p + [1.3255, 0, 0]
bake(tri, 'saloon', mid_); top = part['paint'][0]; xs = np.linspace(-3.7, .9, 47); tz = np.array([max(top[np.abs(top[:, 0] - x) < .12][:, 2].max(initial=.9), .9) for x in xs]); roof = tz.max()
def tall(p):
    t = np.interp(p[:, 0], xs, tz); want = np.where(p[:, 0] < -1.2, roof - .05 * np.clip(-p[:, 0] - 1.6, 0, 3), t); base = .80; k = np.clip((p[:, 2] - base) / np.maximum(t - base, .05), 0, 1.02); z = np.where(p[:, 2] > base, base + k * (want - base), p[:, 2]); wheel = p[:, 2] < .66; p[:, 2] = np.where(wheel, z, .66 + (z - .66) * 1.17); p[:, 0] = np.where(p[:, 0] < -3.2, -3.2 + (p[:, 0] + 3.2) * .55, p[:, 0]); return mid_(p)
bake(tri, 'estate', tall)
# the rickshaw from the city, by the names of its pictures
from kit import Chunk; import city
names = ['autogreen', 'autoyellow', 'plain', 'red']; c = Chunk({n: dict(box=[i / 4, 0, (i + 1) / 4, 1]) for i, n in enumerate(names)}, 100.); city.rickshaw(c, 0, 0, 1); v, uv, col, f, _ = c.arrays(); f = np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); t = np.floor(uv[:, 0] * 4).astype(int).clip(0, 3); base = np.array([(.02, .20, .07), (.72, .40, .02), (1, 1, 1), (1, .05, .03)])[t] * col; P = []
for i, k in ((0, MATT), (1, MATT), (2, MATT), (3, TAIL)):
    for cc in np.unique(base[t == i].round(3), axis=0): q = (t[f[:, 0]] == i) & (np.abs(base[f[:, 0]] - cc).max(1) < .002); f_ = f[q]; u, inv = np.unique(f_, return_inverse=True); P.append((v[u], inv.reshape(-1, 3), tuple(cc), k))
def box(lo, hi, col, kind=MATT): a, b = np.array(lo, float), np.array(hi, float); q = np.array([(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]); return q, np.array([(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1), (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]), col, kind
def wheel(x, y, r, w): n = 14; t = np.arange(n) * 2 * math.pi / n; q = np.array([(x + r * math.cos(a), y + s * w / 2, r + r * math.sin(a)) for s in (-1, 1) for a in t] + [(x, y - w / 2, r), (x, y + w / 2, r)]); f = []; [f.extend([(i, (i + 1) % n, n + (i + 1) % n), (i, n + (i + 1) % n, n + i), (2 * n, (i + 1) % n, i), (2 * n + 1, n + i, n + (i + 1) % n)]) for i in range(n)]; return q, np.array(f), (.02, .02, .021), MATT
P += [box((1.20, -.10, .62), (1.27, .10, .80), (1, .95, .85), HEAD)]; bake(P, 'rickshaw', smooth=False)
R_, Yw, Bl, Wh = (.55, .05, .03), (.80, .45, .03), (.03, .12, .42), (.72, .70, .64); lorry = [box((-3.9, -1.18, 1.0), (1.9, 1.18, 1.15), (.10, .06, .04)), box((-3.9, -1.18, 1.15), (1.75, 1.18, 2.75), (.50, .16, .05)), box((2.0, -1.12, .62), (3.75, 1.12, 2.55), (1, 1, 1), PAINT), box((3.72, -1.0, 1.55), (3.79, 1.0, 2.30), (.02, .025, .03), GLASS), box((2.35, -1.135, 1.6), (3.45, 1.135, 2.25), (.02, .025, .03), GLASS), box((2.0, -1.15, 2.55), (3.95, 1.15, 2.95), Yw), box((3.74, -.7, .82), (3.84, .7, 1.35), (.04, .04, .045)), box((3.74, -1.05, .62), (3.92, 1.05, .82), (.7, .7, .68)), box((3.76, -1.0, .92), (3.86, -.76, 1.16), (1, .95, .85), HEAD), box((3.76, .76, .92), (3.86, 1.0, 1.16), (1, .95, .85), HEAD), box((-3.98, -1.05, .78), (-3.9, -.82, .92), (1, .05, .03), TAIL), box((-3.98, .82, .78), (-3.9, 1.05, .92), (1, .05, .03), TAIL), box((-3.7, -.5, .5), (3.5, .5, 1.0), (.03, .03, .03))]
for i in range(9): x = -3.75 + i * .66; lorry += [box((x, -1.22, 1.05), (x + .10, 1.22, 2.78), (.30, .09, .03))]
for z, q in ((1.32, Bl), (1.80, Yw), (2.28, R_)): lorry += [box((-3.94, -1.0, z), (-3.88, 1.0, z + .34), q), box((-3.8, -1.205, z), (1.7, 1.205, z + .14), q)]
lorry += [wheel(x, y, .50, .32) for x in (2.75, -2.1, -3.1) for y in (-.98, .98)]; bake(lorry, 'lorry', smooth=False)
bus = [box((-5.4, -1.25, .42), (5.4, 1.25, 1.35), (1, 1, 1), PAINT), box((-5.4, -1.25, 2.35), (5.4, 1.25, 3.05), (1, 1, 1), PAINT), box((-5.36, -1.22, 1.35), (5.36, 1.22, 2.35), (.60, .52, .40), LIT), box((5.36, -1.1, 1.05), (5.46, 1.1, 2.5), (.02, .025, .03), GLASS), box((5.37, -.8, 2.55), (5.45, .8, 2.85), (1., .45, .08), LIT), box((5.38, -1.1, .62), (5.46, -.75, .82), (1, .95, .85), HEAD), box((5.38, .75, .62), (5.46, 1.1, .82), (1, .95, .85), HEAD), box((-5.46, -1.15, .85), (-5.38, -.9, 1.15), (1, .05, .03), TAIL), box((-5.46, .9, .85), (-5.38, 1.15, 1.15), (1, .05, .03), TAIL), box((-5.45, -1.0, 1.55), (-5.35, 1.0, 2.3), (.02, .025, .03), GLASS)] + [box((min(-5.38 + i * 1.34, 5.24), -1.26, 1.35), (min(-5.26 + i * 1.34, 5.355), 1.26, 2.35), (.03, .03, .03)) for i in range(9)] + [box((-5.35, -1.258, 1.02), (5.2, 1.258, 1.14), (.88, .87, .82)), box((5.39, -1.24, .40), (5.52, 1.24, .60), (.035, .035, .04)), box((-5.50, -1.24, .40), (-5.39, 1.24, .62), (.035, .035, .04)), box((5.40, -.62, .66), (5.44, .62, .96), (.03, .03, .033)), box((-3.2, -.85, 3.05), (.4, .85, 3.24), (.74, .74, .72)), box((5.462, -.70, 1.10), (5.476, -.67, 1.78), (.02, .02, .02)), box((5.462, .30, 1.10), (5.476, .33, 1.78), (.02, .02, .02)), box((5.462, -.015, 1.06), (5.47, .015, 2.49), (.02, .02, .022))] + [box((5.43, -.58, z), (5.452, .58, z + .025), (.60, .60, .62)) for z in (.71, .79, .87)] + [box((5.50, min(sd * 1.31, sd * 1.52), 1.72), (5.58, max(sd * 1.31, sd * 1.52), 2.16), (.03, .03, .032)) for sd in (-1, 1)] + [box((5.42, min(sd * 1.2, sd * 1.36), 2.16), (5.55, max(sd * 1.2, sd * 1.36), 2.20), (.03, .03, .032)) for sd in (-1, 1)] + [wheel(x, y, .48, .30) for x in (3.4, -3.2) for y in (-1.1, 1.1)]; bake(bus, 'bus', smooth=False)
np.savez_compressed(f'{B}/traffic.npz', **out); json.dump([k[:-2] for k in out if k.endswith('_V')], open(f'{B}/traffic.json', 'w'))
