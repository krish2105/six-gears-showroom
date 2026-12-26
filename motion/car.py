"""The car for "Six gears", cut out: no room, only the car and its soft shadow.  blender -b --factory-startup -P motion/car.py -- SHOT[:f+f] [step]     PCT= SPP="""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'ad'))
from film import *
import json, re
HERE = os.path.dirname(os.path.abspath(__file__))
PAINTS = json.load(open(os.path.join(HERE, '..', 'site3d', 'build', 'paints.json')))
CUTS = dict(SPIN=60, PAINT=105, EIGHT=8, TOP=2, PARTS=120, BACK=45)
EXPO = float(os.environ.get('EXP', .35)); SIZE = dict(SPIN=(1620, 1000), PAINT=(1620, 1400), EIGHT=(1620, 1400), PARTS=(1240, 1920), BACK=(1080, 1920), TOP=(1620, 2700)); SPP = int(os.environ.get('SPP', 40))


def paint(sh, i, F=None):
    p = PAINTS[i]; v = [*p['color'], ]
    if F is None: sh['paint'] = v; sh['metal'] = float(p['metal']); return
    sh['paint'] = v; sh['metal'] = float(p['metal']); sh.keyframe_insert('["paint"]', frame=F); sh.keyframe_insert('["metal"]', frame=F)


def constant(o):
    for l in o.animation_data.action.layers:
        for st in l.strips:
            for cb in st.channelbags:
                for fc in cb.fcurves:
                    if 'paint' in fc.data_path or 'metal' in fc.data_path:
                        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT'


def light(k=1., sky=.10):
    """Long strip lights with clear edges in a dark room: bright lines run along the paint and the glass stays dark, so it reads as lacquer, not plastic."""
    world((.80, .86, .95), sky)
    for a in (('Strip_L', (-.1, -1.55, 4.3), (-.1, -.55, .6), (7.0, .62), 15., (1., .985, .96), .22), ('Strip_R', (-.1, 1.75, 4.3), (-.1, .55, .6), (7.0, .50), 13., (.96, .98, 1.), .22), ('Left', (1.2, -7.4, 2.2), (.2, 0, .62), (8.5, 1.15), 11.5, (1., .975, .94), .35), ('Right', (1.2, 7.4, 2.2), (.2, 0, .62), (8.5, 1.15), 10., (.92, .96, 1.), .35), ('Nose', (9.8, -1.2, 3.1), (1.5, 0, .62), (5.6, 1.0), 13., (.96, .98, 1.), .35), ('Tail', (-9.8, 1.0, 3.0), (-1.5, 0, .75), (5.6, 1.0), 11., (.96, .98, 1.), .35)): softbox(a[0], a[1], a[2], a[3], a[4] * k, a[5], a[6])


def catcher():
    m = S.mat('Catch', (.5, .5, .5), .9); s = 30.; o = obj('Floor', [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)], m); o.is_shadow_catcher = True; return o


def stand(n, i=4, cabin=False, lamps=0., tail=0., floor=True, new=True):
    clean(); M, car, piv = the_car(new, cabin); root, sh = put_car(car, RED, lamps=lamps, tail=tail); paint(sh, i); floor and catcher(); light(); bpy.context.scene.render.film_transparent = True; return car, root, sh, piv


def turn(root, F, a): key(root, 'rotation_euler', F, np.radians(a), 2)
def eyeat(F, d, up, tz, lens, look=0.): camera(F, np.array([d * math.cos(math.radians(up)), 0, tz + d * math.sin(math.radians(up))]), np.array([look, 0, tz]), lens); bpy.context.scene.camera.data.dof.use_dof = False


