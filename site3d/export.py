"""Takes the finished car out of Blender for the live 3D view: one mesh per material, wheels on their own so they can turn.
blender -b --factory-startup -P export.py      -> build/car.npz-like raw files + build/materials.json"""
import sys, os, json, math, re; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H, '..', 'reel')]
sys.path.insert(0, H); from stage import *; import parts
clean(); M, car, piv = load_car(face=True); bpy.context.scene.collection.children.link(car); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); G = {}; wheels = {o.name for k in piv for o in piv[k]}
for o in car.objects:
    if o.type not in ('MESH', 'FONT', 'CURVE'): continue
    e = o.evaluated_get(dg); me = e.to_mesh(); me.calc_loop_triangles(); n = len(me.loop_triangles)
    if not n: continue
    li = np.empty(n * 3, np.int64); me.loop_triangles.foreach_get('loops', li); mi = np.empty(n, np.int64); me.loop_triangles.foreach_get('material_index', mi); lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv)
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); C = np.empty(len(me.loops) * 3); me.corner_normals.foreach_get('vector', C); C = C.reshape(-1, 3)
    p = o.parent.name if o.parent and o.parent.name in wheels else ''; W = np.array(o.matrix_world if not p else o.matrix_local); P = V[lv[li]] @ W[:3, :3].T + W[:3, 3]; Nn = C[li] @ np.linalg.inv(W[:3, :3]); Nn /= np.maximum(1e-9, np.linalg.norm(Nn, axis=1))[:, None]
    base = re.sub(r'(\.\d+)?([FR][LR])?$', '', o.name) if p else o.name.split('.')[0]; age = 'New' if base.startswith('Face_') else 'Old' if parts.OLD.match(base) else ''      # the December 2026 car swaps these
    for m in np.unique(mi):
        k = np.repeat(mi == m, 3); name = (o.material_slots[m].material.name if len(o.material_slots) > m and o.material_slots[m].material else 'None')
        if p: G.setdefault((age + p, name), []).append((P[k], Nn[k])); continue
        T, D = P[k].reshape(-1, 3, 3), Nn[k].reshape(-1, 3, 3)
        if o.name in parts.SPLIT:
            for c, v in parts.CUTS: T, D = parts.slice_(T, D, c, v)
        g = parts.group(o.name, T.mean(1), True)
        for q in np.unique(g): G.setdefault((age + str(q), name), []).append((T[g == q].reshape(-1, 3), D[g == q].reshape(-1, 3)))
    e.to_mesh_clear()
out, tot = {}, 0; J = dict(meshes=[], materials={}, pivots={k: dict(at=[float(v) for v in piv[k][0].location]) for k in piv})
for (p, name), L in sorted(G.items()):
    if '_' in p and p.split('_')[1][0] == 'F': continue                                       # the front wheels are the rear ones again
    A = np.concatenate([np.concatenate([a for a, _ in L]), np.concatenate([b for _, b in L])], 1); q = np.round(A * np.array([2e5] * 3 + [600] * 3)).astype(np.int64); _, i, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); key_ = f'{p}|{name}'; out[key_ + '|V'] = A[i].astype(np.float32); out[key_ + '|I'] = inv.reshape(-1).astype(np.uint32); J['meshes'].append(key_); tot += len(inv) // 3
for m in {k.split('|')[1] for k in J['meshes']}:
    mt = bpy.data.materials.get(m); b = mt and next((n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None); g = lambda s: (lambda v: [round(float(x), 4) for x in v] if hasattr(v, '__len__') else round(float(v), 4))(b.inputs[s].default_value)
    J['materials'][m] = dict(color=g('Base Color')[:3], metallic=g('Metallic'), rough=g('Roughness'), trans=g('Transmission Weight'), coat=g('Coat Weight'), coatRough=g('Coat Roughness'), ior=g('IOR'), alpha=g('Alpha'), emit=g('Emission Color')[:3], emitK=g('Emission Strength')) if b else dict(nodes=[n.type for n in mt.node_tree.nodes] if mt else [])
J['parts'] = parts.PIVOTS; np.savez(os.path.join(H, 'build', 'car.npz'), **out); json.dump(J, open(os.path.join(H, 'build', 'car.json'), 'w'), indent=1); print('EXPORT', len(J['meshes']), 'meshes', tot, 'triangles', len(J['materials']), 'materials', flush=True)
