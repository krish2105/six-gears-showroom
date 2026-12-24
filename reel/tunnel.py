"""8 to 24 s: the Lava Blue car rolls through a tunnel of eight-sided lights, one detail per chapter."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
N = 480; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; GAP = 7.2
# seconds, angle round the car (0 = straight ahead of it, 90 = its right side), distance from the point looked at, camera height, point looked at, lens
STOPS = [(0.0, 34, 7.6, 1.15, (.45, -.10, .66), 38), (2.0, 30, 6.9, .98, (.55, -.10, .66), 38),
         (2.6, 2, 6.0, .72, (1.6, 0, .66), 40), (3.9, -2, 5.6, .72, (1.6, 0, .66), 40),
         (4.5, 34, 1.75, .80, (2.06, -.62, .69), 48), (5.9, 26, 1.55, .78, (2.06, -.60, .69), 48),
         (6.6, 90, 6.3, .86, (0, -.5, .70), 38), (8.0, 97, 6.3, .86, (-.10, -.5, .70), 38),
         (8.6, 74, 1.95, .46, (1.3255, -.80, .34), 40), (9.8, 84, 1.80, .42, (1.3255, -.80, .34), 40),
         (10.6, 146, 6.6, 1.05, (-.65, -.10, .70), 38), (11.9, 150, 6.3, 1.0, (-.65, -.10, .70), 38),
         (12.4, 172, 2.6, .95, (-2.05, -.30, .82), 36), (13.6, 180, 2.7, .95, (-2.05, 0, .82), 36),
         (14.2, 180, 5.2, 1.15, (-1.4, 0, .75), 32), (16.2, 180, 6.0, 1.30, (6., 0, .9), 30)]


def track(t):
    """Between stops the camera swings quickly and settles; while a chapter is read it only drifts."""
    k = np.array([s[0] for s in STOPS]); v = np.array([[s[1], s[2], s[3], *s[4], s[5]] for s in STOPS], float); i = np.clip(np.searchsorted(k, t, 'right') - 1, 0, len(k) - 2); u = np.clip((t - k[i]) / (k[i + 1] - k[i]), 0, 1); jump = i % 2 == 1
    w = np.where(jump, u * u * u * (u * (6 * u - 15) + 10), u); q = v[i] + (v[i + 1] - v[i]) * w[:, None]; g = np.exp(-.5 * (np.arange(-4, 5) / 1.7) ** 2); g /= g.sum(); q = np.stack([np.convolve(np.pad(c, 4, 'edge'), g, 'valid') for c in q.T], -1)
    a = np.radians(q[:, 0]); T = q[:, 3:6]; z = q[:, 2]; r = np.sqrt(np.maximum(q[:, 1] ** 2 - (z - T[:, 2]) ** 2, .01)); return np.stack([T[:, 0] + r * np.cos(a), T[:, 1] - r * np.sin(a), z], -1), T, q[:, 6], q[:, 1]


def build():
    clean(); M, car, piv = load_car(); F = np.arange(-1, N + 2); t = F / FPS; world((.0035, .004, .0055)); mirror_floor(160, (.13, .14, .155), .05)
    root, shape = put_car(car, 5, lamps=1., tail=.55); go = 46. * np.clip((t - 14.15) / 1.85, 0, 2) ** 2.2; roll = 4.6 * t + go
    for i, f in enumerate(F): root.location = (go[i], 0, 0); root.keyframe_insert('location', frame=int(f)); shape.rotation_euler = (0, -.012 * float(ease(14.1, 14.5, t[i])) * (1 - .6 * float(ease(15, 16, t[i]))), 0); shape.keyframe_insert('rotation_euler', frame=int(f))
    for k in piv: key(piv[k][1], 'rotation_euler', F, roll / R_TYRE, 1)
    # ---- light frames: the floor mirrors the lower half, so half a shape makes the whole
    W, w1, h1, h2 = 6.9, 4.1, 2.35, 4.6; pts = [(-W, 0), (-W, h1), (-w1, h2), (w1, h2), (W, h1), (W, 0)]; hold = bpy.data.objects.new('Frames', None); bpy.context.scene.collection.objects.link(hold); lm = emit('Frame_Light', (.93, .965, 1.), 6.); from finish import Net as Net_; q_ = Net_(lm.node_tree); lp = q_.node('LightPath'); q_.put(lm.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], q_.math('ADD', q_.math('MULTIPLY', lp.outputs['Is Camera Ray'], 4.4), 1.6));  # full brightness to the eye, calmer in the paint
    dk = S.mat('Frame_Case', (.012, .012, .014), .35); am = emit('Amber', (1., .30, .045), 7.)
    def ring(d, th, x0, x1):
        V, Fc = [], []; P = np.array(pts, float); inn = []
        for i, p in enumerate(P):
            a = P[i] - P[i - 1] if i else np.array([0, 1.]); b = P[i + 1] - P[i] if i < len(P) - 1 else np.array([0, -1.]); a, b = a / np.hypot(*a), b / np.hypot(*b); na, nb = np.array([a[1], -a[0]]), np.array([b[1], -b[0]]); m = (na + nb) / (1 + na @ nb); inn.append((p + m * d, p + m * (d + th)))
        for p, q in inn: V += [(x0, *p), (x0, *q), (x1, *q), (x1, *p)]
        for i in range(len(P) - 1): b = 4 * i; Fc += [(b + j, b + (j + 1) % 4, b + 4 + (j + 1) % 4, b + 4 + j) for j in range(4)]
        return V, Fc
    V, Fc = ring(.0, .11, -.09, .09); a = obj('Frame', V, Fc, lm); V, Fc = ring(-.16, .15, -.13, .13); c = obj('Case', V, Fc, dk); a.parent = c.parent = hold; a.hide_render = c.hide_render = False
    for i in range(-6, 28):
        for o in (a, c): q = o if i == -6 else bpy.data.objects.new(o.name + f'_{i}', o.data); q.location.x = i * GAP; q.parent = hold; (q is o) or bpy.context.scene.collection.objects.link(q)
    key(hold, 'location', F, -4.6 * t, 0)
    # ---- dark shell between the frames, with an amber line along every edge
    V, Fc = ring(-.34, .02, -70, 230); obj('Shell', V, Fc, S.mat('Shell', (.020, .021, .024), .42))
    for y, z in ((-W - .14, .035), (W + .14, .035), (-W - .1, h1 + .02), (W + .1, h1 + .02)): cube('Line', (300, .022, .022), (80, y, z), am)
    # ---- long soft lights: bright along the middle, fading out to the sides, as a stretched cloth over lamps does. They draw calm bands on the paint
    def cloth(name, col, k, half, axis):
        m = emit(name, col, k); from_ = Net(m.node_tree); q = from_.node('SeparateXYZ'); from_.put(q.inputs[0], from_.node('TexCoord').outputs['Object']); d = from_.math('DIVIDE', from_.math('ABSOLUTE', q.outputs[axis]), half); from_.put(m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], from_.math('MULTIPLY', from_.range(d, 1., .15, 0., 1.), k)); return m
    from finish import Net
    cube('Ceiling', (300, 3.0, .03), (80, 0, h2 + .06), cloth('Cloth_Top', (.90, .945, 1.), 1.9, 1.5, 1)); wall = cloth('Cloth_Side', (.84, .90, 1.), .62, .62, 2); [cube('Wall_Glow', (300, .03, 1.24), (80, y, 1.45), wall) for y in (-W - .16, W + .16)]
    area('Key', (2.8, -4.8, 3.6), (.6, 0, .5), (4.5, .7), 230, (.95, .97, 1)); area('Back', (-5.2, -2.6, 2.7), (-1.8, 0, .7), (2.2, .6), 60, (1, .93, .86)); area('Tip', (4.6, 0, 2.9), (1.8, 0, .6), (2.6, .5), 45)
    for n in ('Key', 'Back', 'Tip'): l = bpy.data.objects[n]; l.parent = root; l.visible_glossy = False
    P, T, L, d = track(t); chase = go * .30; P = P + np.outer(chase, [1, 0, 0]); T = T + np.outer(go * .92, [1, 0, 0]); camera(F, P, T, L, np.linalg.norm(T - P, axis=1), 4.5); engine(int(os.environ.get('SPP', 24)), blur=.35, look='AgX - High Contrast', exposure=.3)


if __name__ == '__main__':
    want = list(range(*[int(v) for v in ARGS[:3]])) if ARGS and ',' not in ARGS[0] else ([int(v) for v in ARGS[0].split(',')] if ARGS else list(range(N))); build(); shoot(os.environ.get('OUT', 'tunnel'), want)
