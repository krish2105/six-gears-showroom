"""Trees and plants as eight views each, lit by the sky of the place they stand in.
blender -b --factory-startup -P trees.py -- PLACE NAME [size]      -> build/trees/PLACE-NAME.png (4 x 2 views, turning left by 45 degrees each)"""
import sys, os, math; H = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(H, '..', '..'); sys.path[:0] = [H]
import bpy, numpy as np; from mathutils import Vector
place, name, *r = sys.argv[sys.argv.index('--') + 1:]; SIZE = int(r[0]) if r else 512; PH = os.path.join(ROOT, 'renders', 'polyhaven')
from places import SKIES
TREES = { # file, [object, where, turned by, scale], height wanted (metres), how steeply it is looked at
    'jacaranda': ('jacaranda_tree', [('jacaranda_tree_LOD1', 0, 0, 0, 1)], 13.5), 'small': ('tree_small_02', [('tree_small_02_LOD1', 0, 0, 0, 1)], 8.), 'island': ('island_tree_01', [('island_tree_01_LOD0', 0, 0, 0, 1)], 6.5), 'broad': ('island_tree_02', [('island_tree_02_LOD0', 0, 0, 0, 1)], 6.),
    'bush': ('searsia_lucida', [('searsia_lucida_a_LOD1', 0, 0, 0, 1), ('searsia_lucida_b_LOD1', .9, .35, 1.9, .9), ('searsia_lucida_c_LOD1', -.8, .5, 4., 1.), ('searsia_lucida_d_LOD1', -.15, -.8, 2.6, 1.05)], 2.6), 'fern': ('fern_02', [('fern_02_b', 0, 0, 0, 1), ('fern_02_c', .12, .1, 2.1, .95), ('fern_02_b', -.12, .08, 3.9, .8), ('fern_02_c', 0, -.14, 5.1, .9)], .62, .34),
    'coconut': ('own', 'coconut', 11.), 'date': ('own', 'date', 8.), 'ashoka': ('own', 'ashoka', 9.2), 'poplar': ('own', 'poplar', 11.), 'bougain': ('own', 'bougain', 1.8), 'thor': ('own', 'thor', 2.4) }
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
file, pick, tall, *tilt = TREES[name]; tilt = tilt[0] if tilt else .06
if file == 'own': from palm import palm, plant; obs = palm(pick) if pick in ('coconut', 'date') else plant(pick)
else:
    with bpy.data.libraries.load(os.path.join(PH, file, file + '.blend')) as (s, d): d.objects = [n for n in s.objects if n in {q[0] for q in pick}]
    src = {o.name: o for o in d.objects}; obs = []
    for n, x, y, a, k_ in pick: o = bpy.data.objects.new(n, src[n].data); o.location = (x, y, 0); o.rotation_euler.z = a; o.scale = (k_,) * 3; sc.collection.objects.link(o); obs.append(o)
bpy.context.view_layer.update(); P = np.concatenate([np.array([o.matrix_world @ Vector(c) for c in o.bound_box]) for o in obs]); lo, hi = P.min(0), P.max(0); mid = (lo + hi) / 2; print('TREE', name, len(obs), 'objects', (hi - lo).round(2), [o.name for o in obs][:8])
k = tall / (hi[2] - lo[2]); root = bpy.data.objects.new('Root', None); sc.collection.objects.link(root)
for o in obs:
    if o.parent not in obs: m = o.matrix_world.copy(); o.parent = root; o.matrix_world = m
root.scale = (k,) * 3; base = (np.array([mid[0], mid[1], lo[2]]) * k); root.location = tuple(-base)
wide = max(hi[0] - lo[0], hi[1] - lo[1]) * k * 1.12; frame = max(wide, tall * 1.04); sky = SKIES['day' if place == 'dubai' else place] # its palms stand on other roads too
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
if sky.get('file'): e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(sky['file']); mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2] = sky['turn']; nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], bg.inputs[0])
else: bg.inputs[0].default_value = (*sky['colour'], 1)
bg.inputs[1].default_value = sky.get('power', 1.)
for at, col, watt, size in sky.get('lamps', []): l = bpy.data.lights.new('L', 'AREA'); l.energy = watt; l.color = col; l.size = size; o = bpy.data.objects.new('L', l); o.location = at; o.rotation_euler = (Vector((0, 0, tall * .5)) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=80); g = bpy.context.object; g.is_holdout = False; g.visible_camera = False; m = bpy.data.materials.new('G'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*sky.get('ground', (.12, .12, .11)), 1); g.data.materials.append(m)
cd = bpy.data.cameras.new('C'); cam = bpy.data.objects.new('C', cd); sc.collection.objects.link(cam); sc.camera = cam; cd.type = 'ORTHO'; cd.ortho_scale = frame; cd.clip_end = 200
sys.path[:0] = [os.path.join(ROOT, 'model')]; sc.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.refresh_devices(); [setattr(d, 'use', d.type == 'METAL') for d in p.devices]; sc.cycles.device = 'GPU'; sc.cycles.samples = 48; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 24; sc.render.film_transparent = True
sc.view_settings.view_transform = 'Raw'; sc.render.image_settings.file_format = 'OPEN_EXR'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.resolution_x = sc.render.resolution_y = SIZE; sc.render.use_persistent_data = True
O = os.path.join(H, '..', 'build', 'trees'); os.makedirs(O, exist_ok=True); A = np.zeros((SIZE * 2, SIZE * 4, 4), np.float32); aim = Vector((0, 0, frame * .5 - .01 * tall))
for i in range(8): # view i: the eye stands at angle i * 45 degrees, counted from +x towards +y
    a = i * math.pi / 4; cam.location = aim + Vector((math.cos(a), math.sin(a), tilt)) * 60; cam.rotation_euler = (aim - cam.location).to_track_quat('-Z', 'Y').to_euler(); f = os.path.join(O, f'tmp-{place}-{name}.exr'); sc.render.filepath = f
    for go in range(6): # a picture without any see-through corner has failed (the graphics card was busy): once more
        bpy.ops.render.render(write_still=True); im = bpy.data.images.load(f); q = np.empty(SIZE * SIZE * 4, np.float32); im.pixels.foreach_get(q); bpy.data.images.remove(im); q = q.reshape(SIZE, SIZE, 4)[::-1]
        if q[:9, :9, 3].max() < .5 and q[..., 3].max() > .5: break
    else: raise SystemExit('view failed')
    r_, c = divmod(i, 4); A[r_ * SIZE:(r_ + 1) * SIZE, c * SIZE:(c + 1) * SIZE] = q
os.remove(f); np.savez_compressed(os.path.join(O, f'{place}-{name}.npz'), a=A.astype(np.float16), size=frame, tall=tall); print('VIEWS', place, name, 'frame', round(frame, 2), 'm', 'cover', round(float((A[..., 3] > .5).mean()), 3), 'bright', np.percentile(A[..., :3][A[..., 3] > .9], [50, 98]).round(3))
