"""The new shots of "This is not an ad" (ad/hire/STORY.md).  blender -b --factory-startup -P ad/hire.py -- NAME[:f+f] [step]     PCT= SPP= OUT= AGAIN= as in film.py
DIVE, GEARS   the phone alone on nothing, its screen black; the cut puts it over a film shot and lays the live page on the screen
WIRE, CLAY, PAINT, WHERE   the same camera move around the same car, four ways; WHERE says how far along the car every point is, so the cut can wipe along it"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from film import *
import film, hand, laptop as L
from mathutils import Matrix, Euler
CUTS = dict(DIVE=75, GEARS=45, WIRE=90, CLAY=90, PAINT=90, WHERE=90)


def phone():
    """A plain phone, no maker's marks: a metal frame, black glass, three keys."""
    w, h, t = hand.BODY; root = bpy.data.objects.new('Phone', None); bpy.context.scene.collection.objects.link(root); edge, glass, seam = S.mat('Phone_Edge', (.62, .60, .58), .22, 1.), S.mat('Phone_Glass', (.002, .002, .0025), .05), S.mat('Phone_Seam', (.01, .01, .011), .4)
    def slab(name, a, b, dz, r, m, z, soft):
        q = np.linspace(0, np.pi / 2, 25); c = [(sx * (a / 2 - r) + r * math.cos(v + o), sy * (b / 2 - r) + r * math.sin(v + o)) for sx, sy, o in ((1, 1, 0), (-1, 1, np.pi / 2), (-1, -1, np.pi), (1, -1, 1.5 * np.pi)) for v in q]; n = len(c)
        o = obj(name, [(x, y, z) for x, y in c] + [(x, y, z + dz) for x, y in c], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, True); b_ = o.modifiers.new('B', 'BEVEL'); b_.width = soft; b_.segments = 5; b_.limit_method = 'ANGLE'; b_.angle_limit = math.radians(50); o.data.set_sharp_from_angle(angle=math.radians(180)); o.parent = root; return o
    slab('Phone_Body', w, h, t, .0125, edge, -t, .0021); slab('Phone_Front', w - .0024, h - .0024, .0006, .0114, glass, .0, .00028); slab('Phone_Back', w - .0024, h - .0024, .0005, .0114, glass, -t - .0004, .0002)
    for y, l, s in ((.028, .017, 1), (.030, .0095, -1), (.0165, .0095, -1)): k = slab('Phone_Key', .0011, l, .0026, .0005, edge, -t / 2 - .0013, .0003); k.location = (s * (w / 2 + .0002), y, 0)
    for s in (1, -1): k = slab('Phone_Line', .0010, .0009, t - .003, .0003, seam, -t + .0015, .0001); k.location = (s * (w / 2 - .00046), .058, 0)
    return root


def held(path, F, t):
    """The phone hangs in front of the camera that is there already."""
    root, cam = phone(), bpy.context.scene.camera; root.parent = cam; root.matrix_parent_inverse = Matrix.Identity(4)
    for f, x in zip(F, t):
        p, e = path(x); root.location = p; root.rotation_euler = e; root.keyframe_insert('location', frame=int(f)); root.keyframe_insert('rotation_euler', frame=int(f))
    cam.data.dof.use_dof = False; cam.data.lens = 60.; bpy.context.scene.render.film_transparent = True; return root


def DIVE(n):
    F, t = frames(n); clean(); P = np.array([-.55, .10, .46]); camera(F, P, np.array([5.07, -4.52, 1.36]), 60); held(hand.dive, F, t); eye(place(ROAD, 1., DAY, None, .9), F, P); return .35


def GEARS(n):
    F, t = frames(n); clean(); world((.010, .012, .016)); camera(F, np.array([0, 0, 1.]), np.array([0, 5., 1.]), 60); held(hand.gears, F, t)
    softbox('L', (-.62, .36, 1.06), (0, .43, 1.), (.50, 1.3), 7., (1., .84, .68), .8); softbox('R', (.66, .30, 1.04), (0, .43, 1.), (.55, 1.3), 9., (.80, .90, 1.), .8); softbox('Back', (.35, 1.2, 1.7), (0, .43, 1.), (1.2, .3), 16., (.86, .93, 1.), .8); softbox('Top', (0, .35, 1.75), (0, .43, 1.), (.9, .4), 5., (1., .96, .92), .8); return 0.


def walk(n):
    """Around the front corner of the car, slowly, in 3 s."""
    F, t = frames(n); k = drift(t * FPS / n); az = np.radians(-47 + 21 * k); d = 13.6 - .9 * k; P = np.stack([.15 + d * np.cos(az), d * np.sin(az), 1.32 - .28 * k], -1); camera(F, P, mixp((.13, .0, .80), (.16, .06, .77), k), 62, np.full(len(F), 11.8) - .9 * k, 5.6); return F, t


