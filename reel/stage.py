"""The car as one instanced collection, plus the helpers every set uses."""
import bpy, math, os, sys, numpy as np
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'model')]
import scene as S
FPS = 30; R_TYRE = .316; HUB_F, HUB_R = None, None
lin = lambda h: tuple(((c / 12.92) if c <= .04045 else ((c + .055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
# name on the page, letters behind the car, paint, how metallic, room colour
GEARS = [('Candy White', 'VIRTUS', (.78, .785, .785), .0, lin('#D08A1E')), ('Reflex Silver', 'SILVER', (.46, .465, .475), .85, lin('#4F6F8C')), ('Carbon Steel Grey', 'CARBON', (.115, .118, .122), .80, lin('#A2442A')),
         ('Deep Black Pearl', 'BLACK', (.0045, .0045, .0055), .25, lin('#1F5C4C')), ('Wild Cherry Red', 'CHERRY', (.235, .012, .030), .62, lin('#7A1E33')), ('Lava Blue', 'LAVA', (.010, .062, .135), .66, lin('#1B5277'))]
ease = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
out3 = lambda a, b, x: 1 - (1 - np.clip((np.asarray(x, float) - a) / (b - a), 0, 1)) ** 3
def back(a, b, x, k=1.5): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1) - 1; return 1 + (k + 1) * t ** 3 + k * t ** 2


def clean():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'


def attr(nt, name, kind='INSTANCER'): n = nt.nodes.new('ShaderNodeAttribute'); n.attribute_type = kind; n.attribute_name = name; return n


def math_(nt, op, a, b=None, c=None):
    n = nt.nodes.new('ShaderNodeMath'); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if hasattr(v, 'links'): nt.links.new(v, n.inputs[i])
        else: n.inputs[i].default_value = v
    return n.outputs[0]


def load_car(face=False):
    """All parts in one collection that is only ever shown through instances; each instance carries its own paint and lamp switch."""
    M = S.materials(); car = bpy.data.collections.new('Car'); cache = os.path.join(HERE, '..', 'renders', 'cache'); fair = dict(np.load(os.path.join(cache, 'fair.npz'))) if os.path.exists(os.path.join(cache, 'fair.npz')) and not os.environ.get('RAW') else {}
    for p in ('body', 'lamp', 'nose', 'wheel', 'inner', 'side', 'back', 'tail', 'detail', 'cabin') + (('face',) if face else ()):
        with bpy.data.libraries.load(os.path.join(cache, p + '.blend')) as (src, dst): dst.objects = src.objects
        for o in dst.objects:
            for s in o.material_slots: s.material = bpy.data.materials[s.material.name.split('.')[0]]
            car.objects.link(o)
            if o.name in fair and len(o.data.vertices) == len(fair[o.name]): o.data.normals_split_custom_set_from_vertices(fair[o.name].tolist())
            if p == 'wheel' or o.name.startswith('Face_Wheel_'): o['wheel'] = 1
    # ---- four wheels that can turn: the straight-ahead rear pair is reused in front
    from wheel import HUB2, PT; HUB = PT['hub_f']; hubs = dict(FR=HUB, FL=HUB * [1, -1, 1], RR=HUB2, RL=HUB2 * [1, -1, 1]); piv = {}
    for k, h in hubs.items():
        steer = bpy.data.objects.new('Steer_' + k, None); steer.location = h; spin = bpy.data.objects.new('Spin_' + k, None); spin.parent = steer; car.objects.link(steer); car.objects.link(spin); piv[k] = (steer, spin)
    for o in [o for o in car.objects if 'wheel' in o]:
        me = o.data; V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); still = o.name.startswith(('Caliper',))
        for side, sg in (('R', -1), ('L', 1)):
            keep = (V[:, 0] < -1.3) & (V[:, 1] * sg > 0); idx = np.full(len(V), -1); idx[keep] = np.arange(keep.sum()); F = [tuple(idx[i] for i in p.vertices) for p in me.polygons if keep[p.vertices[0]]]
            if not F: continue
            m = bpy.data.meshes.new(o.name + side); m.from_pydata((V[keep] - HUB2 * [1, -sg, 1]).tolist(), [], F); m.materials.append(o.material_slots[0].material); m.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); m.set_sharp_from_angle(angle=math.radians(38))
            for end in 'FR': q = bpy.data.objects.new(o.name + end + side, m); q.parent = piv[end + side][0 if still else 1]; car.objects.link(q)
        bpy.data.objects.remove(o)
    # ---- paint and lamps read their settings from the instance
    nt = bpy.data.materials['Paint'].node_tree; b = nt.nodes['Principled BSDF']; a = attr(nt, 'paint'); nt.links.new(a.outputs['Color'], b.inputs['Base Color']); m = attr(nt, 'metal'); nt.links.new(m.outputs['Fac'], b.inputs['Metallic']); b.inputs['Roughness'].default_value = .36; b.inputs['Coat Roughness'].default_value = .015; b.inputs['Specular IOR Level'].default_value = .4
    for name, sw, col, k in (('Light_Guide', 'lamps', (.90, .95, 1.), 14.), ('Projector_Lens', 'lamps', (.92, .96, 1.), 5.), ('Tail_Red', 'tail', (1., .012, .010), 3.2), ('Bright_Bar', 'tail', (1., .016, .012), 7.)):
        nt = bpy.data.materials[name].node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value = (*col, 1); a = attr(nt, sw); nt.links.new(math_(nt, 'MULTIPLY_ADD', a.outputs['Fac'], k, .02 if sw == 'lamps' else 0.), b.inputs['Emission Strength'])
    # ---- show plates: black letters on both number plates
    ink = S.mat('Plate_Ink', (.012, .012, .014), .5); f = bpy.data.fonts.load(os.path.join(HERE, 'fonts', 'letters.ttf'), check_existing=True); bpy.data.materials['Plate'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.80, .80, .79, 1) if 'Plate' in bpy.data.materials else None
    for n, sg in (('Plate', 1), ('Rear_Plate', -1)):
        o = car.objects.get(n) or next((q for q in car.objects if q.name.split('.')[0] == n), None)
        if not o: continue
        V = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3); c = V.mean(0); u_, s_, vt = np.linalg.svd(V - c, full_matrices=False); nrm = vt[2] * np.sign(vt[2][0] * sg); face = ((V - c) @ nrm).max(); side = np.array([0., sg, 0]); up = np.cross(nrm, side)
        cu = bpy.data.curves.new('Plate_Text', 'FONT'); cu.body = 'TOPLINE'; cu.font = f; cu.size = .098; cu.align_x, cu.align_y = 'CENTER', 'CENTER'; cu.space_character = 1.12; cu.materials.append(ink); t = bpy.data.objects.new('Plate_Text_' + n, cu); R = np.stack([side, up, nrm], 1); mw = Matrix([[*map(float, r)] for r in R]).to_4x4(); mw.translation = Vector((c + nrm * (face + .0006)).tolist()); t.matrix_world = mw; car.objects.link(t)
    return M, car, piv


