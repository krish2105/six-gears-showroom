"""Our own palms: a leaning coconut palm and a stout date palm."""
import bpy, numpy as np, math
rng = np.random.default_rng(5)
def unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def mat(name, col, rough=.55, through=0., noise=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes['Principled BSDF']; n.inputs['Base Color'].default_value = (*col, 1); n.inputs['Roughness'].default_value = rough; nt = m.node_tree
    if noise: t = nt.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = noise[0]; r = nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (*col, 1); r.color_ramp.elements[1].color = (*noise[1], 1); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65; nt.links.new(t.outputs['Fac'], r.inputs[0]); nt.links.new(r.outputs[0], n.inputs['Base Color'])
    if through: tr = nt.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value = (col[0] * 1.9, col[1] * 1.7, col[2] * .8, 1); mx = nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value = through; out = nt.nodes['Material Output']; nt.links.new(n.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    return m
def obj(name, V, F, m, smooth=False): me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], F); me.materials.append(m); me.polygons.foreach_set('use_smooth', [smooth] * len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def palm(kind):
    coco = kind == 'coconut'; H = 9.2 if coco else 6.0; lean = 1.5 if coco else .15; n_, m_ = (90, 16) if coco else (300, 40); t = np.linspace(0, 1, n_); path = np.stack([lean * t ** 1.8, .25 * np.sin(t * 3) * (1 if coco else .2), H * t], -1); rad = (.17 - .07 * t + .16 * np.exp(-t * 16)) if coco else (.30 - .03 * t + .05 * np.exp(-t * 10)); a = np.linspace(0, 2 * np.pi, m_, endpoint=False)
    # a date palm's stem is a lattice of old leaf feet, each a flat lozenge with a shadow under its edge
    skin = 1 + .05 * (np.arange(n_) % 2)[:, None] * np.ones(m_) if coco else (lambda u, v: 1 + .045 * (1 - np.maximum(np.abs((u + v) % 1 - .5), np.abs((u - v) % 1 - .5)) * 2) ** .6 + rng.normal(0, .006, (n_, m_)))(a[None] / (2 * np.pi) * 7, t[:, None] * H / .30)
    V = (path[:, None] + (rad[:, None] * skin)[..., None] * np.stack([np.cos(a), np.sin(a), 0 * a], -1)[None]).reshape(-1, 3); F = [(i * m_ + j, i * m_ + (j + 1) % m_, (i + 1) * m_ + (j + 1) % m_, (i + 1) * m_ + j) for i in range(n_ - 1) for j in range(m_)]; out = [obj('Trunk', V, F, mat('Trunk', (.20, .16, .12) if coco else (.125, .105, .082), .9, noise=(9., (.33, .28, .22) if coco else (.205, .175, .14))))]
    top = path[-1]; V, F, S, SF = [], [], [], []; N = 30 if coco else 46; L = 3.6 if coco else 2.9
    for k in range(N):
        az = k * 2.39996; up = np.interp(k / N, [0, .5, 1], [1.25, .45, -.55 if coco else -.35]) + rng.normal(0, .07); l = L * rng.uniform(.86, 1.06) * (1 if k > 3 else .72); s = np.linspace(0, 1, 46); drop = (1.15 if coco else .75) * s ** 2 * l * .62; r = s * l * math.cos(up) if True else s; h = s * l * math.sin(up) - drop; d = np.array([math.cos(az), math.sin(az), 0]); P = top + d * r[:, None] + np.array([0, 0, 1.]) * h[:, None]; T_ = unit(np.gradient(P, axis=0)); side = np.array([-d[1], d[0], 0.]); tw = rng.normal(0, .12); side = side * math.cos(tw) + np.array([0, 0, 1]) * math.sin(tw)
        for i in range(45): w = .028 * (1 - s[i]) + .006; b = len(S); S += [P[i] - side * w, P[i] + side * w, P[i + 1] + side * w, P[i + 1] - side * w]; SF.append((b, b + 1, b + 2, b + 3))
        for q in np.linspace(.10, .985, 74 if coco else 88):
            p = np.array([np.interp(q, s, P[:, j]) for j in range(3)]); tt = unit(np.array([np.interp(q, s, T_[:, j]) for j in range(3)])); ll = (.62 if coco else .40) * math.sin(math.pi * min(1, .14 + q * .92)) ** .6 * rng.uniform(.88, 1.08); up_ = unit(np.cross(tt, side)); up_ = up_ if up_[2] > 0 else -up_
            for sg in (-1, 1): dr = unit(side * sg * .86 + tt * .62 + up_ * (.10 if coco else .42) + rng.normal(0, .05, 3)); tip = p + dr * ll + np.array([0, 0, -1.]) * ll * (.52 if coco else .10); mid = p + dr * ll * .5 + np.array([0, 0, -1.]) * ll * (.10 if coco else .02); w = tt * (.020 if coco else .012); b = len(V); V += [p - w * .6, p + w * .6, mid + w, mid - w, tip]; F += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 4)]
    out += [obj('Leaves', V, F, mat('Leaf', (.055, .105, .022) if coco else (.10, .13, .065), .42, .35, noise=(.9, (.10, .14, .03) if coco else (.15, .17, .09)))), obj('Stems', S, SF, mat('Stem', (.16, .17, .05)))]
    for k in range(9 if coco else 0): bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8, radius=.13, location=tuple(top + [.28 * math.cos(k * 1.7), .28 * math.sin(k * 1.7), -.22 - .07 * (k % 3)])); o = bpy.context.object; o.data.materials.append(bpy.data.materials.get('Nut') or mat('Nut', (.12, .14, .04), .5)); out.append(o)
    return out


