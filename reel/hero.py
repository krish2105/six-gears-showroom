"""0 to 8 s: six gears, six colours. blender -b -P hero.py -- [first last step]   (frame = gear * LEN + n)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
LEN = 40; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
YAW = math.radians(-24); DIR = np.array([math.cos(YAW), math.sin(YAW), 0]); MID = np.array([.15, -.35, 0]); D0 = 15.


def path(t):
    """How far the car still has to go, t seconds after its gear is chosen: hard braking, then still."""
    u = np.clip((np.asarray(t, float) + .10) / .86, 0, 1); return -D0 * (1 - u) ** 2.6


def leave(t): return 11. * np.clip(np.asarray(t, float) / .55, 0, 1.6) ** 2.1


def ribbed_wall(m):
    """Upright half-round slats on a gentle curve behind the letters."""
    n, R, V, F = 230, 26., [], []; k = 7
    for i in range(n):
        a = (i / (n - 1) - .5) * 1.25; c = np.array([R * math.sin(a), 5.6 - R + R * math.cos(a), 0]); t = np.array([math.cos(a), -math.sin(a), 0]); nn = np.array([-math.sin(a), -math.cos(a), 0]); w = R * 1.25 / n / 2 * .92; b = len(V)
        for z in (0., 5.2): V += [c + t * w * -math.cos(math.pi * j / (k - 1)) + nn * w * .85 * math.sin(math.pi * j / (k - 1)) + [0, 0, z] for j in range(k)]
        F += [(b + j, b + j + 1, b + k + j + 1, b + k + j) for j in range(k - 1)]
    o = obj('Slats', V, F, m, True); obj('Wall_Back', [(-22, 5.75, 0), (22, 5.75, 0), (22, 5.75, 6), (-22, 5.75, 6)], [(0, 1, 2, 3)], m); return o


def two_colour(name, rough, metal=0.):
    """A surface that wipes from one colour to the next behind the car's nose."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; n = nt.nodes.new; g, sp, mx = n('ShaderNodeNewGeometry'), n('ShaderNodeSeparateXYZ'), n('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(g.outputs['Position'], sp.inputs[0])
    fr = n('ShaderNodeValue'); fr.name = 'Front'; s = math_(nt, 'MULTIPLY_ADD', sp.outputs['X'], -1.6, None); e = s.node; nt.links.new(math_(nt, 'MULTIPLY', fr.outputs[0], 1.6), e.inputs[2]); e.use_clamp = True; nt.links.new(s, mx.inputs['Factor']); nt.links.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; m['mix'] = mx.name; return m


