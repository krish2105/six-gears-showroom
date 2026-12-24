"""Pieces for a stretch of road: flat faces cut into a grid, each with a place on the picture sheet, a tint, and later its share of light.
Metres: x along the road (0 .. L), y to the left, z up."""
import bpy, numpy as np, math, json, os
T4 = 8                                                                                         # a repeating surface runs 4 tiles one way, then mirrored back: no seams
class Chunk:
    def __init__(s, atlas, L): s.A = atlas; s.L = L; s.V, s.UV, s.C, s.F, s.n, s.M = [], [], [], [], 0, []; s.base = 0
    def only(s, stretch=None, lake=False, rigid=False): s.base = 0 if stretch is None else 10 * (stretch + 1) + (100 if lake else 0) + (1000 if rigid else 0)   # what follows stands in one of the three stretches (0, 1, 2) only; lake: also seen upside down in the water; rigid: does not bend with the road but stands as one piece at the module's ANCHOR
    def quad(s, p, eu, ev, tex, tint=(1, 1, 1), step=1., at=(0, 0), kind=0, fit=True):
        """p corner, eu and ev the two edges (vectors, metres). tex: name on the sheet. Repeating surfaces keep their real size, pictures are stretched to the face."""
        p, eu, ev = (np.asarray(q, float) for q in (p, eu, ev)); lu, lv = np.linalg.norm(eu), np.linalg.norm(ev)
        if lu < 1e-6 or lv < 1e-6: return
        r = s.A[tex]; x0, y0, x1, y1 = r['box']; size = r.get('size')
        if size: # cut at the tile borders so every cell stays inside one tile
            cu = np.unique(np.concatenate([np.arange(0, lu, step), np.arange(-(at[0] % size), lu, size), [lu]]).clip(0, lu).round(4)); cv = np.unique(np.concatenate([np.arange(0, lv, step), np.arange(-(at[1] % size), lv, size), [lv]]).clip(0, lv).round(4))
        else: cu, cv = np.linspace(0, lu, max(1, math.ceil(lu / step - .2)) + 1), np.linspace(0, lv, max(1, math.ceil(lv / step - .2)) + 1)
        nu, nv = len(cu) - 1, len(cv) - 1; du, dv = eu / lu, ev / lv; I, J = np.meshgrid(np.arange(nu), np.arange(nv), indexing='ij'); I, J = I.ravel(), J.ravel(); a0, a1, b0, b1 = cu[I], cu[I + 1], cv[J], cv[J + 1]
        P = np.stack([p + du * a[:, None] + dv * b[:, None] for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], 1)
        if size:
            tu, tv = np.floor(((a0 + a1) / 2 + at[0]) / size), np.floor(((b0 + b1) / 2 + at[1]) / size); f = lambda a, t, o: (lambda k: np.where(t % 2 == 0, k, 1 - k))(np.clip((a + o) / size - t, 0, 1)); uv = np.stack([np.stack([f(a, tu, at[0]), f(b, tv, at[1])], -1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], 1)
        else: uv = np.stack([np.stack([a / lu, b / lv], -1) for a, b in ((a0, b0), (a1, b0), (a1, b1), (a0, b1))], 1)
        e = .004; uv = uv * (1 - 2 * e) + e; uv = np.stack([x0 + uv[..., 0] * (x1 - x0), y1 - uv[..., 1] * (y1 - y0)], -1); k = len(P); s.V.append(P.reshape(-1, 3)); s.UV.append(uv.reshape(-1, 2)); s.C.append(np.tile(np.asarray(tint, float), (k * 4, 1))); s.F.append(np.arange(k * 4).reshape(-1, 4) + s.n); s.M.append(np.full(k, kind + s.base)); s.n += k * 4
    def box(s, lo, hi, tex, tint=(1, 1, 1), step=1., skip='', faces={}, kind=0):
        """An upright box. skip: sides to leave out, of x X y Y z Z (small = low side). faces: another picture for a side."""
        (a, b, c), (d, e, f) = lo, hi; at = (a, c)
        for side, (p, u, v) in dict(y=((a, b, c), (d - a, 0, 0), (0, 0, f - c)), Y=((d, e, c), (a - d, 0, 0), (0, 0, f - c)), x=((a, e, c), (0, b - e, 0), (0, 0, f - c)), X=((d, b, c), (0, e - b, 0), (0, 0, f - c)), Z=((a, b, f), (d - a, 0, 0), (0, e - b, 0)), z=((a, e, c), (d - a, 0, 0), (0, b - e, 0))).items():
            if side not in skip: t = faces.get(side, tex); t, ti = t if isinstance(t, tuple) else (t, tint); s.quad(p, u, v, t, ti, step, at, kind)
    def rod(s, a, b, r, tex, tint=(1, 1, 1), n=6, step=1.5, r2=None):
        a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; l = np.linalg.norm(d); d /= l; h = np.array([0, 0, 1.]) if abs(d[2]) < .9 else np.array([1., 0, 0]); u = np.cross(d, h); u /= np.linalg.norm(u); w = np.cross(d, u); m = max(1, int(round(l / step))); r2 = r if r2 is None else r2; ang = np.linspace(0, 2 * np.pi, n + 1); x0, y0, x1, y1 = s.A[tex]['box']
        ring = lambda k: (a + d * l * k) + (r + (r2 - r) * k) * (np.cos(ang)[:, None] * u + np.sin(ang)[:, None] * w)
        for i in range(m):
            R, Q = ring(i / m), ring((i + 1) / m)
            for j in range(n): P = np.array([R[j], R[j + 1], Q[j + 1], Q[j]]); s.V.append(P); s.UV.append(np.array([[x0 + (x1 - x0) * (.1 + .8 * q), y0 + (y1 - y0) * (.1 + .8 * v)] for q, v in ((j / n, i / m), ((j + 1) / n, i / m), ((j + 1) / n, (i + 1) / m), (j / n, (i + 1) / m))])); s.C.append(np.tile(np.asarray(tint, float), (4, 1))); s.F.append(np.arange(4)[None] + s.n); s.M.append(np.full(1, s.base)); s.n += 4
    def wire(s, a, b, sag, r=.012, tint=(.03, .03, .03), n=8, tex='plain'):
        t = np.linspace(0, 1, n + 1)[:, None]; P = np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t; P[:, 2] -= sag * 4 * (t * (1 - t))[:, 0]; [s.rod(P[i], P[i + 1], r, tex, tint, 3, 99) for i in range(n)]
    def grid(s, P, tex, per=4, tint=(1, 1, 1), kind=0, keep=None):
        """A bent surface given as rows of points (i along, j across; the side with i x j up is the front). The picture runs over `per` cells, then mirrored back. tint: one colour or one per point. tex: a name, or a function of the cell indices returning a list of names."""
        P = np.asarray(P, float); n, m = P.shape[0] - 1, P.shape[1] - 1; I, J_ = np.meshgrid(np.arange(n), np.arange(m), indexing='ij'); I, J_ = I.ravel(), J_.ravel(); T = np.broadcast_to(np.asarray(tint, float), P.shape); ok = np.ones(len(I), bool) if keep is None else np.asarray(keep).ravel(); names = np.array([tex] * len(I)) if isinstance(tex, str) else np.asarray(tex).ravel(); f = lambda a: (lambda t, k: np.where(t % 2 == 0, k, 1 - k))
        def tri(a, c): t = c // per; k = (a - t * per) / per; return np.where(t % 2 == 0, k, 1 - k)
        for name in np.unique(names):
            q = ok & (names == name); i, j = I[q], J_[q]; k = len(i)
            if not k: continue
            x0, y0, x1, y1 = s.A[name]['box']; pts, uv, col = [], [], []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)): u, v = tri(i + a, i) * .992 + .004, tri(j + b, j) * .992 + .004; pts.append(P[i + a, j + b]); uv.append(np.stack([x0 + u * (x1 - x0), y1 - v * (y1 - y0)], -1)); col.append(T[i + a, j + b])
            s.V.append(np.stack(pts, 1).reshape(-1, 3)); s.UV.append(np.stack(uv, 1).reshape(-1, 2)); s.C.append(np.stack(col, 1).reshape(-1, 3)); s.F.append(np.arange(k * 4).reshape(-1, 4) + s.n); s.M.append(np.full(k, kind + s.base)); s.n += k * 4
    def mesh(s, P, F, uv, tint, kind=0): P = np.asarray(P, float); s.V.append(P); s.UV.append(np.asarray(uv, float)); s.C.append(np.broadcast_to(np.asarray(tint, float), (len(P), 3)).copy()); s.F.append(np.asarray(F) + s.n); s.M.append(np.full(len(F), kind + s.base)); s.n += len(P)
    def arrays(s): return np.concatenate(s.V), np.concatenate(s.UV), np.concatenate(s.C), np.concatenate(s.F), np.concatenate(s.M)