def limb(V, F, a, b, r0, r1, n=7, k=6, bow=0.): # one branch, a little bent
    a, b = np.asarray(a, float), np.asarray(b, float); d = unit(b - a); h = np.array([0, 0, 1.]) if abs(d[2]) < .9 else np.array([1., 0, 0]); u = unit(np.cross(d, h)); w = np.cross(d, u); t = np.linspace(0, 1, k + 1)[:, None]; P = a * (1 - t) + b * t + u * bow * np.sin(t * np.pi); R = r0 * (1 - t) + r1 * t; q = np.arange(n) / n * 2 * np.pi; base = len(V)
    for i in range(k + 1): V += list(P[i] + R[i] * (np.cos(q)[:, None] * u + np.sin(q)[:, None] * w))
    F += [(base + i * n + j, base + i * n + (j + 1) % n, base + (i + 1) * n + (j + 1) % n, base + (i + 1) * n + j) for i in range(k) for j in range(n)]
def leaf(V, F, p, d, up, l, w, fold=.25): # a folded blade of four triangles
    s = unit(np.cross(d, up)); b = len(V); V += [p, p + d * l * .45 + s * w - up * w * fold, p + d * l, p + d * l * .45 - s * w - up * w * fold, p + d * l * .5]; F += [(b, b + 1, b + 4), (b + 1, b + 2, b + 4), (b + 2, b + 3, b + 4), (b + 3, b, b + 4)]
