"""The laptop shots of the 30-second reel and the story: the live page plays on the laptop, and in the last shot also on a phone beside it.
run.sh lap desk|end [first last step]     -> frames/reel/desk/0000.jpg ... (75 pictures) and frames/reel/end (135)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import laptop as L
from laptop import *
A = sys.argv[sys.argv.index('--') + 1:]; SHOT = A[0]; COUNT = dict(desk=75, end=135)[SHOT]; FRAMES = range(*[int(v) for v in A[1:4]]) if len(A) > 1 else range(COUNT); SHOTS = os.path.join(HERE, 'frames', 'reel')
pic = lambda scene, i: os.path.join(SHOTS, scene, f'{i:04d}.jpg')


def phone(at, yaw, lean):
    """A plain phone on a small stand; its screen shines like the laptop's."""
    w, h, t = .0735, .1590, .0080; root = bpy.data.objects.new('Phone', None); bpy.context.scene.collection.objects.link(root); root.location = at; root.rotation_euler = (math.pi / 2 - lean, 0, yaw)
    edge, black = S.mat('Phone_Edge', (.16, .165, .175), .28, .95), S.mat('Phone_Glass', (.004, .004, .005), .06)
    for n, a, b, z, dz, r, m in (('Phone_Body', w, h, -t, t, .0125, edge), ('Phone_Front', w - .0016, h - .0016, 0., .0005, .0118, black)): p = L.plate(n, a, b, dz, r, m, z); p.parent = root; p.location = (0, h / 2, 0)
    m = bpy.data.materials.new('Phone_Screen'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); im, em, o_, gl, mx = [nt.nodes.new('ShaderNode' + k) for k in ('TexImage', 'Emission', 'OutputMaterial', 'BsdfGlossy', 'AddShader')]; gl.inputs[0].default_value = (.018, .018, .02, 1); gl.inputs['Roughness'].default_value = .06; em.inputs[1].default_value = 1.
    for a, b in ((im.outputs[0], em.inputs[0]), (em.outputs[0], mx.inputs[0]), (gl.outputs[0], mx.inputs[1]), (mx.outputs[0], o_.inputs[0])): nt.links.new(a, b)
    a, b, r = w - .0050, (w - .0050) * 844 / 390, .0098; q = np.linspace(0, np.pi / 2, 9); V = [(sx * (a / 2 - r) + r * math.cos(k + o), sy * (b / 2 - r) + r * math.sin(k + o)) for sx, sy, o in ((1, 1, 0), (-1, 1, np.pi / 2), (-1, -1, np.pi), (1, -1, 1.5 * np.pi)) for k in q]
    s = obj('Phone_Screen', [(x, y, 0) for x, y in V], [tuple(range(len(V)))], m); uv = s.data.uv_layers.new(name='UV'); [setattr(uv.data[l.index], 'uv', (V[l.vertex_index][0] / a + .5, V[l.vertex_index][1] / b + .5)) for l in s.data.loops]; s.parent = root; s.location = (0, h / 2, .0009)
    rest = L.plate('Phone_Rest', .046, .050, .0050, .006, S.mat('Rest', (.02, .02, .022), .45)); rest.location = (at[0] + .012 * math.sin(yaw), at[1] + .012, 0); return im


def main():
    import time; im = L.build(); sc = bpy.context.scene; old = sc.camera; t = np.arange(-1, COUNT + 1) / FPS; w = lambda *p: sum(a * np.sin(2 * np.pi * f * t + q) for a, f, q in p); ph = None; mid = np.array([0, .160, .096])
    if SHOT == 'desk': d = .655 + .19 * ease(.1, 2.1, t) + .010 * t; az = np.radians(-7 + 9 * ease(0, 2.6, t)); el = np.radians(8 + 5 * ease(0, 2.2, t)); look = np.stack([.0 * t, np.full(len(t), .16), .112 - .022 * ease(0, 2., t)], -1)
    else:
        ph = phone((.098, -.085, .006), math.radians(-9), math.radians(14)); car = bpy.data.objects.get('Model'); car and setattr(car, 'location', (-.070, -.178, 0))
        d = .90 - .035 * t / t[-1] - .05 * (1 - (1 - np.clip(t / 1.0, 0, 1)) ** 3); az = np.radians(5 - 7 * t / 4.5); el = np.radians(np.full(len(t), 12.)); look = np.stack([np.full(len(t), .010), np.full(len(t), .10), np.full(len(t), .066)], -1)
    shake = np.stack([w((.0016, .37, 2.), (.0005, 1.3, 1.)), np.zeros(len(t)), w((.0013, .41, .3), (.0004, 1.6, 2.))], -1); P = np.stack([look[:, 0] + d * np.cos(el) * np.sin(az), look[:, 1] - d * np.cos(el) * np.cos(az), look[:, 2] + d * np.sin(el)], -1) + shake
    cam = camera(np.arange(-1, COUNT + 1), P, look + shake * .5, 39.5, np.linalg.norm(np.array([.03, .10, .10]) - P, axis=1), 8.0, np.zeros(len(t))); cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36.; cam.data.clip_start = .01; sc.camera = cam
    sc.render.resolution_percentage = int(os.environ.get('PCT', 100)); sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 96
    if os.environ.get('CPU'): sc.cycles.device = 'CPU'
    out = os.path.join(SHOTS, os.environ.get('OUT', SHOT)); os.makedirs(out, exist_ok=True); t0 = time.time(); n = 0
    def put(node, path): was = node.image; node.image = bpy.data.images.load(path); node.image.colorspace_settings.name = 'sRGB'; was and bpy.data.images.remove(was)
    for f in FRAMES:
        p = os.path.join(out, f'{f:04d}.jpg')
        if os.path.exists(p) and not os.environ.get('AGAIN'): continue
        put(im, pic('screen', min(134, f))); ph and put(ph, pic('coast', min(99, int(f * .73)))); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True); n += 1
    print('DONE lap', SHOT, n, f'{(time.time() - t0) / max(1, n):.1f}s each', flush=True)


main()