def SPIN(n):                                                                    # whips round once and stops with its nose at us
    F, t = frames(n); car, root, sh, piv = stand(n); k = t * FPS / n; q = np.clip(t / 1.5, 0, 1); a = -26 - 300 * (1 - q) ** 3.2 + 10 * (np.clip(t - 1.2, 0, None) / .8) ** 2 * .5; turn(root, F, a)
    key(sh, '["lamps"]', F, np.where(t < 1., 0., np.where(t < 1.07, .8, np.where(t < 1.13, .1, 1.1)))); eyeat(F, 8.6, 15, .66, 63); return EXPO


def PAINT(n):                                                                   # one paint for every beat, the turn never stops
    F, t = frames(n); car, root, sh, piv = stand(n); turn(root, F, 40 - 95 * t * FPS / n)
    for b, i in enumerate((4, 5, 0, 6, 2, 1, 3)): paint(sh, i, -1 if b == 0 else b * 15)
    constant(sh); eyeat(F, 9.6, 30, .60, 69); return EXPO


def EIGHT(n):                                                                   # the last pose, once in every paint
    F, t = frames(n); car, root, sh, piv = stand(n); turn(root, F, np.full(len(F), -55.))
    for i in range(8): paint(sh, i, -1 if i == 0 else i)
    constant(sh); eyeat(F, 9.6, 30, .60, 69); return EXPO


def TOP(n):                                                                     # straight from above, nose up; 0 white, 1 red
    F, t = frames(n); car, root, sh, piv = stand(n, 0, new=False); paint(sh, 0, -1); paint(sh, 4, 1); constant(sh); turn(root, F, np.full(len(F), 90.)); sc = bpy.context.scene
    c = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(c); sc.camera = c; c.location = (0, 0, 20); c.data.type = 'ORTHO'; c.data.ortho_scale = 5.12; return EXPO


FLY = [  # which parts, how far they fly (x forward, y outward, z up, in metres), when they start (0 to 1)
    ('wheel', r'^(Steer|Spin)_', (0, .95, 0), .00),
    ('nose', r'^(Bumper|Backing_Bumper|Face_(?!Tail|Rear|Wheel)|Grille|Badge(?!_Rear)|Lamp_(?!Back_)|Light_Guide|Guide_|Plate$|Plate\.|Plate_Text_Plate|Fog|Lens|Projector|Intake)', (1.05, 0, -.02), .05),
    ('tail', r'^(Rear_Bumper|Face_(Tail|Rear)|Tail|Rear_(Plate|Lamp|Reflector|Diffuser|Badge)|Plate_Text_Rear|Badge_Rear|Reflector)', (-1.15, 0, .10), .08),
    ('bonnet', r'^(Bonnet|Backing_Bonnet)', (.55, 0, 1.45), .10),
    ('boot', r'^(Boot_(Lid|Handle|Lamp)|High_Brake)', (-.75, 0, 1.25), .12),
    ('door', r'^(Front_Door|Rear_Door|Card_|Handle_|Glass_Front|Glass_Rear$|Glass_Rear\.|Mirror_(Band|Cap|Glass|Lamp|Low|Rim|End|Foot)|Door_)', (0, 1.05, .12), .06),
    ('shell', r'^(Body_Side|Roof|Pillar|Jamb|Lip_|Headliner|Glass|Sun|Aerial|Windscreen|Rear_Window|Screen_|Wiper|Grab|Backing_Wing|Wing|Fuel_Flap|Boot_(Hinge|Roof|Sill)|Mirror_|Seal|Parcel|Arch|Frame|Trim)', (0, 0, 2.35), .16),
    ('dash', r'^(Dash|Centre_Vent|Cluster|Steering|Column|Hood_Under|Glove|Side_Vent|Vent|Display|Light_(Switch|Dimmer)|Stalk|Wheel_Rim|Pedal|Screen)', (.25, 0, 1.30), .20),
    ('seat', r'^(Seat|Front_Seat|Rear_Seat|Headrest|Armrest|Belt|Buckle|Front_Belts|Child|Console|Cup|Handbrake|Lever|Tunnel)', (0, 0, .72), .24),
]


