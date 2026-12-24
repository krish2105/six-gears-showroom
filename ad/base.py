"""The commercial: shared set tools. One dark light-studio and one road at sunrise, both filmed upright, 30 pictures a second."""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, '..', 'reel'), os.path.join(HERE, '..', 'model')]
from stage import *
import stage
from finish import Net
FPS = 30; HERE = os.path.dirname(os.path.abspath(__file__))


def whole(p):
    """Dark pictures are fine here; only a picture that is one single colour is thrown away."""
    i = bpy.data.images.load(p); a = np.empty(len(i.pixels), np.float32); i.pixels.foreach_get(a); bpy.data.images.remove(i); a = a.reshape(-1, 4)[::97, :3]
    if a.std(0).max() < 2e-4: print('FLAT', p[-12:], a.mean(), flush=True)
stage.alive = whole
LOW = .014                                                                      # the body sits this much closer to its wheels: people on board, springs settled


def put_car(*a, **k): root, o = stage.put_car(*a, **k); o.location[2] = -LOW; return root, o


def the_car(new=True, cabin=False):
    """The car with its 2026 face; the pieces that face replaces are taken out. cabin: the detailed inside instead of the simple one."""
    import re; sys.path.insert(0, os.path.join(HERE, '..', 'site3d')); import parts
    M, car, piv = load_car(new); keep = bpy.data.materials['Tyre'].node_tree; b = keep.nodes['Principled BSDF']; L = b.inputs['Base Color'].links[0]; mx = keep.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1.; mx.inputs['B'].default_value = (.26, .27, .30, 1); keep.links.new(L.from_socket, mx.inputs['A']); keep.links.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Specular IOR Level'].default_value = .22
    for q in piv: piv[q][0].location[2] += LOW
    for o in car.all_objects:                                                    # springs and arms are dusty and in the shade
        if o.name.split('.')[0] in ('Strut', 'Front_Arms', 'Rear_Axle'): o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(bpy.data.materials['Inner_Black'])
    # the narrow faces inside the door gaps are in the dark on a real car: without this the low sun makes them glow like red lamps
    P = bpy.data.materials['Paint'].node_tree; N = Net(P); b = P.nodes['Principled BSDF']; p_, n_ = N.node('SeparateXYZ'), N.node('SeparateXYZ'); N.put(p_.inputs[0], N.node('TexCoord').outputs['Object']); N.put(n_.inputs[0], N.node('TexCoord').outputs['Normal']); ay = N.math('ABSOLUTE', p_.outputs[1])
    gap = N.math('MULTIPLY', N.math('MULTIPLY', N.range(N.math('ABSOLUTE', n_.outputs[0]), .42, .68, 0., 1.), N.math('MULTIPLY', N.math('GREATER_THAN', ay, .60), N.math('LESS_THAN', ay, .935))), N.math('MULTIPLY', N.math('GREATER_THAN', p_.outputs[0], -2.55), N.math('LESS_THAN', p_.outputs[0], -.36))); keep_ = N.math('SUBTRACT', 1., N.math('MULTIPLY', gap, .985)); q = N.node('CombineColor'); [N.put(q.inputs[i], keep_) for i in range(3)]
    c_ = b.inputs['Base Color'].links[0].from_socket; N.put(b.inputs['Base Color'], N.mix(1., c_, q.outputs[0], 'MULTIPLY')); N.put(b.inputs['Coat Weight'], keep_); N.put(b.inputs['Specular IOR Level'], N.math('MULTIPLY', keep_, .3))
    if cabin:
        for o in list(car.objects):
            if o.name.split('.')[0] in parts.STAND_IN: bpy.data.objects.remove(o)
        for p in ('dash', 'seats', 'console', 'doors'):
            with bpy.data.libraries.load(os.path.join(HERE, '..', 'renders', 'cache', p + '.blend')) as (src, dst): dst.objects = src.objects
            for o in dst.objects:
                for q in o.material_slots: q.material = bpy.data.materials[q.material.name.split('.')[0]]
                car.objects.link(o)
    if new:
        for o in list(car.objects):
            base = re.sub(r'(\.\d+)?([FR][LR])?$', '', o.name) if o.parent and o.parent.name.startswith(('Spin_', 'Steer_')) else o.name.split('.')[0]
            if parts.OLD.match(base): bpy.data.objects.remove(o)
    return M, car, piv


