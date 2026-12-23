"""The reel's own shot: a plain laptop on a dark, shiny desk at night, filmed by hand, 1080 x 1920. The page plays on the screen and lights the desk.
blender -b -P laptop.py -- [first last step | 0,100,...]"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
N = 1260; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; PAGE = os.path.join(HERE, 'frames', 'page'); SW, SH = .3400, .19125; W, D, T = .3560, .2420, .0125; TILT = math.radians(18)


def plate(name, w, d, h, r, m, z=0.):
    """A flat slab with round corners and a soft edge."""
    a = np.linspace(0, np.pi / 2, 9); c = [(sx * (w / 2 - r) + r * math.cos(q + o), sy * (d / 2 - r) + r * math.sin(q + o)) for sx, sy, o in ((1, 1, 0), (-1, 1, np.pi / 2), (-1, -1, np.pi), (1, -1, 1.5 * np.pi)) for q in a]; n = len(c)
    o = obj(name, [(x, y, z) for x, y in c] + [(x, y, z + h) for x, y in c], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, True); b = o.modifiers.new('B', 'BEVEL'); b.width = min(.0011, h * .3); b.segments = 3; b.limit_method = 'ANGLE'; o.data.set_sharp_from_angle(angle=math.radians(40)); return o


def build():
    clean(); world((.006, .007, .010)); S.mat('Paint', (.5, .5, .5), .5); metal = S.mat('Case', (.105, .108, .115), .34, .95); key_ = S.mat('Keys', (.012, .012, .013), .48); well = emit('Well', (.80, .88, 1.), .06); glass = S.mat('Bezel', (.004, .004, .005), .10, 0., Coat_Weight=1., Coat_Roughness=.02); pad_ = S.mat('Pad', (.085, .088, .094), .28, .85)
    base = plate('Base', W, D, T, .012, metal, .003); [plate('Foot', .03, .006, .003, .0025, key_).__setattr__('location', (x, y, 0)) for x in (-.14, .14) for y in (-.10, .10)]
    plate('Well', .292, .110, .0004, .004, well, T + .003).location = (0, .040, 0); p = plate('Pad', .128, .080, .0004, .006, pad_, T + .003); p.location = (0, -.070, 0)
    rows = [(14, 1.), (14, 1.), (13, 1.0), (12, 1.0), (11, 1.0)]; y = .040 + .044
    for r, (n, _) in enumerate(rows):
        h = .0125 if r == 0 else .0172; w = .286 / n
        for i in range(n): k = plate('Key', w - .0028, h - .0026, .0014, .0018, key_, T + .0031); k.location = (-.143 + w * (i + .5), y - (h - .0172) / 2, 0)
        y -= .0195 if r else .0178
    x = -.143
    for w in (.021, .021, .021, .026, .104, .026, .021, .0225, .0235): k = plate('Key', w - .0028, .0146, .0014, .0018, key_, T + .0031); k.location = (x + w / 2, y + .0006, 0); x += w
    # ---- lid: stands on the hinge at the back edge
    hinge = bpy.data.objects.new('Hinge', None); bpy.context.scene.collection.objects.link(hinge); hinge.location = (0, D / 2 - .004, T + .002); hinge.rotation_euler = (math.pi / 2 - TILT, 0, 0); LH = SH + .022
    lid = plate('Lid', W, LH, .0052, .011, metal, -.0052); lid.parent = hinge; lid.location = (0, LH / 2 + .004, 0); f = plate('Bezel', W - .003, LH - .003, .0006, .0100, glass, 0.); f.parent = hinge; f.location = (0, LH / 2 + .004, 0)
    m = bpy.data.materials.new('Screen'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); im, em, o_ = nt.nodes.new('ShaderNodeTexImage'), nt.nodes.new('ShaderNodeEmission'), nt.nodes.new('ShaderNodeOutputMaterial'); gl, mx, fr = nt.nodes.new('ShaderNodeBsdfGlossy'), nt.nodes.new('ShaderNodeAddShader'), nt.nodes.new('ShaderNodeEmission')
    nt.links.new(im.outputs[0], em.inputs[0]); em.inputs[1].default_value = 1.; gl.inputs[0].default_value = (.018, .018, .02, 1); gl.inputs['Roughness'].default_value = .06; nt.links.new(em.outputs[0], mx.inputs[0]); nt.links.new(gl.outputs[0], mx.inputs[1]); nt.links.new(mx.outputs[0], o_.inputs[0]); im.interpolation = 'Cubic'
    s = obj('Screen', [(-SW / 2, 0, 0), (SW / 2, 0, 0), (SW / 2, SH, 0), (-SW / 2, SH, 0)], [(0, 1, 2, 3)], m); uv = s.data.uv_layers.new(name='UV'); [setattr(uv.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; s.parent = hinge; s.location = (0, .0155, .0009)
    # ---- the desk: dark lacquered wood
    dm = bpy.data.materials.new('Desk'); dm.use_nodes = True; nt = dm.node_tree; b = nt.nodes['Principled BSDF']; n = nt.nodes.new; tc, mp, a, r, a2, mr = n('ShaderNodeTexCoord'), n('ShaderNodeMapping'), n('ShaderNodeTexNoise'), n('ShaderNodeValToRGB'), n('ShaderNodeTexNoise'), n('ShaderNodeMapRange'); mp.inputs['Scale'].default_value = (1.2, 22, 1); a.inputs['Scale'].default_value = 5; a.inputs['Detail'].default_value = 7; r.color_ramp.elements[0].position = .32; r.color_ramp.elements[0].color = (.012, .007, .005, 1); r.color_ramp.elements[1].position = .72; r.color_ramp.elements[1].color = (.062, .034, .021, 1)
    a2.inputs['Scale'].default_value = 9; a2.inputs['Detail'].default_value = 6; mr.inputs['To Min'].default_value = .07; mr.inputs['To Max'].default_value = .20; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], a.inputs['Vector']); nt.links.new(a.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); nt.links.new(tc.outputs['Object'], a2.inputs['Vector']); nt.links.new(a2.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs['Roughness']); b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .05; b.inputs['IOR'].default_value = 1.6
    obj('Desk', [(-1.3, -.75, 0), (1.3, -.75, 0), (1.3, .55, 0), (-1.3, .55, 0)], [(0, 1, 2, 3)], dm); cube('Desk_Edge', (2.6, .03, .04), (0, .55, -.0201), dm)
    # ---- the dark room behind: out-of-focus evening lights and a wall lamp glow
    rng = np.random.default_rng(4); wall = S.mat('Room', (.030, .032, .038), .9); obj('Wall', [(-6, 4.4, -2), (6, 4.4, -2), (6, 4.4, 4), (-6, 4.4, 4)], [(0, 1, 2, 3)], wall)
    for i in range(90):
        c = [(1., .55, .22), (1., .72, .45), (.45, .65, 1.), (1., .30, .12), (1., .86, .70)][rng.integers(5)]; u = float(rng.random()) ** 2.2; r_ = float(rng.uniform(.010, .026)); d_ = float(rng.uniform(2.6, 4.2)); m_ = emit(f'Far_{i}', c, float(rng.uniform(.5, 2.4)) * (1 - .6 * u)); q = np.linspace(0, 2 * np.pi, 25)[:-1]
        o = obj('Far', [(r_ * math.cos(a_), 0, r_ * math.sin(a_)) for a_ in q], [tuple(range(24))], m_); o.location = (float(rng.uniform(-1.3, 1.3)), d_, -.16 * d_ + .50 + 1.25 * u)
    _, car, _ = load_car(); r, _ = put_car(car, 5, (.040, -.192, 0), math.radians(-152), .9, .2, 'Model'); r.scale = (1 / 43,) * 3
    area('Lamp', (-1.5, 1.2, 1.5), (0, .1, 0), (.5, .5), 17, (1., .66, .38)); area('Front', (-.55, -.55, .55), (.0, -.2, 0), (.35, .35), 1.5, (1., .82, .66)); area('Cool', (1.4, -.4, 1.3), (0, 0, 0), (.9, .3), 12, (.62, .76, 1.)); area('Back', (.6, 1.6, .9), (0, .1, .1), (.9, .12), 11, (1., .80, .62))
    # ---- held by hand: slow drift, tiny shake, a lean towards the screen for the close details
    t = np.arange(-1, N + 1) / FPS; w = lambda *p: sum(a_ * np.sin(2 * np.pi * f_ * t + q_) for a_, f_, q_ in p); near = ease(12.0, 13.2, t) * (1 - ease(17.2, 18.6, t)) * .6 + ease(35.6, 37.4, t) * .9 + (1 - ease(.0, 2.4, t)) * .5
    d = .775 - .062 * near; px = w((.0062, .11, .4), (.0022, .37, 2.), (.0007, 1.3, 1.)) - .012 * np.sin(2 * np.pi * t / 21); pz = w((.0046, .13, 1.2), (.0018, .41, .3), (.0006, 1.6, 2.)); az = np.radians(2.2 * np.sin(2 * np.pi * t / 26 + .8)); el = np.radians(13.0 + 1.3 * np.sin(2 * np.pi * t / 17)); mid = np.array([0, .160, .112 - .030])
    P = np.stack([mid[0] + d * np.cos(el) * np.sin(az) + px, mid[1] - d * np.cos(el) * np.cos(az), mid[2] + .030 + d * np.sin(el) + pz], -1); Q = np.stack([px * .55 + w((.0010, .5, .1)), np.full(len(t), mid[1]), mid[2] + pz * .5 + w((.0009, .6, 1.4))], -1); screen = np.array([0, .150, .112]); cam = camera(np.arange(-1, N + 1), P, Q, 39.5, np.linalg.norm(screen - P, axis=1), 5.6, np.radians(w((.35, .09, 0), (.12, .33, 1.))))
    cam.data.sensor_fit = 'VERTICAL'; cam.data.sensor_height = 36.; cam.data.clip_start = .01
    engine(int(os.environ.get('SPP', 28)), 1080, 1920, 0, 'None', 0.); sc = bpy.context.scene; sc.view_settings.view_transform = 'Standard'; sc.cycles.max_bounces = 5; sc.render.image_settings.file_format = 'PNG'; return im


def shoot_page(im, frames):
    import time; sc = bpy.context.scene; d = os.path.join(HERE, 'frames', os.environ.get('OUT', 'desk')); os.makedirs(d, exist_ok=True); t0 = time.time(); n = 0
    if os.environ.get('CPU'): sc.cycles.device = 'CPU'
    for f in frames:
        p = os.path.join(d, f'{f:04d}.png')
        if os.path.exists(p): continue
        q = next((q for q in (os.path.join(PAGE, f'{f:04d}.{e}') for e in ('jpg', 'png')) if os.path.exists(q)), None)
        if not q: print('NO PAGE PICTURE', f, flush=True); break
        old = im.image; im.image = bpy.data.images.load(q); im.image.colorspace_settings.name = 'sRGB'; old and bpy.data.images.remove(old); sc.frame_set(f); sc.render.filepath = p; bpy.ops.render.render(write_still=True); alive(p); n += 1; print(f'FRAME {f} {(time.time() - t0) / n:.1f}s each', flush=True)
    print('DONE desk', n, f'{time.time() - t0:.0f}s', flush=True)


if __name__ == '__main__': want = [int(v) for v in ARGS[0].split(',') if v] if ARGS and ',' in ARGS[0] else list(range(*[int(v) for v in ARGS[:3]])) if ARGS else list(range(N)); shoot_page(build(), want)
