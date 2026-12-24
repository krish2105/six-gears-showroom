"""A real place, photographed all round (Poly Haven, CC0), with the car standing in it.
What the camera sees of the ground is the photo laid flat on the floor, so the camera may move a little and everything stays put."""
from base import *
PLACES = os.path.join(HERE, '..', 'renders', 'polyhaven', 'places')
#            file, height of the photographer's camera, compass turn that puts the road along +x, sun (turn after that, height)
ROAD = dict(file='goegap_road_8k.exr', h=1.6, turn=11.5, sun=(-47.7, 6.24)); BEND = dict(file='pink_sunrise_8k.exr', h=1.6, turn=0., sun=None)


def place(p, k=1., tint=(1, 1, 1), turn=None, sat=1., sky=None):
    """The world: seen straight by reflections, and laid on the ground for the camera. Returns the node that must follow the camera."""
    w = bpy.data.worlds.new('Place'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N = Net(nt); bg = nt.nodes['Background']; im = N.node('TexEnvironment'); im.image = bpy.data.images.load(os.path.join(PLACES, p['file'])); im.interpolation = 'Cubic' if False else 'Linear'
    d = N.vec('NORMALIZE', N.node('TexCoord').outputs['Generated']); s = N.node('SeparateXYZ'); N.put(s.inputs[0], d); at = N.node('CombineXYZ'); at.name = 'Eye'; e = N.node('SeparateXYZ'); N.put(e.inputs[0], at.outputs[0]); down = N.math('LESS_THAN', s.outputs[2], -.0005)
    t = N.math('DIVIDE', e.outputs[2], N.math('MAXIMUM', N.math('MULTIPLY', s.outputs[2], -1.), .0005)); hit = N.vec('ADD', at.outputs[0], N.vec('SCALE', d, k=t)); flat = N.vec('NORMALIZE', N.vec('SUBTRACT', hit, (0, 0, p['h'])))
    cam = N.math('MULTIPLY', down, N.node('LightPath').outputs['Is Camera Ray']); m = N.node('Mix', data_type='VECTOR'); N.put(m.inputs[0], cam); N.put(m.inputs[4], d); N.put(m.inputs[5], flat); r = N.node('VectorRotate', rotation_type='Z_AXIS'); N.put(r.inputs['Vector'], m.outputs[1]); r.inputs['Angle'].default_value = math.radians(p['turn'] if turn is None else turn)
    N.put(im.inputs[0], r.outputs[0]); hs = N.node('HueSaturation'); hs.inputs['Saturation'].default_value = sat; N.put(hs.inputs['Color'], im.outputs[0]); c = N.mix(1., hs.outputs[0], (*tint, 1), 'MULTIPLY'); N.put(bg.inputs[0], c); bg.inputs[1].default_value = k; w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 4096; return at


def eye(at, frames, P):
    for f, p in zip(frames, np.broadcast_to(P, (len(frames), 3))):
        for i in range(3): at.inputs[i].default_value = float(p[i]); at.inputs[i].keyframe_insert('default_value', frame=int(f))



def photo_ground(p, turn=None, near=34., far=58.):
    """The photo's ground as a real surface: it takes the car's shadow, its lamps and its colour like any road would."""
    E = np.load(os.path.join(PLACES, 'ground-light.npy' if 'goegap' in p['file'] else p['file'][:-4] + '-light.npy')); m = bpy.data.materials.new('Photo_Ground'); m.use_nodes = True; nt = m.node_tree; N = Net(nt); b = nt.nodes['Principled BSDF']; pos = N.node('NewGeometry').outputs['Position']
    r = N.node('VectorRotate', rotation_type='Z_AXIS'); N.put(r.inputs['Vector'], N.vec('NORMALIZE', N.vec('SUBTRACT', pos, (0, 0, p['h'])))); r.inputs['Angle'].default_value = math.radians(p['turn'] if turn is None else turn); im = N.node('TexEnvironment'); im.image = bpy.data.images.load(os.path.join(PLACES, p['file']), check_existing=True); N.put(im.inputs[0], r.outputs[0])
    N.put(b.inputs['Base Color'], N.mix(1., im.outputs[0], (*[float(math.pi / v) for v in E], 1), 'MULTIPLY')); b.inputs['Roughness'].default_value = .8; b.inputs['Specular IOR Level'].default_value = .1; N.put(b.inputs['Alpha'], N.range(N.vec('LENGTH', pos), near, far, 1., 0.)); s = far + 2; return obj('Photo_Ground', [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)], m)


def lamps_on(root, k=1., tail=1.):
    """What the lamps throw on the road."""
    for y in (-.66, .66):
        l = bpy.data.lights.new('Beam', 'SPOT'); l.energy = 420 * k; l.color = (.88, .94, 1.); l.spot_size = math.radians(52); l.spot_blend = 1.; l.shadow_soft_size = .06; o = bpy.data.objects.new('Beam', l); bpy.context.scene.collection.objects.link(o); o.parent = root; o.location = (2.34, y, .66); o.rotation_euler = (Vector((14, y * 1.2, -.95))).to_track_quat('-Z', 'Y').to_euler(); o.visible_glossy = False
    g = bpy.data.lights.new('Tail_Glow', 'AREA'); g.shape = 'RECTANGLE'; g.size, g.size_y = 1.4, .12; g.energy = 7 * tail; g.color = (1, .02, .012); o = bpy.data.objects.new('Tail_Glow', g); bpy.context.scene.collection.objects.link(o); o.parent = root; o.visible_glossy = False; o.location = (-2.42, 0, .80); o.rotation_euler = Vector((-1, 0, -.9)).to_track_quat('-Z', 'Y').to_euler()