def bloom(k=.35, streak=.0):
    """What a real lens does around very bright spots."""
    sc = bpy.context.scene; nt = bpy.data.node_groups.new('Lens', 'CompositorNodeTree'); sc.compositing_node_group = nt; nt.interface.new_socket('Image', in_out='OUTPUT', socket_type='NodeSocketColor'); r, o = nt.nodes.new('CompositorNodeRLayers'), nt.nodes.new('NodeGroupOutput'); last = r.outputs['Image']
    for kind, v in (('Bloom', k), ('Streaks', streak)):
        if not v: continue
        g = nt.nodes.new('CompositorNodeGlare'); I = g.inputs; I['Type'].default_value = kind; I['Quality'].default_value = 'High'; I['Threshold'].default_value = 1.6; I['Strength'].default_value = v; I['Size'].default_value = .55
        if kind == 'Streaks': I['Streaks'].default_value = 2; I['Fade'].default_value = .93; I['Streaks Angle'].default_value = 0.; I['Threshold'].default_value = 4.
        nt.links.new(last, I['Image']); last = g.outputs['Image']
    nt.links.new(last, o.inputs[0]); sc.render.use_compositing = True


def softbox(name, at, tgt, size, k, col=(1, 1, 1), soft=.45, seen=False, long=None):
    """A light the size of a room, bright in the middle and fading to its edges like stretched cloth lit from behind. The car shows this gradient; that is what makes paint look like paint."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = Net(nt); out, em = N.node('OutputMaterial'), N.node('Emission'); nt.links.new(em.outputs[0], out.inputs[0]); s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('TexCoord').outputs['Generated'])
    e = [N.range(N.math('ABSOLUTE', N.math('SUBTRACT', N.math('MULTIPLY', s.outputs[i], 2.), 1.)), 1. - q, 1., 1., 0.) for i, q in ((0, long if long is not None else soft), (1, soft))]; power = N.node('Value'); power.name = 'Power'; power.outputs[0].default_value = k
    back = N.node('NewGeometry'); N.put(em.inputs['Color'], (*col, 1)); N.put(em.inputs['Strength'], N.math('MULTIPLY', N.math('MULTIPLY', power.outputs[0], N.math('MULTIPLY', e[0], e[1])), N.math('SUBTRACT', 1., back.outputs['Backfacing'])))
    x, y = size[0] / 2, size[1] / 2; o = obj(name, [(-x, -y, 0), (-x, y, 0), (x, y, 0), (x, -y, 0)], [(0, 1, 2, 3)], m); o.location = at; o.rotation_euler = (Vector(tgt) - Vector(at)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = seen; o.visible_shadow = False; return o


def power(o): return o.active_material.node_tree.nodes['Power'].outputs[0]


def dark_floor(rough=.07, wet=True):
    """Black polished stone, slightly uneven, so mirrored lights break up a little."""
    m = bpy.data.materials.new('Studio_Floor'); m.use_nodes = True; N = Net(m.node_tree); b = m.node_tree.nodes['Principled BSDF']; pos = N.node('TexCoord').outputs['Object']
    def noise(sc, det, r=.55): t = N.node('TexNoise'); N.put(t.inputs['Vector'], pos); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = r; return t.outputs[0]
    big, fine, grit = noise(.6, 7), noise(7, 9, .7), noise(260, 2); b.inputs['Base Color'].default_value = (.0065, .0066, .0070, 1); b.inputs['Specular IOR Level'].default_value = .5
    N.put(b.inputs['Roughness'], N.math('ADD', rough, N.math('ADD', N.range(big, .38, .62, 0., .10), N.range(fine, .35, .75, 0., .07)))); bp = N.node('Bump'); bp.inputs['Strength'].default_value = .35; bp.inputs['Distance'].default_value = .0010; N.put(bp.inputs['Height'], N.math('ADD', N.math('MULTIPLY', grit, .4), fine)); N.put(b.inputs['Normal'], bp.outputs[0])
    s = 60.; return obj('Floor', [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)], m)


def setup(samples=64, blur=.5, look='AgX - Medium High Contrast', exposure=0.):
    engine(samples, w=1080, h=1920, blur=blur, look=look, exposure=exposure); sc = bpy.context.scene; sc.render.fps = FPS; sc.cycles.adaptive_threshold = .02; sc.cycles.sample_clamp_indirect = 8.; sc.cycles.sample_clamp_direct = 14.; sc.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; sc.cycles.denoising_prefilter = 'ACCURATE'; return sc


def still(p, P, T, lens, focus=None, fstop=4., pct=50):
    """One test picture."""
    import time; sc = bpy.context.scene
    if sc.camera: bpy.data.objects.remove(sc.camera)
    c = camera([1], np.array([P], float), np.array([T], float), lens, None if focus is None else [float(np.linalg.norm(np.array(focus, float) - np.array(P, float)))], fstop); sc.frame_set(1); sc.render.resolution_percentage = pct; sc.render.filepath = p; sc.render.image_settings.file_format = 'PNG'; t = time.time(); bpy.ops.render.render(write_still=True); print('PIC', os.path.basename(p), f'{time.time() - t:.1f}s', flush=True)
