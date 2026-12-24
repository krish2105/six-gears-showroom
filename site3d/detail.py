"""Cabin, engine bay, door edges and boot for the live view, each point carrying its share of soft light.
blender -b --factory-startup -P detail.py -- [samples]     -> build/detail.npz + build/detail.json"""
import sys, os, json, time, math; H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..'); sys.path[:0] = [H, os.path.join(ROOT, 'model')]
import numpy as np, bpy, parts, scene, re
t0 = time.time(); a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; N = int(a[0]) if a else 128; OUT = a[1] if len(a) > 1 else 'detail'
OUTER = os.environ.get('OUTER', 'body lamp nose inner side back tail detail').split(); INNER = os.environ.get('INNER', 'dash seats console doors bay').split()
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
M = scene.materials(); col = bpy.context.scene.collection
def load(p, tag):
    with bpy.data.libraries.load(os.path.join(ROOT, 'renders', 'cache', p + '.blend')) as (s, d): d.objects = s.objects
    out = []
    for o in d.objects:
        if o.type != 'MESH' or not len(o.data.polygons): continue
        col.objects.link(o); [setattr(s, 'material', bpy.data.materials[s.material.name.split('.')[0]]) for s in o.material_slots]; o['src'] = tag; out.append(o)
    return out
outer = [o for p in OUTER for o in load(p, 'outer')]; inner = [o for p in INNER for o in load(p, 'inner')]
def middles(o): n = len(o.data.polygons); C = np.empty(n * 3); o.data.polygons.foreach_get('center', C); return C.reshape(-1, 3)
# nothing of the cabin or the engine bay may stand in a wheel arch or show through the skin
import bmesh; from doors import skin_y
for o in inner:
    if re.match('Shell_|Seal_Door|Wiper', o.name): continue
    C = middles(o); y = np.abs(C[:, 1]); bad = (np.minimum(np.hypot(C[:, 0], C[:, 2] - .308), np.hypot(C[:, 0] + 2.651, C[:, 2] - .308)) < .452) & (y > .512) & (y < .90)
    if re.match('Carpet|Bulkhead|Wheel_Cover|Boot_|Bay_|Parcel', o.name) and not o.name.startswith('Boot_Lid'): bad |= (y > skin_y(C[:, 0], C[:, 2]) - .012) & (C[:, 0] < -.30) & (C[:, 0] > -3.40) & (C[:, 2] > .36) & (C[:, 2] < 1.10)
    if bad.any(): b_ = bmesh.new(); b_.from_mesh(o.data); b_.faces.ensure_lookup_table(); bmesh.ops.delete(b_, geom=[b_.faces[i] for i in np.nonzero(bad)[0]], context='FACES'); b_.to_mesh(o.data); b_.free(); print('trimmed', o.name, int(bad.sum()), 'faces', flush=True)
NAMES = ['Body', 'Bonnet', 'Boot', 'DoorFR', 'DoorFL', 'DoorRR', 'DoorRL', 'Steer', 'Wiper1', 'Wiper2', 'Prop', 'Simple', 'Simple2']
SETS = [('edges', re.compile('Shell_|Seal_Door')), ('jambs', re.compile('Jamb|Lip_|Sill_Plates|Seal_Rail')), ('lid', re.compile('Boot_Lid')), ('boot', re.compile('Boot_')), ('under', re.compile('Bonnet_')), ('foot', re.compile('Scuttle|Wiper')), ('bay', re.compile('Bay_|Engine|Intake|Hose_|Charge|Alternator|Belt_Wh|Oil_|Dipstick|Coil|Coolant|Brake_B|Brake_C|Battery|Fuse|Washer|Lamp_Back|Prop_')), ('cabin', re.compile('.'))]
W = {'edges': 'bay', 'jambs': 'cabin', 'lid': 'bay', 'boot': 'bay', 'under': 'bay', 'foot': 'bay', 'bay': 'bay', 'cabin': 'cabin'}   # which download each belongs to
group = {}
for o in outer: group[o] = parts.group(o.name, middles(o))
# the body in pieces, so that doors, bonnet and boot can be taken away while the openings are lit
def joined(objs, name):
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); objs[0].name = name; return objs[0]
for o in outer + inner:
    g = parts.group(o.name, middles(o)) if o not in group else group[o]; me = o.data; at = me.attributes.new('grp', 'INT', 'FACE'); at.data.foreach_set('value', np.array([NAMES.index(q) if q in NAMES else 0 for q in g], np.int32))
    ei = np.empty(len(me.loops), np.int64); me.loops.foreach_get('edge_index', ei); at = me.attributes.new('thin', 'INT', 'POINT'); at.data.foreach_set('value', np.full(len(me.vertices), int((np.bincount(ei) == 1).any()), np.int32))      # a sheet without a back: light it from both sides
    for l in list(me.uv_layers): l.name = 'uv'
