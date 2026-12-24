"""0 to 8 s: six gears, six colours. blender -b -P hero.py -- [first last step]   (frame = gear * LEN + n)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from finish import cast
LEN = 40; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
YAW = math.radians(-24); DIR = np.array([math.cos(YAW), math.sin(YAW), 0]); MID = np.array([.15, -.35, 0]); D0 = 15.


def path(t):
    """How far the car still has to go, t seconds after its gear is chosen: hard braking, then still."""
    u = np.clip((np.asarray(t, float) + .10) / .86, 0, 1); return -D0 * (1 - u) ** 2.6


def leave(t): return 11. * np.clip(np.asarray(t, float) / .55, 0, 1.6) ** 2.1


def curved_wall(m):
    """A tall cast wall on a gentle curve: big slabs with open joints and tie holes."""
    R, n, seams = 26., 15, []; H1, H2 = 2.55, 5.6
    for i in range(n):
        for z0, z1 in ((0., H1 - .012), (H1 + .012, H2)):
            a0, a1 = (i / n - .5) * 1.25 + .0005, ((i + 1) / n - .5) * 1.25 - .0005
            V = []; k = 9
            for z in (z0, z1): V += [(R * math.sin(a), 5.6 - R + R * math.cos(a), z) for a in np.linspace(a0, a1, k)]
            o = obj('Slab', V, [(q, q + 1, k + q + 1, k + q) for q in range(k - 1)], m, True); y = o.modifiers.new('Thick', 'SOLIDIFY'); y.thickness = .06; y.offset = 1.
            for h in (z0 + .42, z1 - .42):
                for a in (a0 + .012, a1 - .012): c = np.array([R * math.sin(a), 5.6 - R + R * math.cos(a)]); hole = cube('Tie_Hole', (.045, .02, .045), (c[0], c[1] - .003, h), S.mat('Hole', (.004, .004, .004), .9), .02); hole.rotation_euler = (0, 0, -a)
    obj('Wall_Back', [(-22, 5.85, 0), (22, 5.85, 0), (22, 5.85, 6), (-22, 5.85, 6)], [(0, 1, 2, 3)], S.mat('Hole', (.004, .004, .004), .9))


def hall_floor():
    """Polished concrete, a little damp: clear reflections in the wet patches, soft ones where it has dried."""
    from finish import Net
    m = bpy.data.materials.new('Hall_Floor'); m.use_nodes = True; N = Net(m.node_tree); b = m.node_tree.nodes['Principled BSDF']; pos = N.node('TexCoord').outputs['Object']
    def noise(sc, det, rough=.55): t = N.node('TexNoise'); N.put(t.inputs['Vector'], pos); t.inputs['Scale'].default_value = sc; t.inputs['Detail'].default_value = det; t.inputs['Roughness'].default_value = rough; return t.outputs[0]
    big, fine, speck = noise(.42, 6), noise(5.5, 9, .65), noise(130, 3); wet = N.range(N.math('ADD', big, N.math('MULTIPLY', N.math('SUBTRACT', fine, .5), .22)), .44, .60, 0., 1.)
    c = N.mix(N.range(fine, .3, .7, 0., 1.), (.030, .030, .031, 1), (.056, .055, .054, 1)); c = N.mix(N.math('MULTIPLY', wet, .55), c, (.010, .010, .011, 1)); N.put(b.inputs['Base Color'], c); N.put(b.inputs['Roughness'], N.mix(wet, (.24, .24, .24, 1), (.10, .10, .10, 1)))
    b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat IOR'].default_value = 1.5; N.put(b.inputs['Coat Roughness'], N.math('ADD', .018, N.math('MULTIPLY', N.math('SUBTRACT', 1., wet), N.range(fine, .3, .7, .06, .15))))
    bp = N.node('Bump'); bp.inputs['Strength'].default_value = .25; bp.inputs['Distance'].default_value = .0012; N.put(bp.inputs['Height'], N.math('ADD', N.math('MULTIPLY', speck, .5), fine)); N.put(b.inputs['Normal'], bp.outputs[0]); s = 40.; return obj('Floor', [(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [(0, 1, 2, 3)], m)


def two_colour(name, rough, metal=0.):
    """A surface that wipes from one colour to the next behind the car's nose."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; n = nt.nodes.new; g, sp, mx = n('ShaderNodeNewGeometry'), n('ShaderNodeSeparateXYZ'), n('ShaderNodeMix'); mx.data_type = 'RGBA'; nt.links.new(g.outputs['Position'], sp.inputs[0])
    fr = n('ShaderNodeValue'); fr.name = 'Front'; s = math_(nt, 'MULTIPLY_ADD', sp.outputs['X'], -1.6, None); e = s.node; nt.links.new(math_(nt, 'MULTIPLY', fr.outputs[0], 1.6), e.inputs[2]); e.use_clamp = True; nt.links.new(s, mx.inputs['Factor']); nt.links.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; m['mix'] = mx.name; return m


