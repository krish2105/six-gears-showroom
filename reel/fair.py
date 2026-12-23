"""Clean reflections: works out, for every point of the painted panels, the direction a smooth pressed panel would face there.
Each direction comes from a straight-line fit through its neighbours that ignores whatever lies across a crease, so edges stay sharp.
blender -b -P fair.py      writes renders/cache/points.npz; then  python fairfit.py  writes fair.npz, used by stage.py"""
import sys, os, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); CACHE = os.path.join(HERE, '..', 'renders', 'cache'); t0 = time.time()
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


def paint_parts(mat, only=()):
    out = {}
    for p in ('body', 'side', 'back', 'detail'):
        with bpy.data.libraries.load(os.path.join(CACHE, p + '.blend')) as (s, d): d.objects = s.objects
        for o in d.objects:
            if o.type == 'MESH' and o.material_slots and ((mat and o.material_slots[0].material.name.split('.')[0] == mat and not o.name.startswith('Mirror')) or o.name.startswith(only or ('?',))):
                me = o.data; V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get('co', V); N = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get('vector', N); L = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', L)
                v = V.reshape(-1, 3).astype(float); n = np.zeros_like(v); np.add.at(n, L, N.reshape(-1, 3)); mi = np.zeros(len(me.polygons), np.int32); me.polygons.foreach_get('material_index', mi); gap = np.zeros(len(v), bool)
                if mi.any(): lp = np.repeat(mi, [p.loop_total for p in me.polygons]); gap[L[lp > 0]] = True
                out[o.name.split('.')[0]] = (v, unit(n), gap)
    return out


if __name__ == '__main__':
    P = paint_parts('Paint'); G = paint_parts(None, ('Windscreen', 'Rear_Window')); np.savez(os.path.join(CACHE, 'points.npz'), names=list(P), size=[len(P[n][0]) for n in P], **{k: np.concatenate([P[n][i] for n in P]) for i, k in enumerate('VNG')}); np.savez(os.path.join(CACHE, 'glass.npz'), **{n + '_' + k: G[n][i] for n in G for i, k in enumerate('VNG')}); print(f'FAIR points {time.time() - t0:.0f}s')