def put_car(car, gear, at=(0, 0, 0), yaw=0., lamps=0., tail=0., name='Virtus'):
    """One car: `at` is the middle between the axles on the ground, yaw 0 faces +x."""
    root = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(root); root.location = at; root.rotation_euler = (0, 0, yaw)
    o = bpy.data.objects.new(name + '_Shape', None); o.instance_type = 'COLLECTION'; o.instance_collection = car; o.parent = root; o.location = (1.3255, 0, 0); bpy.context.scene.collection.objects.link(o)
    c = GEARS[gear]; o['paint'] = [float(v) for v in c[2]]; o['metal'] = float(c[3]); o['lamps'] = float(lamps); o['tail'] = float(tail); root.empty_display_size = .1; return root, o


def key(idb, path, frames, values, index=-1):
    for f, v in zip(frames, values):
        if path.startswith('['): idb[path[2:-2]] = float(v)
        elif index >= 0: getattr(idb, path)[index] = float(v)
        else: setattr(idb, path, v)
        idb.keyframe_insert(path, index=index, frame=int(f))


def camera(frames, P, T, lens, focus=None, fstop=5.6, roll=None):
    sc = bpy.context.scene; c = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(c); sc.camera = c; c.data.clip_start = .03; c.data.clip_end = 6000; c.rotation_mode = 'QUATERNION'; q0 = None
    P, T, lens = np.broadcast_to(P, (len(frames), 3)), np.broadcast_to(T, (len(frames), 3)), np.broadcast_to(lens, (len(frames),)); c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    for i, f in enumerate(frames):
        d = Vector(T[i]) - Vector(P[i]); up = 'Y'; q = d.to_track_quat('-Z', up)
        if roll is not None: q = q @ Euler((0, 0, float(roll[i]))).to_quaternion()
        if q0 is not None and q0.dot(q) < 0: q.negate()
        q0 = q; c.location = P[i]; c.rotation_quaternion = q; c.data.lens = float(lens[i]); c.data.dof.focus_distance = float(d.length if focus is None else focus[i])
        c.keyframe_insert('location', frame=int(f)); c.keyframe_insert('rotation_quaternion', frame=int(f)); c.data.keyframe_insert('lens', frame=int(f)); c.data.dof.keyframe_insert('focus_distance', frame=int(f))
    return c


def emit(name, col, k):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = k; return m


def obj(name, V, F, m, smooth=False, coll=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], F); me.materials.append(m); me.polygons.foreach_set('use_smooth', np.full(len(F), smooth)); me.update(); o = bpy.data.objects.new(name, me); (coll or bpy.context.scene.collection).objects.link(o); return o