def build(g):
    clean(); M, car, piv = load_car(); fr = np.arange(-1, LEN + 2); t = fr / FPS; world(); f0 = g * LEN; F = fr + f0; old = GEARS[g - 1] if g else None
    mirror_floor(40, (.16, .165, .175), .045); wall = two_colour('Wall', .62); ribbed_wall(wall); let = two_colour('Letters', .34)
    a, b = path(t), leave(t); root, shape = put_car(car, g, yaw=YAW)
    pitch = .020 * np.exp(-((t - .74) / .13) ** 2) - .007 * np.exp(-((t - .98) / .10) ** 2)
    for i, f in enumerate(F): root.location = MID + DIR * a[i]; root.keyframe_insert('location', frame=int(f)); shape.rotation_euler = (0, pitch[i], 0); shape.keyframe_insert('rotation_euler', frame=int(f))
    on = np.where(t > .86, np.clip((t - .86) / .10, 0, 1) * np.where((t > .93) & (t < 1.0), .35, 1.), 0.); on = np.maximum(on, .0); key(shape, '["lamps"]', F, on); key(shape, '["tail"]', F, ease(.05, .2, t) * (1 - ease(.9, 1.2, t)) + .15)
    if g:
        r2, s2 = put_car(car, g - 1, yaw=YAW, lamps=1., tail=.2, name='Before')
        for i, f in enumerate(F): r2.location = MID + DIR * b[i]; r2.keyframe_insert('location', frame=int(f))
    for k in piv: st, sp = piv[k]; key(sp, 'rotation_euler', F, (a / R_TYRE) % (2 * math.pi) if False else a / R_TYRE, 1)
    for k in ('FR', 'FL'): piv[k][0].rotation_euler[2] = math.radians(-7)
    # ---- the room's colour follows the car in
    front = -11 + 25 * ease(.0, .66, t)
    for m, c1, c0 in ((wall, tuple(v * .62 for v in GEARS[g][4]), tuple(v * .62 for v in old[4]) if g else (.012, .013, .015)), (let, tuple(min(1., v * 1.25 + .04) for v in GEARS[g][4]), tuple(min(1., v * 1.25 + .04) for v in (old[4] if g else (.02, .02, .02))))):
        nt = m.node_tree; mx = nt.nodes[m['mix']]; mx.inputs['A'].default_value = (*c0, 1); mx.inputs['B'].default_value = (*c1, 1); v = nt.nodes['Front'].outputs[0]
        for i, f in enumerate(F): v.default_value = float(front[i]); v.keyframe_insert('default_value', frame=int(f))
    # ---- letters: the old word sinks, the new one rises out of the floor
    H = 3.05
    for word, up in ((GEARS[g][1], True),) + (((old[1], False),) if g else ()):
        L, w = text(word, let, H, .46, .024); y = 2.75; k_ = min(1., 10.2 / w)
        for j, (o, x) in enumerate(L):
            z = -H * 1.25 + (H * 1.25) * back(.46 + .045 * j, 1.02 + .045 * j, t, 1.1) if up else -H * 1.25 * ease(.0 + .02 * j, .26 + .02 * j, t); x0 = o.location.x * k_; o.scale = [q * k_ for q in o.scale]
            for i, f in enumerate(F): o.location = (x0 - .42, y, float(z[i])); o.keyframe_insert('location', frame=int(f))
    # ---- three streaks of light that chase the car and shrink into it
    st = emit('Streak', tuple(np.clip(np.array(GEARS[g][2]) ** .6 * 1.3 + .10, 0, 1)), 6.)
    for j, (h, y, ln) in enumerate(((.42, -.90, 6.5), (.73, -.915, 9.), (1.02, -.86, 5.2))):
        q = cube(f'Streak_{j}', (1, .012, .020), (0, 0, 0), st); q.rotation_euler = (0, 0, YAW); s = 1 - ease(.40 + .08 * j, .80 + .08 * j, t); side = np.array([-DIR[1], DIR[0], 0])
        for i, f in enumerate(F): L_ = max(1e-3, ln * s[i]); q.scale = (L_, 1, 1 if s[i] > .002 else .001); q.location = MID + DIR * (a[i] - 2.25 - L_ / 2) + side * y * .92 + np.array([0, 0, h if s[i] > .002 else -2]); q.keyframe_insert('location', frame=int(f)); q.keyframe_insert('scale', frame=int(f))
    # ---- light: a long tube overhead you can see, a wash on the wall, a low strip for the body side
    tube = cube('Tube', (9.5, .07, .07), (.2, 1.6, 3.95), emit('Tube', (1., .97, .92), 9.)); area('Over', (.1, .2, 3.9), (.1, -.1, 0), (8., 1.3), 330, (1, .975, .94)); area('Wash', (0, 3.4, 4.9), (0, 5.8, 1.6), (15, .3), 430, (1, .98, .95)); area('Side', (2.6, -6.6, 2.1), (0, 0, .6), (6.5, .5), 170, (.96, .98, 1)); area('Low', (-6.6, -4.4, .95), (0, -.7, .55), (4.6, 1.5), 210, (1, .99, .97)); area('Nose', (7.5, -3.2, 2.6), (1.8, -.6, .6), (.7, 3.), 150, (.95, .975, 1)); area('Letter', (0, -2.2, 5.2), (0, 2.8, 1.2), (9, .5), 230)
    dr = (F - F.min()) / FPS; cam = camera(F, np.stack([1.95 - .16 * t, -10.6 + .30 * t, .86 + 0 * t], -1), np.stack([.05 + 0 * t, 0 * t, 1.12 + 0 * t], -1), 42., np.full(len(F), 9.9), 5.6)
    engine(int(os.environ.get('SPP', 24)), blur=.4, look='AgX - High Contrast', exposure=0.); return F[1:-2]


if __name__ == '__main__':
    want = [int(v) for v in ARGS[0].split(',') if v] if ARGS and ',' in ARGS[0] else list(range(*[int(v) for v in ARGS[:3]])) if ARGS else list(range(6 * LEN))
    for g in sorted({f // LEN for f in want}): build(g); shoot(os.environ.get('OUT', 'hero'), [f for f in want if f // LEN == g])
