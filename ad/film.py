"""Every shot of the film.  blender -b -P film.py -- NAME[,NAME] [step]     PCT= size in percent, SPP= rays, OUT= folder under ad/frames"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moving import *
import lane as bend
RED = 4; SPP = int(os.environ.get('SPP', 48)); CUTS = dict(S1=(0, 75), S2=(75, 45), S3=(120, 45), S4=(165, 30), S5=(195, 45), S6=(240, 60), D1=(300, 60), D2=(360, 45), M1=(405, 45), M2=(450, 60), M3=(510, 45), M4=(555, 60), M5=(615, 30), P1=(645, 45), H=(690, 105), E=(795, 105))
NIGHT, DAY = (.60, .72, 1.12), (1.10, .98, .86)


def linear():
    for a in bpy.data.actions:
        for l in a.layers:
            for st in l.strips:
                for cb in st.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation = 'LINEAR'


def frames(n): f = np.arange(-1, n + 2); return f, f / FPS
def mixp(a, b, k): return np.array(a, float) + (np.array(b, float) - np.array(a, float)) * np.asarray(k)[:, None]
def drift(t, a=0., b=1.): return ease(a - .4 * (b - a), b + .4 * (b - a), t)       # already moving when the shot starts, still moving when it ends


# ------------------------------------------------------------------ dark studio
def studio(n, cabin=False, lamps=0., tail=0., floor=True):
    clean(); M, car, piv = the_car(True, cabin); world((.0012, .0014, .0018)); floor and dark_floor(); root, sh = put_car(car, RED, lamps=lamps, tail=tail); return root, sh, piv


def move(o, F, P): key(o, 'location', F, P[:, 0], 0); key(o, 'location', F, P[:, 1], 1); key(o, 'location', F, P[:, 2], 2)
def dim(o, F, v): s = power(o); [(setattr(s, 'default_value', float(x)), s.keyframe_insert('default_value', frame=int(f))) for f, x in zip(F, np.broadcast_to(v, (len(F),)))]


def S1(n):
    F, t = frames(n); studio(n); T = n / FPS; k = t / T
    a = softbox('Sweep', (0, -.1, 2.9), (0, -.1, 0), (1.5, 3.4), 1, (1, .97, .92), .9); move(a, F, mixp((-1.6, -.2, 2.7), (4.6, -.2, 2.3), ease(-.1, 1.15, k))); dim(a, F, 7. * ease(.05, .4, k))
    b = softbox('Edge', (-2.5, 5.2, 2.4), (.5, 0, .9), (6, 1.0), 1, (.80, .88, 1.), .8); dim(b, F, 3.2 * ease(.0, .55, k)); c = softbox('Side', (2.4, -6.5, 1.5), (1.6, 0, .8), (5, .5), 1, (.9, .95, 1.), .8); dim(c, F, 2.0 * ease(.35, 1., k))
    camera(F, mixp((3.25, -1.75, 1.34), (3.05, -1.45, 1.24), k), mixp((1.40, -.30, .96), (1.55, -.38, .90), k), 66, np.full(len(F), 1.95), 3.2)


def S2(n):
    F, t = frames(n); root, sh, piv = studio(n); k = t * FPS / n; q = t * 24
    on = np.where(q < 7, 0., np.where(q < 9, .55, np.where(q < 12, .08, np.clip((q - 11) / 6., 0, 1)))); key(sh, '["lamps"]', F, on * 1.15)
    a = softbox('Top', (1.8, -.4, 3.0), (1.8, -.4, 0), (3.0, 2.2), 1.05, (1., .95, .92), .9); b = softbox('Side', (4.6, -5.0, 1.7), (2., -.5, .7), (3.6, .35), 1.5, (.9, .95, 1.), .8)
    camera(F, mixp((3.70, -1.78, .86), (3.52, -1.74, .84), k), mixp((2.00, -.64, .725), (2.02, -.63, .72), k), 105, np.linspace(1.98, 1.84, len(F)), 3.4)


def soft_edges(r=.03):
    """Reads the paint's surface a little wider than one point, so the fine steps of the model along the shoulder line do not show as a comb in the light."""
    nt = bpy.data.materials['Paint'].node_tree; b = nt.nodes['Principled BSDF']; bv = nt.nodes.new('ShaderNodeBevel'); bv.samples = 12; N = Net(nt); p = N.node('SeparateXYZ'); N.put(p.inputs[0], N.node('TexCoord').outputs['Object']); x, z = p.outputs[0], p.outputs[2]
    only = N.math('MULTIPLY', N.math('MULTIPLY', N.range(x, -2.50, -2.42, 0., 1.), N.range(x, -1.82, -1.74, 1., 0.)), N.range(N.math('ABSOLUTE', N.math('SUBTRACT', z, N.math('MULTIPLY_ADD', x, -.055, .904))), .010, .018, 1., 0.)); N.put(bv.inputs['Radius'], N.math('MULTIPLY', only, r))          # the rear door's shoulder only: door gaps stay thin
    for s in ('Normal', 'Coat Normal'):
        i = b.inputs[s]; n = i.links[0].from_node if i.is_linked else None
        while n is not None and n.inputs.get('Normal') is not None and n.inputs['Normal'].is_linked: n = n.inputs['Normal'].links[0].from_node
        nt.links.new(bv.outputs[0], n.inputs['Normal'] if n is not None and n.inputs.get('Normal') is not None else i); print('PAINT', s, n and n.name)


