"""Builds one place, works out the light on every wall and on the road, and saves it for the page.
blender -b --factory-startup -P bake.py -- PLACE [samples] [preview.png]"""
import sys, os, json, time, math; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
import bpy, numpy as np, importlib; from mathutils import Vector
from kit import *
place, *r = sys.argv[sys.argv.index('--') + 1:]; N = int(r[0]) if r else 96; show = r[1] if len(r) > 1 else None; t0 = time.time(); bpy.ops.wm.read_factory_settings(use_empty=True); B = os.path.join(H, '..', 'build'); W = importlib.import_module(place); atlas = json.load(open(f'{B}/sheet-{place}.json')); rng = np.random.default_rng(getattr(W, 'SEED', 11))
c = Chunk(atlas, W.L); lamps, glow = W.build(c, rng); V, UV, C, F, K = c.arrays(); sc = cycles(); sky(place); E = getattr(W, 'EMIT', 5.); obs = to_blender(c, f'{B}/sheet-{place}.png', E); print('BUILT', place, len(F), 'faces', len(V), 'points', len(lamps), 'lamps', f'{time.time() - t0:.0f}s', flush=True)
for at, col, watt, size, aim, *sp in lamps: lamp(at, col, watt, size, sp[0] if sp else None, aim, L=W.L)
y0, y1 = W.LANE['road']; rd = bpy.data.meshes.new('Road'); rd.from_pydata([(-W.L, y0, 0), (2 * W.L, y0, 0), (2 * W.L, y1, 0), (-W.L, y1, 0)], [], [(0, 1, 2, 3)]); m = bpy.data.materials.new('Road'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*getattr(W, 'TAR', (.07, .07, .075)), 1); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value = getattr(W, 'ROUGH', .8); rd.materials.append(m); ro = bpy.data.objects.new('Road', rd); sc.collection.objects.link(ro)
if getattr(c, 'trees', None): # simple stand-ins, so the trees throw their shadows on the ground and on the road
    r2 = np.random.default_rng(1); mt = bpy.data.materials.new('Leaf'); mt.use_nodes = True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.05, .09, .03, 1); kinds = {}
    def shape(n):
        v, f = [], []; quad = lambda *q: (f.append([len(v) + i for i in range(len(q))]), v.extend(q)); trunk, h = dict(coconut=(.15, 10.), date=(.22, 6.6), jacaranda=(.28, 6.), small=(.12, 3.)).get(n, (0, 0))
        if trunk: [quad(*[(trunk * math.cos(a), trunk * math.sin(a), z) for a, z in ((k * 1.047, 0), ((k + 1) * 1.047, 0), ((k + 1) * 1.047, h), (k * 1.047, h))]) for k in range(6)]
        if n in ('coconut', 'date'):
            for k in range(22):
                a = k * 2.4; up = .9 - 1.5 * (k / 22); R = 3.4 if n == 'coconut' else 2.7; P = [(R * t * math.cos(a), R * t * math.sin(a), h + R * (up * t - .95 * t * t)) for t in np.linspace(0, 1, 6)]; wd = lambda t: .34 * math.sin(math.pi * min(1, t * .9 + .12)) + .02; sx, sy = -math.sin(a), math.cos(a)
                for m in range(5): t0, t1 = m / 5, (m + 1) / 5; p, q = P[m], P[m + 1]; quad((p[0] + sx * wd(t0), p[1] + sy * wd(t0), p[2] - .1), p, q, (q[0] + sx * wd(t1), q[1] + sy * wd(t1), q[2] - .1)); quad(p, (p[0] - sx * wd(t0), p[1] - sy * wd(t0), p[2] - .1), (q[0] - sx * wd(t1), q[1] - sy * wd(t1), q[2] - .1), q)
        else:
            H, Rr, N_, sz = dict(jacaranda=(8.6, 6.4, 420, .62), small=(5., 2.9, 260, .40), bush=(1.2, 1.4, 90, .26), fern=(.25, .6, 24, .2)).get(n, (3, 2, 100, .4))
            for k in range(N_): d = r2.normal(size=3); d /= np.linalg.norm(d); c0 = np.array([0, 0, H]) + d * [Rr, Rr, Rr * .62] * r2.random() ** .4; u, w = r2.normal(size=(2, 3)) * sz * .8; quad(*[tuple(c0 + q) for q in (-u - w, u - w, u + w, -u + w)])
        me = bpy.data.meshes.new('t_' + n); me.from_pydata([tuple(map(float, q)) for q in v], [], f); me.materials.append(mt); return me
    import math
    for n, l in c.trees.items():
        if n == 'fern': continue
        me = kinds.setdefault(n, shape(n))
        for x, y, z, k_, a_, *_ in l:
            for off in ((-W.L, 0, W.L) if x < 40 or x > W.L - 40 else (0,)): ob = bpy.data.objects.new('t', me); ob.location = (x + off, y, z); ob.scale = (k_,) * 3; ob.rotation_euler.z = a_; sc.collection.objects.link(ob)