def lights(F, k=1.):
    for a in (('Top', (-.2, -.2, 3.9), (-.2, -.1, 0), (6.8, 3.2), 5.2, (.94, .96, 1.), .9), ('Side', (-7.6, -7.2, 2.0), (0, -.8, .75), (11., 1.1), 17., (1, .94, .86), .8), ('Far', (-4.8, 6.4, 6.6), (.1, 0, .9), (9, 1.8), 13., (.78, .89, 1.), .9), ('Nose', (9.8, 5.4, 2.3), (1.9, .2, .7), (4.6, 1.2), 15., (.90, .95, 1.), .85), ('Key', (13.2, -12.4, 4.6), (1.0, -.5, .6), (8., 3.2), 5.5, (1., .95, .90), .9)): softbox(a[0], a[1], a[2], a[3], a[4] * k, a[5], a[6])


def PAINT(n):
    root, sh, piv = studio(n, lamps=1.); F, t = walk(n); on = np.where(t < 2.49, 0., np.where(t < 2.55, .7, np.where(t < 2.62, .12, 1.05))); key(sh, '["lamps"]', F, on); lights(F); return 0.


def CLAY(n):
    studio(n); F, t = walk(n); lights(F, .80); m = S.mat('Clay', (.60, .575, .55), .62); keep = bpy.data.materials['Studio_Floor']
    for me in {o.data for o in bpy.data.objects if o.type == 'MESH' and not o.active_material is None and o.active_material.name not in ('Studio_Floor', 'Top', 'Side', 'Far', 'Nose', 'Key')}:
        for i in range(len(me.materials)): me.materials[i] = m
    return 0.


def WIRE(n):
    """The model with far fewer points, drawn as its edges: the real shape, light enough to see through."""
    root, sh, piv = studio(n); F, t = walk(n); done = set(); area_ = lambda o: float(np.prod(sorted(o.dimensions)[1:]))
    def line(name, col, k, size, body): m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = Net(nt); wf = N.node('Wireframe'); wf.use_pixel_size = True; wf.inputs[0].default_value = size; em, dk, tr, mx, md, o_ = [N.node(x) for x in ('Emission', 'BsdfDiffuse', 'BsdfTransparent', 'MixShader', 'MixShader', 'OutputMaterial')]; em.inputs[0].default_value = (*col, 1); em.inputs[1].default_value = k; dk.inputs[0].default_value = (.006, .008, .012, 1); md.inputs[0].default_value = body; nt.links.new(tr.outputs[0], md.inputs[1]); nt.links.new(dk.outputs[0], md.inputs[2]); nt.links.new(wf.outputs[0], mx.inputs[0]); nt.links.new(md.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], o_.inputs[0]); return m
    A, B, C = line('Line_Paint', (.62, .82, 1.), 1.5, 1.15, .93), line('Line_Part', (.42, .55, .72), .55, .9, .93), line('Line_Lamp', (1., .62, .30), 2.4, 1.1, .93); G = line('Line_Glass', (.42, .62, .9), .7, .9, .30)
    for o in list(bpy.data.collections['Car'].all_objects):
        if o.type != 'MESH' or not len(o.data.polygons): continue
        nme = o.active_material.name if o.active_material else ''; me = o.data; many = len(me.polygons)
        if o.name not in done and many > 260: want = max(160., 1500. * area_(o) ** .75); d = o.modifiers.new('Less', 'DECIMATE'); d.ratio = float(min(1., want / (2. * many)))
        for s in o.material_slots: s.link = 'OBJECT'; s.material = A if nme.startswith('Paint') else G if 'Glass' in nme else C if 'Lamp' in o.name or 'Light' in o.name or 'Projector' in o.name or 'Tail' in o.name else B
        done.add(o.name)
    print('LINES', len(done)); return 0.


def WHERE(n):
    studio(n); F, t = walk(n); m = bpy.data.materials.new('Where'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); N = Net(nt); s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('NewGeometry').outputs['Position']); em, o_ = N.node('Emission'), N.node('OutputMaterial'); N.put(em.inputs[0], (1, 1, 1, 1)); N.put(em.inputs[1], N.range(s.outputs[0], -5., 5., 0., 1.)); nt.links.new(em.outputs[0], o_.inputs[0]); bpy.context.view_layer.material_override = m; return None


if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:]; step = int(A[1]) if len(A) > 1 else 1; out = os.environ.get('OUT', 'hire')
    for name in A[0].split(','):
        one = name.split(':'); name = one[0]; n = CUTS[name]; ex = globals()[name](n); linear(); sc = setup(SPP, .5, exposure=ex or 0.); sc.render.resolution_percentage = int(os.environ.get('PCT', 100))
        if name in ('DIVE', 'GEARS'): sc.render.image_settings.color_mode = 'RGBA'
        elif ex is None: sc.view_settings.view_transform = 'Raw'; sc.view_settings.look = 'None'; sc.cycles.samples = 4; sc.cycles.use_denoising = False; sc.render.use_motion_blur = False; sc.camera.data.dof.use_dof = False; sc.render.image_settings.color_mode = 'BW'; sc.render.image_settings.color_depth = '16'
        else: bloom(.38, .08 if name == 'PAINT' else 0.)
        shoot(os.path.join(HERE, 'frames', out, name), [int(v) for v in one[1].split('+')] if len(one) > 1 else range(0, n, step))