def S3(n):
    F, t = frames(n); studio(n); soft_edges(float(os.environ.get('EDGE', .03))); k = t * FPS / n
    a = softbox('Run', (0, 0, 0), (-7, 4.4, -.5), (4.2, 1.1), 1, (1, .96, .90), .9); move(a, F, mixp((3.2, -4.2, 1.45), (12.5, -4.0, 1.6), k)); dim(a, F, 5.2)
    softbox('Top', (-.6, .2, 3.3), (-.6, 0, 0), (6.5, 1.5), 2.6, (.82, .90, 1.), .8); softbox('Fill', (13., -5.5, 1.6), (0, -.8, .8), (9, .5), .45, (.8, .88, 1.), .9)
    camera(F, mixp((-3.75, -2.15, 1.06), (-3.35, -2.25, 1.02), k), mixp((.05, -.84, .85), (.15, -.84, .85), k), 62, np.linspace(3.1, 3.6, len(F)), 3.2)


def S4(n):
    F, t = frames(n); root, sh, piv = studio(n); k = t * FPS / n; key(sh, '["tail"]', F, np.where(t < .2, 0., np.clip((t * 24 - 4) / 5., 0, 1)) * .72)
    softbox('Top', (-2.4, -.2, 3.0), (-2.2, -.3, 0), (3.6, 1.6), 3.2, (.86, .92, 1.), .9); softbox('Side', (-5.5, -4.4, 1.5), (-2.2, -.4, .8), (3.4, .5), 3.2, (.9, .95, 1.), .8)
    camera(F, mixp((-4.35, -1.95, .98), (-4.20, -1.80, .96), k), mixp((-2.12, -.55, .85), (-2.12, -.53, .845), k), 90, np.linspace(2.62, 2.45, len(F)), 3.4)