class Bumps:
    """Soft random hills that repeat after L metres along x."""
    def __init__(b, L, seed): b.L = L; b.r = np.random.default_rng(seed); b.t = {}
    def one(b, x, y, size, k):
        n = max(1, int(round(b.L / size))); T = b.t.setdefault((n, k), b.r.random((n, 257))); u = (np.asarray(x, float) / b.L * n) % n; v = np.asarray(y, float) * n / b.L + 97.3 * (k + 1); i, j = np.floor(u).astype(int), np.floor(v).astype(int); f, g = u - i, v - j; f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g); q = lambda a, c: T[(i + a) % n, (j + c) % 257]
        return (q(0, 0) * (1 - f) + q(1, 0) * f) * (1 - g) + (q(0, 1) * (1 - f) + q(1, 1) * f) * g - .5
    def __call__(b, x, y, size, octaves=4, gain=.5): return sum(b.one(x, y, size / 2 ** k, k) * gain ** k for k in range(octaves))


def home(K, L): return L * np.where(K // 10 % 10 == 0, 1, K // 10 % 10 - 1)      # where a face stands in the three stretches while the light is worked out: common things in the middle one
def to_blender(chunk, sheet, emit, name='Chunk'):
    """The three stretches as objects with their picture sheet. Alpha on the sheet says how strongly a spot glows, or on cut-out things (kind 3) what is there at all."""
    V, UV, C, F, K = chunk.arrays(); obs = []; mats = {}; img = bpy.data.images.load(sheet); img.alpha_mode = 'CHANNEL_PACKED'
    def mat(k):
        if k in mats: return mats[k]
        m = mats[k] = bpy.data.materials.new(f'{name}{k}'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']; im = nt.nodes.new('ShaderNodeTexImage'); im.image = img; at = nt.nodes.new('ShaderNodeAttribute'); at.attribute_name = 'tint'; mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; nt.links.new(im.outputs['Color'], mx.inputs[6]); nt.links.new(at.outputs['Color'], mx.inputs[7]); nt.links.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8 if k in (0, 3) else .5
        if k == 0: nt.links.new(im.outputs['Color'], b.inputs['Emission Color']); ma = nt.nodes.new('ShaderNodeMath'); ma.operation = 'MULTIPLY_ADD'; ma.inputs[1].default_value = -emit; ma.inputs[2].default_value = emit; nt.links.new(im.outputs['Alpha'], ma.inputs[0]); nt.links.new(ma.outputs[0], b.inputs['Emission Strength'])
        if k == 3: nt.links.new(im.outputs['Alpha'], b.inputs['Alpha'])
        return m
    for t in np.unique(K // 10 % 10):
        q = K // 10 % 10 == t; f = F[q]; k = K[q] % 10; ids, inv = np.unique(f, return_inverse=True); f = inv.reshape(f.shape); v, u, col = V[ids], UV[ids], C[ids]; me = bpy.data.meshes.new(f'{name}{t}'); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, f.shape[1], dtype=np.int32)); me.update(calc_edges=True); l = me.uv_layers.new(name='uv'); w = u[f.ravel()].copy(); w[:, 1] = 1 - w[:, 1]; l.data.foreach_set('uv', w.astype(np.float32).ravel()); a = me.color_attributes.new('tint', 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[col, np.ones(len(col))].astype(np.float32).ravel()); ks = sorted(set(k.tolist())); [me.materials.append(mat(i)) for i in ks]; me.polygons.foreach_set('material_index', np.array([ks.index(i) for i in k], np.int32))
        for i in ((0, 1, 2) if t == 0 else (t - 1,)): o = bpy.data.objects.new(f'{name}{t}_{i}', me); o.location.x = i * chunk.L; bpy.context.scene.collection.objects.link(o); obs.append(o)
    return obs


def light_at(P, N, samples=96):
    """Light that reaches each point (without any colour of the surface itself)."""
    c = len(P); h = np.where(np.abs(N[:, 2:]) < .9, [[0, 0, 1.]], [[1., 0, 0]]); a = np.cross(N, h); a /= np.linalg.norm(a, axis=1)[:, None]; b = np.cross(N, a); r = 1e-3; Q = np.stack([P + a * r, P - a * r * .5 + b * r * .87, P - a * r * .5 - b * r * .87], 1).reshape(-1, 3)
    me = bpy.data.meshes.new('dots'); me.vertices.add(c * 3); me.vertices.foreach_set('co', Q.astype(np.float32).ravel()); me.loops.add(c * 3); me.loops.foreach_set('vertex_index', np.arange(c * 3, dtype=np.int32)); me.polygons.add(c); me.polygons.foreach_set('loop_start', np.arange(0, c * 3, 3, dtype=np.int32)); me.update(calc_edges=True); w = bpy.data.materials.get('dot') or bpy.data.materials.new('dot'); w.use_nodes = True; me.materials.append(w); at = me.color_attributes.new('light', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = at
    o = bpy.data.objects.new('Dots', me); bpy.context.scene.collection.objects.link(o); [setattr(o, f'visible_{v}', False) for v in ('diffuse', 'glossy', 'transmission', 'shadow')]; [q.select_set(False) for q in bpy.context.selected_objects]; o.select_set(True); bpy.context.view_layer.objects.active = o; sc = bpy.context.scene; sc.cycles.samples = samples; bk = sc.render.bake; bk.use_pass_direct = bk.use_pass_indirect = True; bk.use_pass_color = False; bk.target = 'VERTEX_COLORS'
    bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}, target='VERTEX_COLORS'); L = np.empty(c * 12, np.float32); me.color_attributes['light'].data.foreach_get('color', L); bpy.data.objects.remove(o); return L.reshape(c, 3, 4)[..., :3].mean(1)


def cycles():
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.refresh_devices(); [setattr(d, 'use', d.type == 'METAL') for d in p.devices]; sc.cycles.device = 'GPU'; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 6; sc.cycles.diffuse_bounces = 5; sc.cycles.sample_clamp_indirect = 6.; return sc


def sky(place):
    from places import SKIES
    s = SKIES[place]; w = bpy.data.worlds.new('W'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[1].default_value = s.get('power', 1.)
    if s.get('file'): e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(s['file']); mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value[2] = s['turn']; nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], e.inputs[0]); nt.links.new(e.outputs[0], bg.inputs[0])
    else: bg.inputs[0].default_value = (*s['colour'], 1)


def lamp(at, col, watt, size=.4, spot=None, aim=(0, 0, -1), ranges=(0, 1, 2), L=0):
    from mathutils import Vector
    for k in ranges: l = bpy.data.lights.new('Lamp', 'SPOT' if spot else 'AREA'); l.energy = watt; l.color = col; (setattr(l, 'spot_size', spot), setattr(l, 'spot_blend', .9), setattr(l, 'shadow_soft_size', size)) if spot else setattr(l, 'size', size); o = bpy.data.objects.new('Lamp', l); o.location = (at[0] + k * L, at[1], at[2]); o.rotation_euler = Vector(aim).to_track_quat('-Z', 'Y').to_euler(); bpy.context.scene.collection.objects.link(o)