def plant(kind):
    V, F, S, SF, B, BF = [], [], [], [], [], []; G = rng.normal
    if kind == 'ashoka': # the tall slim tree with hanging leaves that stands along Indian avenues
        H = 9.; limb(S, SF, (0, 0, 0), (.05, 0, H), .15, .02, 10, 12)
        for i in range(520):
            z = .9 + (H - .9) * (i / 520) ** .92; R = 1.02 * (1 - (z / (H + .25)) ** 2.3) ** .62 + .06; a = i * 2.39996 + G(0, .2); out = np.array([math.cos(a), math.sin(a), 0]); tip = np.array([.03, 0, z]) + out * R * rng.uniform(.75, 1.05) + np.array([0, 0, -.55 * R - .1]); limb(S, SF, (.03, 0, z), tip, .012, .004, 3, 2)
            for j in range(15): q = rng.uniform(.35, 1.02); p = np.array([.03, 0, z]) * (1 - q) + tip * q + G(0, .05, 3); d = unit(out * rng.uniform(.05, .55) + np.array([G(0, .22), G(0, .22), -1.])); leaf(V, F, p, d, unit(out + G(0, .3, 3)), rng.uniform(.17, .27), rng.uniform(.018, .030), .6)
        m = mat('Leaf', (.045, .105, .020), .33, .28, noise=(1.1, (.085, .15, .030)))
    elif kind == 'poplar': # beside the fields of Ladakh
        H = 10.5; limb(S, SF, (0, 0, 0), (.1, 0, H), .16, .02, 10, 12)
        for i in range(300):
            z = 1.3 + (H - 1.5) * (i / 300); R = 1.15 * math.sin(math.pi * min(1, .16 + .80 * (z / H))) ** .7; a = i * 2.39996; out = np.array([math.cos(a), math.sin(a), 0]); b = np.array([.05, 0, z]); tip = b + out * R * rng.uniform(.6, 1.) + np.array([0, 0, R * rng.uniform(1.0, 1.7)]); limb(S, SF, b, tip, .018, .004, 3, 2)
            for j in range(24): q = rng.uniform(.25, 1.05); p = b * (1 - q) + tip * q + G(0, .10, 3); leaf(V, F, p, unit(G(0, 1, 3) + out * .6), unit(G(0, 1, 3) + np.array([0, 0, .8])), rng.uniform(.10, .15), rng.uniform(.045, .065), .15)
        m = mat('Leaf', (.10, .16, .030), .45, .35, noise=(.8, (.19, .20, .04)))
    elif kind == 'bougain': # a wild heap of pink flowers over a wall
        for i in range(54):
            a = i * 2.39996; R = 1.45 * math.sqrt((i + .5) / 54); top = np.array([math.cos(a) * R * .55, math.sin(a) * R * .55, 1.35 - .35 * (R / 1.45) ** 2 + G(0, .1)]); tip = np.array([math.cos(a) * R * 1.12, math.sin(a) * R * 1.12, max(.10, 1.45 - 1.15 * (R / 1.45) ** 2 + G(0, .14))]); limb(S, SF, (G(0, .1), G(0, .1), 0), top, .016, .008, 4, 4, .1); limb(S, SF, top, tip, .008, .003, 3, 3)
            for j in range(120):
                q = rng.uniform(0, 1.05); p = top * (1 - q) + tip * q + G(0, .095, 3); flower = rng.random() < .30 + .5 * q; d = unit(G(0, 1, 3) + np.array([0, 0, .4])); leaf(*((B, BF) if flower else (V, F)), p, d, unit(G(0, 1, 3) + np.array([0, 0, .9])), rng.uniform(.05, .085), rng.uniform(.022, .036), .3)
        m = mat('Leaf', (.055, .11, .025), .5, .3, noise=(3., (.10, .16, .04)))
    elif kind == 'thor': # the many-armed cactus of the Aravalli hills
        def arm(p, h, r): # five-sided, narrower between its yearly joints, round at the tip
            t = np.linspace(0, 1, 26); lean = G(0, .10, 2); rad = r * (1 - .16 * np.abs(np.sin(t * h * 9))) * (1 - .35 * t) * np.sqrt(np.clip(1 - t ** 14, .02, 1)); q = np.arange(10) / 10 * 2 * np.pi; star = np.where(np.arange(10) % 2 == 0, 1.18, .72); b = len(V); P = p + np.stack([lean[0] * t ** 1.5 * h, lean[1] * t ** 1.5 * h, t * h], -1)
            for k in range(26): V.extend(list(P[k] + (rad[k] * star)[:, None] * np.stack([np.cos(q), np.sin(q), 0 * q], -1)))
            F.extend([(b + k * 10 + j, b + k * 10 + (j + 1) % 10, b + (k + 1) * 10 + (j + 1) % 10, b + (k + 1) * 10 + j) for k in range(25) for j in range(10)])
        for i in range(74):
            a = i * 2.39996 + G(0, .1); R = 1.12 * math.sqrt(i / 74); foot = np.array([math.cos(a) * R * .3, math.sin(a) * R * .3, 0]); knee = np.array([math.cos(a) * R, math.sin(a) * R, .18 + .22 * R + G(0, .05)]); limb(V, F, foot, knee, .035, .040, 5, 3); h = rng.uniform(.9, 2.2) * (1 - .45 * R / 1.12); arm(knee, h, .046)
            if rng.random() < .5: p = knee + np.array([0, 0, h * rng.uniform(.25, .55)]); o_ = np.array([math.cos(a + G(0, 1)) * .13, math.sin(a + G(0, 1)) * .13, .07]); limb(V, F, p, p + o_, .030, .036, 5, 2); arm(p + o_, h * rng.uniform(.3, .5), .038)
        m = mat('Leaf', (.075, .125, .050), .6, 0, noise=(2., (.14, .17, .08)))
    out = [obj('Leaves', V, F, m, kind == 'thor')]
    if S: out.append(obj('Wood', S, SF, mat('Wood', (.14, .11, .085), .85, noise=(6., (.24, .20, .16))), True))
    if B: out.append(obj('Flowers', B, BF, mat('Flower', (.52, .020, .17), .5, .45, noise=(1.2, (.68, .05, .28)))))
    return out