def display(name, file, F=None, k=3.2):
    """One of the car's screens, lit by a picture (or a row of pictures)."""
    m = bpy.data.materials[name]; m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(os.path.join(HERE, 'screens', file)); uv = nt.nodes.new('ShaderNodeUVMap'); uv.uv_map = 'screen'; nt.links.new(uv.outputs[0], im.inputs[0]); im.extension = 'EXTEND'
    if F is not None: im.image.source = 'SEQUENCE'; im.image_user.frame_duration = 45; im.image_user.frame_start = 0; im.image_user.frame_offset = 0; im.image_user.use_auto_refresh = True
    b.inputs['Base Color'].default_value = (.004, .004, .005, 1); b.inputs['Roughness'].default_value = .12; nt.links.new(im.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = k; return b.inputs['Emission Strength']


def S5(n):
    F, t = frames(n); studio(n, cabin=True, floor=False); k = t * FPS / n; s = display('Screen_Cluster', 'wake_0001.png', F); e = ease(.02, .16, t) * 3.; [(setattr(s, 'default_value', float(v)), s.keyframe_insert('default_value', frame=int(f))) for f, v in zip(F, e)]
    s = display('Screen_Main', 'main5.png'); [(setattr(s, 'default_value', float(v)), s.keyframe_insert('default_value', frame=int(f))) for f, v in zip(F, ease(.7, .95, t) * 2.)]
    area('Moon', (1.6, .4, 2.0), (.3, -.3, .9), (1.6, 1.0), 10, (.70, .82, 1.)); area('Lap', (-.5, -.1, 1.28), (.45, -.35, .8), (.5, .3), .5, (1., .85, .7))
    camera(F, mixp((-.30, -.385, .985), (-.20, -.375, .980), k), mixp((.62, -.365, .922), (.62, -.365, .922), k), 45, np.linspace(.92, .82, len(F)), 3.2)


def fronts(n, F, t, up):
    softbox('Top', (-.3, 0, 3.7), (-.3, 0, 0), (6, 2.3), 1, (.86, .92, 1.), .9), softbox('L', (-1.5, 4.6, 2.0), (.5, 0, .8), (6, .7), 1, (1, .80, .60), .8), softbox('R', (-1.5, -4.6, 2.0), (.5, 0, .8), (6, .7), 1, (.80, .90, 1.), .8), softbox('Low', (6.5, 0, 3.4), (1.6, 0, .7), (3.2, .5), 1, (.9, .95, 1.), .9), softbox('Face', (8.5, 0, .10), (1.9, 0, .5), (5.0, .35), 1, (1., .93, .90), .9)
    for nme, v in (('Top', 5.5), ('L', 16.), ('R', 16.), ('Low', 13.), ('Face', 2.4)): dim(bpy.data.objects[nme], F, v * up)


def S6(n):
    F, t = frames(n); root, sh, piv = studio(n, lamps=1.); k = t * FPS / n; key(sh, '["lamps"]', F, .55 + .75 * ease(.2, .5, t)); fronts(n, F, t, .15 + .85 * ease(.0, 1.4, t))
    camera(F, mixp((7.9, .0, .50), (6.7, .0, .54), drift(k)), mixp((1.2, 0, .93), (1.2, 0, .90), k), 58, np.linspace(5.8, 4.6, len(F)), 3.2)


def E(n):
    F, t = frames(n); root, sh, piv = studio(n, lamps=1.); k = t * FPS / n; off = 1 - ease(2.85, 3.05, t); key(sh, '["lamps"]', F, 1.1 * off); fronts(n, F, t, .9 * (1 - ease(2.7, 3.4, t)))
    camera(F, mixp((9.6, 0, .62), (10.0, 0, .64), k), mixp((1.2, 0, .46), (1.2, 0, .48), k), 58, np.linspace(7.4, 7.8, len(F)), 4.)


# ------------------------------------------------------------------ before the sun: the mountain bend
def ride(root, sh, piv, F, t, at, yaw):
    for i in range(3): key(root, 'location', F, at[:, i], i)
    key(root, 'rotation_euler', F, np.unwrap(yaw), 2); root.rotation_euler[0] = root.rotation_euler[1] = 0; b = wobble(t, .0022, 11); key(sh, 'rotation_euler', F, b[:, 0], 0); key(sh, 'rotation_euler', F, b[:, 1], 1); key(sh, 'location', F, b[:, 2] * 2. - LOW, 2)
    for k in piv: key(piv[k][1], 'rotation_euler', F, t * 12., 1)


def on_bend(n, s0, s1):
    F, t = frames(n); clean(); M, car, piv = the_car(True); photo_ground(BEND); root, sh = put_car(car, RED, lamps=2.6, tail=1.25); lamps_on(root, 1.1, .6); L, T = bend.lane(); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; q = np.interp(t * FPS / n, [-1, 2], [s0 - (s1 - s0), s1 + (s1 - s0)])
    at = np.stack([np.interp(q, s, L[:, 0]), np.interp(q, s, L[:, 1]), 0 * q], -1); a, b = [np.stack([np.interp(q + d, s, L[:, 0]), np.interp(q + d, s, L[:, 1])], -1) for d in (-1.3, 1.3)]; yaw = np.arctan2(*(b - a).T[::-1]); ride(root, sh, piv, F, t, at, yaw); return F, t, at, yaw


def follow(at, ahead, lag, F):                                                 # the camera operator is always a touch late
    P = at + ahead; k = np.exp(-np.arange(0, 12) / max(lag, 1e-3)); k /= k.sum(); E_ = np.concatenate([P[:1] + (P[:1] - P[1:2]) * np.arange(11, 0, -1)[:, None], P]); return np.stack([np.convolve(E_[:, i], k, 'valid') for i in range(3)], -1)


def fixed(p, P, F, tint, k=1., sat=1.): e = place(p, k, tint, None, sat); eye(e, F[:1], np.array([P], float)); [e.inputs[i].driver_remove('default_value') for i in range(0)]; return e


def D1(n):
    F, t, at, yaw = on_bend(n, 17., 43.); P = np.array([0, 0, 1.0]); T = follow(at, np.array([0, 0, 1.15]), 1., F); w = wobble(t, .02, 3); camera(F, P, T + w, np.interp(t, [0, n / FPS], [44, 30]), np.maximum(np.linalg.norm(at - P, axis=1) - 1.9, 1.2), 2.8); fixed(BEND, P, F, NIGHT, 1., .85); return -1.65


def D2(n):
    F, t, at, yaw = on_bend(n, 47.5, 63.); P = np.array([0, 0, 1.15]); T = follow(at, np.array([0, 0, 1.25]), 1., F); w = wobble(t, .02, 4); camera(F, P, T + w, 40, np.linalg.norm(at - P, axis=1) - 1.6, 2.8); fixed(BEND, P, F, NIGHT, 1., .85); return -1.65


# ------------------------------------------------------------------ first sun: the open road
def open_road(n, speed=19., cabin=False, lamps=1.):
    F, t = frames(n); clean(); M, car, piv = the_car(True, cabin); endless(); along(-70, 170, plants(), 3.6); root, sh = put_car(car, RED, lamps=lamps, tail=.9); under(root); x = speed * t; ride(root, sh, piv, F, t, np.stack([x, 0 * x + 1.05, 0 * x], -1), 0 * x); return F, t, x, root


def rig(F, t, x, P, T, lens, focus, f, shake=.012, seed=1, C=1.5, sat=.9, tint=DAY, turn=None):
    """A camera car keeping pace: places are given from the middle of our car."""
    off = np.array([0, 1.05, 0]); go = np.stack([x, 0 * x, 0 * x], -1); w = wobble(t, shake, seed); c = camera(F, P + off + go + w * .5, T + off + go + w, lens, focus, f); eye(place(ROAD, 1., tint, turn, sat), F, P + off + w * .5 - np.array([C, 0, 0])); return c


def M1(n):
    F, t, x, r = open_road(n); k = drift(t * FPS / n); P = mixp((2.95, -2.25, .30), (2.55, -2.35, .34), k); rig(F, t, x, P, mixp((1.0, -.75, .56), (.7, -.75, .60), k), 28, np.linalg.norm(P - np.array([1.4, -.9, .35]), axis=1), 2.8, .02, 5, turn=36.); return -.25


def M2(n):
    F, t, x, r = open_road(n); k = drift(t * FPS / n); P = mixp((7.4, -3.3, .62), (6.3, -2.3, .48), k); rig(F, t, x, P, mixp((.9, -.05, .98), (1.0, -.05, .92), k), 40, np.linalg.norm(P - np.array([2.1, -.5, .7]), axis=1), 2.6, .016, 6); return -.25


def M3(n):
    F, t, x, r = open_road(n, cabin=True); k = t * FPS / n; display('Screen_Cluster', 'cluster.png', None, 2.2); display('Screen_Main', 'main.png', None, 1.6); display('Screen_Climate', 'climate.png', None, 1.6); l = area('Fill', (-.2, .25, 1.30), (.5, -.2, .9), (.7, .4), 1.5, (1., .90, .78)); l.parent = r
    P = mixp((-.22, .20, 1.14), (-.17, .16, 1.13), k); rig(F, t, x, P, mixp((1.0, -.47, .955), (1.0, -.50, .955), k), 22, np.full(len(F), .85), 4., .006, 7); return .35


def M4(n):
    F, t, x, r = open_road(n); k = drift(t * FPS / n); P = mixp((-5.8, 2.9, .55), (-5.0, 2.2, .70), k); rig(F, t, x, P, mixp((.3, -1.0, 1.02), (.2, -1.2, 1.0), k), 28, np.linalg.norm(P - np.array([-2., .5, .8]), axis=1), 2.8, .018, 8); return -.75


def M5(n):
    F, t, x, r = open_road(n, 22.); k = t * FPS / n; P = mixp((-.7, 7.6, .75), (.9, 7.6, .75), k); rig(F, t, x, P, mixp((-.26, 0, 1.0), (.26, 0, 1.0), k), 27, np.full(len(F), 6.7), 2.8, .02, 9); return -.1


def on_road(n, near, far):
    clean(); M, car, piv = the_car(True); photo_ground(ROAD, None, near, far); root, sh = put_car(car, RED, lamps=1.2, tail=.9); F, t = frames(n); return F, t, root, sh, piv


def P1(n):
    F, t, root, sh, piv = on_road(n, 16., 30.); x = np.interp(t * FPS / n, [-1, 2], [27 + 34, 27 - 68]); at = np.stack([x, 0 * x - 1.7, 0 * x], -1); ride(root, sh, piv, F, t, at, 0 * x + math.pi); P = np.array([0, .9, .62]); T = follow(at, np.array([0, 0, .95]), 1.25, F); camera(F, P, T + wobble(t, .02, 12), 38, np.maximum(np.linalg.norm(at - P, axis=1) - 1.8, 1.2), 2.8); fixed(ROAD, P, F, DAY, 1., .9); return -.35


def H(n):
    F, t, root, sh, piv = on_road(n, 8.5, 15.); k = t * FPS / n; root.location = (4.9, -4.6, 0); root.rotation_euler = (0, 0, math.radians(118)); [setattr(piv[q][0], 'rotation_euler', (0, 0, math.radians(16))) for q in ('FR', 'FL')]
    P = mixp((-.55, .10, .46), (.25, -.35, .52), drift(k)); camera(F, P, mixp((5.07, -4.52, 1.36), (5.17, -4.67, 1.30), k), 33, np.linalg.norm(P - np.array([3.9, -3.0, .7]), axis=1), 2.4); eye(place(ROAD, 1., DAY, None, .9), F, P); return -.5


if __name__ == '__main__':
    A = sys.argv[sys.argv.index('--') + 1:]; step = int(A[1]) if len(A) > 1 else 1; out = os.environ.get('OUT', 'full')
    for name in A[0].split(','):
        one = name.split(':'); name = one[0]; start, n = CUTS[name]; ex = globals()[name](n) or 0.; linear(); sc = setup(SPP, .5, exposure=ex); bloom(.38, .08 if name[0] in 'SED' else .04); sc.render.resolution_percentage = int(os.environ.get('PCT', 100))
        shoot(os.path.join(HERE, 'frames', out, name), [int(v) for v in one[1].split('+')] if len(one) > 1 else range(0, n, step))