def cube(name, size, at, m, bevel=0., rot=(0, 0, 0)):
    x, y, z = np.array(size) / 2; o = obj(name, [(-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z), (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], m); o.location = at; o.rotation_euler = rot
    if bevel: b = o.modifiers.new('Bevel', 'BEVEL'); b.width = bevel; b.segments = 3; b.limit_method = 'ANGLE'
    return o


def area(name, at, tgt, size, power, col=(1, 1, 1), shown=False, spread=180.):
    l = bpy.data.lights.new(name, 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = size; l.energy = power; l.color = col; l.spread = math.radians(spread); o = bpy.data.objects.new(name, l); o.location = at; bpy.context.scene.collection.objects.link(o); d = Vector(tgt) - Vector(at); o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = shown; return o


def mirror_floor(size=60., tint=(.105, .11, .118), rough=.05, z=0.):
    m = bpy.data.materials.new('Mirror_Floor'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*tint, 1); b.inputs['Metallic'].default_value = 1.; b.inputs['Roughness'].default_value = rough
    tc, ns, rp = nt.nodes.new('ShaderNodeTexCoord'), nt.nodes.new('ShaderNodeTexNoise'), nt.nodes.new('ShaderNodeMapRange'); ns.inputs['Scale'].default_value = .9; ns.inputs['Detail'].default_value = 6; rp.inputs['To Min'].default_value = rough * .6; rp.inputs['To Max'].default_value = rough * 1.7
    nt.links.new(tc.outputs['Object'], ns.inputs['Vector']); nt.links.new(ns.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Roughness']); s = size; return obj('Floor', [(-s, -s, z), (s, -s, z), (s, s, z), (-s, s, z)], [(0, 1, 2, 3)], m)


def world(col=(.004, .0045, .006), k=1.):
    w = bpy.data.worlds.new('Set'); bpy.context.scene.world = w; w.use_nodes = True; b = w.node_tree.nodes['Background']; b.inputs[0].default_value = (*col, 1); b.inputs[1].default_value = k; return w


def text(word, m, height=1., depth=.30, bevel=.022, font='letters.ttf', gap=.055):
    """Each letter as its own object standing upright, facing -y. Returns [(object, middle x)] and the whole width."""
    f = bpy.data.fonts.load(os.path.join(HERE, 'fonts', font), check_existing=True); out, x = [], 0.
    for ch in word:
        c = bpy.data.curves.new('Letter_' + ch, 'FONT'); c.body = ch; c.font = f; c.size = 1.; c.extrude = depth / 2; c.bevel_depth = 0. if ch == 'B' else bevel; c.bevel_resolution = 3; c.resolution_u = 10; c.materials.append(m)
        o = bpy.data.objects.new('Letter_' + ch, c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); bb = np.array(o.bound_box); out.append((o, bb[:, 0].min(), bb[:, 0].max(), bb[:, 1].max()))
    cap = max(q[3] for q in out if q[0].data.body not in 'CSGOQ') if any(q[0].data.body not in 'CSGOQ' for q in out) else out[0][3]; k = height / cap; L = []
    for o, a, b, _ in out: o.scale = (k, k, k); o.rotation_euler = (math.pi / 2, 0, 0); o.location = (x - a * k, 0, 0); L.append((o, x + (b - a) * k / 2)); x += (b - a) * k + gap * height
    w = x - gap * height
    for o, _ in L: o.location.x -= w / 2
    return [(o, c - w / 2) for o, c in L], w


def engine(samples=24, w=1280, h=720, blur=.45, look='AgX - Medium High Contrast', exposure=0.):
    sc = bpy.context.scene; S.engine(samples); r = sc.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, int(os.environ.get('PCT', 100)); r.use_persistent_data = True; r.fps = FPS; r.use_motion_blur = blur > 0; r.motion_blur_shutter = blur or .1; sc.view_settings.look = look; sc.view_settings.exposure = exposure
    sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 5; sc.cycles.transparent_max_bounces = 10; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False; sc.cycles.adaptive_threshold = .03; sc.cycles.sample_clamp_indirect = 4.; sc.cycles.use_light_tree = True


def alive(p):
    """When the Mac runs short of memory the graphics chip can drop the whole scene without an error and every later picture is one flat colour. Throw such a picture away and stop; all.sh starts again from there."""
    i = bpy.data.images.load(p); a = np.empty(len(i.pixels), np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); a = a.reshape(-1, 4)[::97, :3]
    if a.std(0).max() < .01: os.remove(p); print('Error: DEAD PICTURE, starting again', p[-14:], flush=True); os._exit(3)


def shoot(folder, frames, step=1):
    """Render the frames that are not there yet, so a stopped run can carry on."""
    import time; sc = bpy.context.scene; d = os.path.join(HERE, 'frames', folder); os.makedirs(d, exist_ok=True); sc.render.image_settings.file_format = 'PNG'; t0 = time.time(); n = 0
    for f in frames:
        p = os.path.join(d, f'{f:04d}.png')
        if os.path.exists(p) and not os.environ.get('AGAIN'): continue
        sc.frame_set(int(f)); sc.render.filepath = p; bpy.ops.render.render(write_still=True); alive(p); n += 1; print(f'FRAME {folder} {f} {(time.time() - t0) / n:.1f}s each', flush=True)
    print('DONE', folder, n, 'frames', f'{time.time() - t0:.0f}s', flush=True)