def halves(o, car):
    """A part that lies on both sides of the car becomes two."""
    me = o.data; V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3) @ np.array(o.matrix_world.to_3x3()).T + np.array(o.matrix_world.translation); out = []
    for sg in (1, -1):
        q = o.copy(); q.data = me.copy(); import bmesh; b = bmesh.new(); b.from_mesh(q.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[v for v in b.verts if V[v.index, 1] * sg <= 0], context='VERTS'); b.to_mesh(q.data); b.free(); car.objects.link(q); out.append((q, sg))
    bpy.data.objects.remove(o); return out


def PARTS(n):
    F, t = frames(n); car, root, sh, piv = stand(n, 6, True); k = t * FPS / n
    with bpy.data.libraries.load(os.path.join(HERE, '..', 'renders', 'cache', 'bay.blend')) as (src, dst): dst.objects = [q for q in src.objects if not q.startswith(('Wiper', 'Bonnet', 'Boot'))]
    for o in dst.objects:
        for s in o.material_slots:
            m = bpy.data.materials.get(s.material.name.split('.')[0]) if s.material else None
            if m: s.material = m
        car.objects.link(o)
    for o in [o for o in car.objects if o.name.startswith(('Bay_Floor',))]: bpy.data.objects.remove(o)
    count = sum(o.type == 'MESH' for o in car.objects); print('COUNT', count); left = []
    b = t / .5                                                                  # beats: 0 to 1 whole, 1 to 3 out, 6 to 7.4 back
    for o in list(car.objects):
        if o.parent and o.parent.name.startswith(('Steer_', 'Spin_')): continue
        name = o.name; hit = next((g for g in FLY if re.match(g[1], name)), None)
        if hit is None: left.append(name); continue
        g, _, d, at = hit; todo = [(o, 0)]
        if g == 'door' and o.type == 'MESH': todo = halves(o, car)
        if g == 'wheel': todo = [(o, 1 if o.location.y > 0 else -1)] if o.name.startswith('Steer_') else []
        for q, sg in todo:
            a = 1 - np.exp(-3.6 * np.clip(b - 1 - at * 2.2, 0, None)) * np.cos(2.1 * np.clip(b - 1 - at * 2.2, 0, None)); z = np.clip((b - 6 - (.26 - at) * 1.6) / .95, 0, 1); a = a * (1 - z ** 3 * (z * (6 * z - 15) + 10)); base = np.array(q.location)
            for i, v in enumerate((d[0], d[1] * sg, d[2])):
                if v: key(q, 'location', F, base[i] + v * a, i)
    print('STAY', sorted({re.sub(r'[\d_.]+$', '', x) for x in left})); turn(root, F, -24 - 30 * k); eyeat(F, 15.5, 23, 1.50, 57); return EXPO


def BACK(n):                                                                    # it reverses until its tail fills the picture
    F, t = frames(n); car, root, sh, piv = stand(n, 4, tail=1.1); k = np.clip(t * FPS / n, 0, 1); turn(root, F, 180 + 14 * (1 - k) ** 2); key(root, 'location', F, -1.2 + 6.7 * k ** 2.2, 0); eyeat(F, 9.2, 5, .80, 50); return EXPO


if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:]; step = int(A[1]) if len(A) > 1 else 1
    for name in A[0].split(','):
        one = name.split(':'); name = one[0]; n = CUTS[name]; ex = globals()[name](n); [linear() if name not in ('PAINT', 'EIGHT', 'TOP') else None]; sc = setup(SPP, 0. if name in ('EIGHT', 'TOP') else .5, exposure=ex or 0.); sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; sc.render.resolution_percentage = int(os.environ.get('PCT', 100))
        sc.render.resolution_x, sc.render.resolution_y = SIZE[name]
        shoot(os.path.join(HERE, os.environ.get('INTO', 'frames'), name), [int(v) for v in one[1].split('+')] if len(one) > 1 else range(0, n, step))