def build(g):
    clean(); M, car, piv = load_car(); fr = np.arange(-1, LEN + 2); t = fr / FPS; world(); f0 = g * LEN; F = fr + f0; old = GEARS[g - 1] if g else None
    hall_floor(); wall = cast(two_colour('Wall', .72)); curved_wall(wall); let = cast(two_colour('Letters', .34, .92))
    a, b = path(t), leave(t); root, shape = put_car(car, g, yaw=YAW)
    pitch = .020 * np.exp(-((t - .74) / .13) ** 2) - .007 * np.exp(-((t - .98) / .10) ** 2)
    for i, f in enumerate(F): root.location = MID + DIR * a[i]; root.keyframe_insert('location', frame=int(f)); shape.rotation_euler = (0, pitch[i], 0); shape.keyframe_insert('rotation_euler', frame=int(f))
    on = np.where(t > .86, np.clip((t - .86) / .10, 0, 1) * np.where((t > .93) & (t < 1.0), .35, 1.), 0.); on = np.maximum(on, .0); key(shape, '["lamps"]', F, on); key(shape, '["tail"]', F, ease(.05, .2, t) * (1 - ease(.9, 1.2, t)) + .15)
    if g:
        r2, s2 = put_car(car, g - 1, yaw=YAW, lamps=1., tail=.2, name='Before')
        for i, f in enumerate(F): r2.location = MID + DIR * b[i]; r2.keyframe_insert('location', frame=int(f))
    dv = np.clip(np.diff(a) / R_TYRE, -.62, .62); turn = np.concatenate([[0.], np.cumsum(dv)]); turn += a[-1] / R_TYRE - turn[-1]  # never faster than the eye can follow: otherwise the spokes smear into a white disc
    for k in piv: st, sp = piv[k]; key(sp, 'rotation_euler', F, turn, 1)
    for k in ('FR', 'FL'): piv[k][0].rotation_euler[2] = math.radians(-7)
    # ---- the room's colour follows the car in
    front = -11 + 25 * ease(.0, .66, t)
    for m, c1, c0 in ((wall, tuple(v * .34 for v in GEARS[g][4]), tuple(v * .34 for v in old[4]) if g else (.012, .013, .015)), (let, tuple(v * .92 + .02 for v in GEARS[g][4]), tuple(v * .92 + .02 for v in (old[4] if g else (.02, .02, .02))))):
        nt = m.node_tree; mx = nt.nodes[m['mix']]; mx.inputs['A'].default_value = (*c0, 1); mx.inputs['B'].default_value = (*c1, 1); v = nt.nodes['Front'].outputs[0]
        for i, f in enumerate(F): v.default_value = float(front[i]); v.keyframe_insert('default_value', frame=int(f))
    # ---- letters: the old word sinks, the new one rises out of the floor
    H = 2.75
    for word, up in ((GEARS[g][1], True),) + (((old[1], False),) if g else ()):
        L, w = text(word, let, H, .34, .010); y = 3.05; k_ = min(1., 9.3 / w)
        for j, (o, x) in enumerate(L):
            z = -H * 1.25 + (H * 1.25) * back(.46 + .045 * j, 1.02 + .045 * j, t, 1.1) if up else -H * 1.25 * ease(.0 + .02 * j, .26 + .02 * j, t); x0 = o.location.x * k_; o.scale = [q * k_ for q in o.scale]
            for i, f in enumerate(F): o.location = (x0 - .42, y, float(z[i])); o.keyframe_insert('location', frame=int(f))
    # ---- three streaks of light that chase the car and shrink into it
    st = emit('Streak', tuple(np.clip(np.array(GEARS[g][2]) ** .6 * 1.3 + .10, 0, 1)), 6.)
    for j, (h, y, ln) in enumerate(((.42, -.90, 6.5), (.73, -.915, 9.), (1.02, -.86, 5.2))):
        q = cube(f'Streak_{j}', (1, .012, .020), (0, 0, 0), st); q.rotation_euler = (0, 0, YAW); s = 1 - ease(.40 + .08 * j, .80 + .08 * j, t); side = np.array([-DIR[1], DIR[0], 0])
        for i, f in enumerate(F): L_ = max(1e-3, ln * s[i]); q.scale = (L_, 1, 1 if s[i] > .002 else .001); q.location = MID + DIR * (a[i] - 2.25 - L_ / 2) + side * y * .92 + np.array([0, 0, h if s[i] > .002 else -2]); q.keyframe_insert('location', frame=int(f)); q.keyframe_insert('scale', frame=int(f))
    # ---- light: it all falls from above. A slot of light along the top of the wall, one big soft light over the car, thin strips to draw its edges
    cube('Slot', (30., .10, .05), (0, 4.75, 5.35), emit('Slot', (1., .97, .92), 5.)); area('Wash', (0, 4.35, 5.5), (0, 5.45, .6), (17, .22), 520, (1, .965, .92)); area('Letter', (0, 1.55, 5.6), (0, 3.0, .9), (11, .35), 330, (1, .97, .93))
    area('Over', (-.1, -.25, 4.5), (.1, -.25, 0), (6.4, 2.1), 280, (1, .985, .965)); area('Side', (.4, -7.8, 1.05), (0, 0, .75), (9.5, .75), 150, (.93, .965, 1)); area('Line', (-.2, -5.6, 3.3), (0, -.4, .8), (8.5, .30), 170, (1, .98, .95)); area('Tail_Edge', (-6.4, 1.2, 2.6), (-1.6, -.3, .8), (.5, 3.2), 190, (1, .95, .88)); area('Nose', (7.4, -2.6, 2.5), (1.8, -.6, .6), (.6, 3.2), 135, (.95, .975, 1)); area('Low', (-7.4, -5.0, 1.05), (0, -.7, .45), (4.4, 1.3), 120, (1, .985, .96)); area('Letters_Up', (0, 2.05, .05), (0, 3.05, 1.6), (10.5, .10), 24, (1, .93, .84))
    cam = camera(F, np.stack([2.35 - .16 * t, -9.9 + .30 * t, .80 + 0 * t], -1), np.stack([.05 + 0 * t, 0 * t, 1.06 + 0 * t], -1), 45., np.full(len(F), 9.3), 4.)
    engine(int(os.environ.get('SPP', 24)), blur=.4, look='AgX - High Contrast', exposure=0.); return F[1:-2]


if __name__ == '__main__':
    want = [int(v) for v in ARGS[0].split(',') if v] if ARGS and ',' in ARGS[0] else list(range(*[int(v) for v in ARGS[:3]])) if ARGS else list(range(6 * LEN))
    for g in sorted({f // LEN for f in want}): build(g); shoot(os.environ.get('OUT', 'hero'), [f for f in want if f // LEN == g])