piece = {}
GLASS = re.compile('Glass|Windscreen|Rear_Window|Sunroof$')
solid = [o for o in outer if not GLASS.match(o.name) or 'Border' in o.name]; [bpy.data.objects.remove(o) for o in outer if o not in solid]
O = joined(solid, 'Outer'); sets = {}
for o in inner: k = next(n for n, r in SETS if r.match(o.name)); sets.setdefault(k, []).append(o)
sets = {k: joined(v, 'Set_' + k) for k, v in sets.items()}
def split(o, ids, name):
    """The faces of some groups as an object of their own."""
    import bmesh; n = len(o.data.polygons); g = np.empty(n, np.int32); o.data.attributes['grp'].data.foreach_get('value', g); bad = ~np.isin(g, [NAMES.index(i) for i in ids]); q = o.copy(); q.data = o.data.copy(); q.name = name; col.objects.link(q); b = bmesh.new(); b.from_mesh(q.data); b.faces.ensure_lookup_table(); bmesh.ops.delete(b, geom=[b.faces[i] for i in np.nonzero(bad)[0]], context='FACES'); b.to_mesh(q.data); b.free(); return q
DOORS = ['DoorFR', 'DoorFL', 'DoorRR', 'DoorRL']
def blocker(names, tag): return [split(O, names, 'Outer_' + tag)] + [split(s, names, f'In_{k}_{tag}') for k, s in sets.items() if k in ('cabin', 'lid', 'under') and tag != 'body']
wall = {'body': [split(O, ['Body'], 'Outer_body')], 'doors': blocker(DOORS, 'doors'), 'bonnet': blocker(['Bonnet'], 'bonnet'), 'boot': blocker(['Boot'], 'boot')}
O.hide_render = True
SHOW = {'cabin': ('body', 'doors', 'bonnet', 'boot'), 'jambs': ('body',), 'edges': ('doors',), 'bay': ('body',), 'under': ('bonnet',), 'boot': ('body',), 'lid': ('boot',), 'foot': ('body', 'bonnet')}; ALONG = {'cabin': ('jambs', 'edges', 'foot', 'boot'), 'jambs': ('cabin_body',), 'edges': (), 'bay': ('foot',), 'under': (), 'boot': ('cabin_body',), 'lid': (), 'foot': ('bay',)}
wall['cabin_body'] = [split(sets['cabin'], ['Body', 'Steer'], 'Cabin_body')]
w = bpy.data.worlds.new('Soft'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; geo = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeMapRange'); nt.links.new(geo.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs[2], ramp.inputs[0]); ramp.inputs[1].default_value, ramp.inputs[2].default_value, ramp.inputs[3].default_value, ramp.inputs[4].default_value = -.25, .45, .42, 1.12; nt.links.new(ramp.outputs[0], bg.inputs[0])
scene.engine(N); sc = bpy.context.scene; sc.cycles.samples = N; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 8; sc.cycles.diffuse_bounces = 6; sc.cycles.sample_clamp_indirect = 4.; b = sc.render.bake; b.use_pass_direct = b.use_pass_indirect = True; b.use_pass_color = False; b.target = 'VERTEX_COLORS'; b.margin = 0
data = {}; J = {}; tri = 0; CELL = .007
for k, s in sets.items():
    me = s.data
    for o in bpy.data.objects: o.hide_render = True; o.select_set(False)
    s.hide_render = False
    for q in SHOW[k]: [setattr(o, 'hide_render', o.name.startswith(f'In_{k}_')) for o in wall[q]]
    for q in ALONG[k]:
        for o in ([sets[q]] if q in sets else wall.get(q, [])): o.hide_render = False
    n = len(me.vertices); V = np.empty(n * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); C = np.empty(n * 3); me.vertex_normals.foreach_get('vector', C); C = C.reshape(-1, 3)
    # one sample for every few millimetres of surface: a tiny triangle just above it, seen by the light but not in its way
    ax = np.abs(C).argmax(1); face = ax * 2 + (C[np.arange(n), ax] > 0); key = np.concatenate([np.round(V / CELL).astype(np.int64), face[:, None]], 1); _, inv, cnt = np.unique(key, axis=0, return_inverse=True, return_counts=True); inv = inv.reshape(-1); mean = lambda A: np.stack([np.bincount(inv, A[:, i], len(cnt)) for i in range(3)], -1) / cnt[:, None]
    nn = mean(C); nn /= np.maximum(np.linalg.norm(nn, axis=1), 1e-9)[:, None]; near = np.full(len(cnt), -1); near[inv] = np.arange(n); thin = np.empty(n, np.int32); me.attributes['thin'].data.foreach_get('value', thin); both = np.nonzero(thin[near])[0]; first = len(cnt); nn = np.concatenate([nn, -nn[both]]); near = np.concatenate([near, near[both]]); pp = V[near] + nn * .0012; e1 = np.cross(nn, np.where(np.abs(nn[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]])); e1 /= np.linalg.norm(e1, axis=1)[:, None]; e2 = np.cross(nn, e1); r = 1e-4; Q = np.stack([pp + e1 * r, pp - e1 * r * .5 + e2 * r * .87, pp - e1 * r * .5 - e2 * r * .87], 1).reshape(-1, 3); c_ = len(nn)
    dm = bpy.data.meshes.new('dots'); dm.vertices.add(c_ * 3); dm.vertices.foreach_set('co', Q.astype(np.float32).ravel()); dm.loops.add(c_ * 3); dm.loops.foreach_set('vertex_index', np.arange(c_ * 3, dtype=np.int32)); dm.polygons.add(c_); dm.polygons.foreach_set('loop_start', np.arange(0, c_ * 3, 3, dtype=np.int32)); dm.update(calc_edges=True); dm.materials.append(M['roof']); c = dm.color_attributes.new('light', 'FLOAT_COLOR', 'POINT'); dm.color_attributes.active_color = c
    dots = bpy.data.objects.new('Dots', dm); col.objects.link(dots); [setattr(dots, f'visible_{v}', False) for v in ('diffuse', 'glossy', 'transmission', 'shadow')]; dots.select_set(True); bpy.context.view_layer.objects.active = dots; t = time.time(); bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS')
    L = np.empty(c_ * 12, np.float32); dm.color_attributes['light'].data.foreach_get('color', L); L = L.reshape(c_, 3, 4)[..., :3].mean(1); L[both] = np.maximum(L[both], L[first:]); L = L[:first][inv]; bpy.data.objects.remove(dots); E = np.empty(len(me.edges) * 2, np.int64); me.edges.foreach_get('vertices', E); E = E.reshape(-1, 2)
    w_ = 1. + np.bincount(E.ravel(), minlength=n)
    for _ in range(5): L = (np.stack([L[:, i] + np.bincount(E[:, 0], L[E[:, 1], i], n) + np.bincount(E[:, 1], L[E[:, 0], i], n) for i in range(3)], -1) / w_[:, None]).astype(np.float32)       # spread it evenly between neighbours
    me.calc_loop_triangles(); m = len(me.loop_triangles); li = np.empty(m * 3, np.int64); me.loop_triangles.foreach_get('loops', li); mi = np.empty(m, np.int64); me.loop_triangles.foreach_get('material_index', mi); pi = np.empty(m, np.int64); me.loop_triangles.foreach_get('polygon_index', pi); g = np.empty(len(me.polygons), np.int32); me.attributes['grp'].data.foreach_get('value', g); lv = np.empty(len(me.loops), np.int64); me.loops.foreach_get('vertex_index', lv)
    C = np.empty(len(me.loops) * 3); me.corner_normals.foreach_get('vector', C); C = C.reshape(-1, 3); UV = np.zeros((len(me.loops), 2)); u = me.uv_layers.get('uv')
    if u: q = np.empty(len(me.loops) * 2, np.float32); u.data.foreach_get('uv', q); UV = q.reshape(-1, 2)
    A = np.concatenate([V[lv[li]], C[li], L[lv[li]], UV[li]], 1).astype(np.float32); G = g[pi]; names = [x.material.name for x in s.material_slots]
    for gi in np.unique(G):
        for mt in np.unique(mi[G == gi]): r = np.repeat((G == gi) & (mi == mt), 3); data.setdefault((W[k], NAMES[gi], names[mt]), []).append(A[r])
    print(f'BAKED {k:7s} {n:8d} points {c_:7d} samples {time.time() - t:5.1f}s  light {np.percentile(L.mean(1), [5, 50, 95]).round(3).tolist()}', flush=True); tri += m
out = {}
for (f, g, m), Ls in sorted(data.items()):
    A = np.concatenate(Ls); q = np.round(A * np.array([2e5] * 3 + [500] * 3 + [0] * 3 + [2e4] * 2)).astype(np.int64); _, i, inv = np.unique(q, axis=0, return_index=True, return_inverse=True); key = f'{f}|{g}|{m}'; out[key + '|V'] = A[i]; out[key + '|I'] = inv.reshape(-1).astype(np.uint32); J.setdefault('meshes', []).append(key)
J['materials'] = {}
for m in {k.split('|')[2] for k in J['meshes']}: n_ = bpy.data.materials[m].node_tree.nodes['Principled BSDF']; v = lambda s: n_.inputs[s].default_value; J['materials'][m] = dict(color=[round(x, 4) for x in v('Base Color')[:3]], metallic=round(v('Metallic'), 3), rough=round(v('Roughness'), 3), coat=round(v('Coat Weight'), 3))
J['pivots'] = {**parts.PIVOTS, **parts.TURNS}; np.savez(os.path.join(H, 'build', OUT + '.npz'), **out); json.dump(J, open(os.path.join(H, 'build', OUT + '.json'), 'w'), indent=1); print('DETAIL', len(J['meshes']), 'meshes', tri, 'triangles', f'{time.time() - t0:.0f}s', flush=True)