if hasattr(W, 'extra'): W.extra(bpy, np)
if show:
    cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); sc.collection.objects.link(cam); sc.camera = cam; e, to, lens = getattr(W, 'EYE', ((20, 1.2, 2.2), (60, -1.5, 2.8), 26)); cam.location = e; cam.rotation_euler = (Vector(to) - Vector(e)).to_track_quat('-Z', 'Y').to_euler(); cd.lens = lens; sc.render.resolution_x, sc.render.resolution_y = 1280, 720; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = getattr(W, 'EXPO', 0.); sc.render.filepath = show; bpy.ops.render.render(write_still=True); sc.cycles.use_denoising = False; print('SHOWN', f'{time.time() - t0:.0f}s', flush=True)
    if os.environ.get('ONLY'): sys.exit()
n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 0]]) if F.shape[1] == 4 else np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]; nv = np.zeros_like(V); np.add.at(nv, F.ravel(), np.repeat(n, F.shape[1], 0)); nv /= np.maximum(np.linalg.norm(nv, axis=1), 1e-9)[:, None]
mid = V[F].mean(1); inn = V.copy(); fc = np.zeros(len(V), int); fc[F.ravel()] = np.repeat(np.arange(len(F)), F.shape[1]); inn += np.clip(mid[fc] - V, -.05, .05) * .6                    # a little inside the face, so corners do not go black
key = np.concatenate([np.round(inn / .03).astype(np.int64), np.round(nv * 4).astype(np.int64)], 1); _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True); t = time.time(); L = light_at(inn[first] + nv[first] * .012, nv[first], N)[inv.reshape(-1)]; lift = getattr(W, 'LIFT', .06) * np.median(L[L.mean(1) > 0], 0); L = np.sqrt(L * L + lift * lift); print('LIT', len(first), 'spots', f'{time.time() - t:.0f}s', np.percentile(L.mean(1), [5, 50, 95, 99.5]).round(3), flush=True)
cell = getattr(W, 'CELL', .125); nx, ny = int(round(W.L / cell)), int(round((y1 - y0) / cell)); X, Y = np.meshgrid((np.arange(nx) + .5) * cell, y0 + (np.arange(ny) + .5) * (y1 - y0) / ny); P = np.stack([X.ravel(), Y.ravel(), np.full(X.size, .004)], -1); ro.hide_render = False; R = light_at(P, np.tile([0, 0, 1.], (len(P), 1)), N).reshape(ny, nx, 3); print('ROAD', R.shape, np.percentile(R.mean(-1), [5, 50, 95, 99.5]).round(3), flush=True)
np.savez_compressed(f'{B}/world-{place}.npz', V=V.astype(np.float32), UV=UV.astype(np.float32), C=C.astype(np.float32), F=F.astype(np.uint32), K=K.astype(np.uint32), L=L.astype(np.float32), R=R.astype(np.float32), N=nv.astype(np.float32)); json.dump(dict(L=W.L, road=[y0, y1], centre=W.LANE.get('centre'), glow=[[round(float(v), 3) for v in g] for g in glow], emit=E, plants=getattr(c, 'trees', {}), mist=getattr(c, 'mist', []), fall=getattr(c, 'fall', None)), open(f'{B}/world-{place}.json', 'w')); print('DONE', f'{time.time() - t0:.0f}s')
