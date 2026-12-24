"""The same road, but endless: the photo's own ground repeated under a moving car, real bushes along it, and the photo's hills and sky far behind."""
from plate import *
rng = np.random.default_rng(5)


def picture(name):
    a = np.load(os.path.join(PLACES, name + '.npy')) * math.pi / np.load(os.path.join(PLACES, 'ground-light.npy')); a = np.clip(a, 0, .9)[::-1]; h, w = a.shape[:2]; im = bpy.data.images.new(name, w, h, float_buffer=True, is_data=True); im.pixels.foreach_set(np.concatenate([a, np.ones((h, w, 1), np.float32)], -1).astype(np.float32).ravel()); im.update(); im.pack(); return im


def endless(x0=-140., x1=700., near=45., far=100.):
    m = bpy.data.materials.new('Endless'); m.use_nodes = True; nt = m.node_tree; N = Net(nt); b = nt.nodes['Principled BSDF']; s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('NewGeometry').outputs['Position']); x, y = s.outputs[0], s.outputs[1]
    def tex(im, u, v): t = N.node('TexImage'); t.image = im; t.extension = 'EXTEND'; q = N.node('CombineXYZ'); N.put(q.inputs[0], u); N.put(q.inputs[1], v); N.put(t.inputs[0], q.outputs[0]); return t.outputs[0]
    road = tex(picture('ground-road'), N.math('DIVIDE', N.math('PINGPONG', x, 6.), 6.), N.math('DIVIDE', N.math('ADD', y, 4.4), 8.8))
    v = N.math('MULTIPLY', N.math('SIGN', y), N.math('DIVIDE', N.math('LOGARITHM', N.math('ADD', 1., N.math('DIVIDE', N.math('ABSOLUTE', y), 2.)), math.e), math.log1p(22.5))); field = tex(picture('ground-field'), N.math('MULTIPLY_ADD', N.math('PINGPONG', N.math('ADD', x, 3.), 9.), 1 / 28., 12. / 28), N.math('MULTIPLY_ADD', v, .5, .5))
    big = N.node('TexNoise'); N.put(big.inputs['Vector'], N.node('NewGeometry').outputs['Position']); big.inputs['Scale'].default_value = .23; big.inputs['Detail'].default_value = 5; k = N.range(big.outputs[0], .3, .7, .84, 1.16); kk = N.node('CombineColor'); [N.put(kk.inputs[i], k) for i in range(3)]
    c = N.mix(N.range(N.math('ABSOLUTE', y), 3.7, 4.35, 0., 1.), road, field); c = N.mix(1., c, kk.outputs[0], 'MULTIPLY'); N.put(b.inputs['Base Color'], c); b.inputs['Roughness'].default_value = .75; b.inputs['Specular IOR Level'].default_value = .15
    d = N.node('CameraData').outputs['View Distance']; a = N.math('MULTIPLY', N.range(d, near, far, 1., 0.), N.range(N.math('ABSOLUTE', y), 30., 44., 1., 0.)); N.put(b.inputs['Alpha'], a)
    return obj('Endless', [(x0, -45, 0), (x1, -45, 0), (x1, 45, 0), (x0, 45, 0)], [(0, 1, 2, 3)], m)


def plants():
    """Meshes of real bushes, each on its own origin."""
    out = []; P = os.path.join(HERE, '..', 'renders', 'polyhaven')
    for a in ('wild_rooibos_bush', 'shrub_03', 'searsia_lucida'):
        with bpy.data.libraries.load(os.path.join(P, a, a + '.blend')) as (src, dst): dst.objects = src.objects
        for o in dst.objects:
            if o is None or o.type != 'MESH' or 'LOD' in o.name and 'LOD0' not in o.name: continue
            V = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get('co', V); V = V.reshape(-1, 3) * np.array(o.scale); out.append((a, o, np.ptp(V, 0), V.min(0)))
    for a, o, s, lo in out: print('PLANT', a, o.name, np.round(s, 2), np.round(lo, 2), len(o.data.polygons))
    return out


def along(x0, x1, out, thin=1.):
    """Bushes on both verges: thick close to the road's edge, thinner further out."""
    n = int((x1 - x0) * 2.2 * thin); sc = bpy.context.scene.collection
    small = [q for q in out if q[0] != 'searsia_lucida']; big = [q for q in out if q[0] == 'searsia_lucida']
    for i in range(n):
        side = 1 if rng.random() < .55 else -1; far = rng.random() ** 1.7; y = side * ((4.5 if side > 0 else 5.3) + far * 24); tall = big and rng.random() < .05 and abs(y) > 8; a, o, s, lo = (big if tall else small)[rng.integers(len(big if tall else small))]
        q = bpy.data.objects.new('Bush', o.data); h = (rng.uniform(1.6, 2.8) if tall else rng.uniform(.25, .75) * (1 + .5 * far)) / max(s[2], .1); q.scale = [v * h for v in o.scale]; q.location = (rng.uniform(x0, x1), y, -.03); q.rotation_euler = (o.rotation_euler.x, o.rotation_euler.y, rng.uniform(0, 6.28)); sc.objects.link(q)


def under(root):
    """The dark patch right under a car and around its tyres that the low sun never reaches."""
    m = bpy.data.materials.new('Under'); m.use_nodes = True; nt = m.node_tree; N = Net(nt); b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.004, .004, .004, 1); b.inputs['Roughness'].default_value = 1.; b.inputs['Specular IOR Level'].default_value = 0.; s = N.node('SeparateXYZ'); N.put(s.inputs[0], N.node('TexCoord').outputs['Object']); ax, ay = N.math('ABSOLUTE', s.outputs[0]), N.math('ABSOLUTE', s.outputs[1])
    body = N.math('MULTIPLY', N.range(ax, 1.7, 2.35, 1., 0.), N.range(ay, .62, 1.05, 1., 0.)); dx, dy = N.math('DIVIDE', N.math('SUBTRACT', ax, 1.3255), .27), N.math('DIVIDE', N.math('SUBTRACT', ay, .76), .20); r = N.math('SQRT', N.math('ADD', N.math('MULTIPLY', dx, dx), N.math('MULTIPLY', dy, dy))); wheel = N.range(r, .35, 1.15, .95, 0.); N.put(b.inputs['Alpha'], N.math('MAXIMUM', N.math('MULTIPLY', body, .62), wheel))
    o = obj('Under', [(-2.5, -1.3, .004), (2.5, -1.3, .004), (2.5, 1.3, .004), (-2.5, 1.3, .004)], [(0, 1, 2, 3)], m); o.parent = root; o.visible_shadow = False; return o


def wobble(t, k, seed):
    """A steady hand is never perfectly still."""
    r = np.random.default_rng(seed); f = r.uniform(.6, 3.4, (3, 5)); p = r.uniform(0, 6.28, (3, 5)); return k * np.stack([sum(np.sin(2 * np.pi * f[i, j] * t + p[i, j]) / (1 + f[i, j]) for j in range(5)) for i in range(3)], -1)
