"""24 to 32 s: out of the tunnel at dusk, along the sea, camera climbs to straight above, the car stops between two rows under a lit sign."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
N = 240; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []; STOP = 118.; HDR = os.path.join(HERE, '..', 'renders', 'polyhaven', 'golden-hour.hdr')


def sky(turn, k=1., tint=(.62, .74, 1.)):
    w = bpy.data.worlds.new('Dusk'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; n = nt.nodes.new; tc, mp, im, mx = n('ShaderNodeTexCoord'), n('ShaderNodeMapping'), n('ShaderNodeTexEnvironment'), n('ShaderNodeMix'); im.image = bpy.data.images.load(HDR); mp.inputs['Rotation'].default_value = (0, 0, turn)
    mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.; mx.inputs['B'].default_value = (*tint, 1); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], im.inputs[0]); nt.links.new(im.outputs[0], mx.inputs['A']); nt.links.new(mx.outputs['Result'], nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value = k


def asphalt():
    m = bpy.data.materials.new('Asphalt'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; tc, a, c, r, bp = n('ShaderNodeTexCoord'), n('ShaderNodeTexNoise'), n('ShaderNodeTexNoise'), n('ShaderNodeValToRGB'), n('ShaderNodeBump')
    a.inputs['Scale'].default_value = 60; a.inputs['Detail'].default_value = 6; c.inputs['Scale'].default_value = .35; c.inputs['Detail'].default_value = 5; r.color_ramp.elements[0].color = (.016, .017, .020, 1); r.color_ramp.elements[1].color = (.050, .051, .055, 1); mr = n('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .35; mr.inputs['From Max'].default_value = .65; mr.inputs['To Min'].default_value = .20; mr.inputs['To Max'].default_value = .62
    for q in (a, c): nt.links.new(tc.outputs['Object'], q.inputs['Vector'])
    nt.links.new(a.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); nt.links.new(c.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs['Roughness']); bp.inputs['Distance'].default_value = .004; bp.inputs['Strength'].default_value = .5; nt.links.new(a.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal']); return m


def sea():
    m = bpy.data.materials.new('Sea'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (.004, .020, .034, 1); b.inputs['Roughness'].default_value = .09; b.inputs['IOR'].default_value = 1.33; tc = n('ShaderNodeTexCoord'); last = None
    for sc, d, st in ((.16, .55, (1, 2.4, 1)), (.9, .10, (1, 1.8, 1)), (4., .018, (1, 1.4, 1))):
        mp, a, bp = n('ShaderNodeMapping'), n('ShaderNodeTexNoise'), n('ShaderNodeBump'); mp.inputs['Scale'].default_value = st; a.inputs['Scale'].default_value = sc; a.inputs['Detail'].default_value = 4; bp.inputs['Distance'].default_value = d; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], a.inputs['Vector']); nt.links.new(a.outputs[0], bp.inputs['Height'])
        if last: nt.links.new(last.outputs[0], bp.inputs['Normal'])
        last = bp
    nt.links.new(last.outputs[0], b.inputs['Normal']); return m


def building(x0, warm, conc, dark):
    """The arrival hall: a long dark roof plate on a warm glass front, a sloped portal in the middle, our own lettering on top."""
    slat = S.mat('Slat_Wood', (.24, .115, .050), .45); glow = emit('Hall_Glow', (1., .56, .27), .75); edge = emit('Hall_Edge', (1., .78, .55), 11.)
    cube('Roof', (16, 46, .62), (x0 + 8, 0, 6.3), dark, .05); cube('Roof_Light', (.10, 45.6, .07), (x0 + .05, 0, 5.95), edge); cube('Step', (3.2, 46, .14), (x0 - 1.0, 0, .07), conc, .02); cube('Glow_Wall', (.1, 45, 5.8), (x0 + 5.5, 0, 3.05), glow)
    for i in range(-37, 38):
        if abs(i) > 5: cube('Slat', (.30, .11, 5.85), (x0 + 1.0, i * .6, 3.05), slat, .01)
    m = conc
    for s in (-1, 1):                                                       # the portal: two leaning walls and a lintel, edged in light
        q = [(x0 - .9, s * 4.6, 0), (x0 - .9, s * 3.55, 0), (x0 - .9, s * 2.45, 5.2), (x0 - .9, s * 3.5, 5.2)]; V = q + [(x + 3.2, y, z) for x, y, z in q]; obj('Portal', V, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], dark)
        a, b = Vector((x0 - .93, s * 3.52, .15)), Vector((x0 - .93, s * 2.45, 5.0)); c = cube('Portal_Light', (.05, .05, (b - a).length), (a + b) / 2, edge); c.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
    cube('Lintel', (3.2, 7.0, .8), (x0 + .7, 0, 5.4), dark, .03); cube('Lintel_Light', (.05, 4.9, .05), (x0 - .93, 0, 4.98), edge)
    L, w = text('TOPLINE', emit('Sign', (1., .90, .78), 4.2), 1.7, .10, .006, gap=.20)
    for o, x in L: y = -o.location.x; o.rotation_euler = (math.pi / 2, 0, -math.pi / 2); o.location = (x0 + .4, y, 6.75)
    for y in (-13, 13): area('Forecourt', (x0 - 3, y, 5.6), (x0 - 9, y * .7, 0), (1.2, 12), 420, (1., .80, .58))
    area('Door', (x0 - .5, 0, 4.7), (x0 - 7, 0, 0), (.6, 4), 420, (1., .84, .66))


def build():
    clean(); M, car, piv = load_car(); F = np.arange(-1, N + 2); t = F / FPS; sky(math.radians(-46), .25, (.74, .76, 1.))
    # ---- the drive: quick at first, then a long smooth stop in front of the hall
    tt = np.linspace(-.1, 8.2, 3000); v = 25. * (1 - ease(2.6, 6.1, tt)) ; s_ = np.cumsum(v) * (tt[1] - tt[0]); s_ = s_ - np.interp(6.3, tt, s_) + STOP; x = np.interp(t, tt, s_); vel = np.interp(t, tt, v); print('road from', round(x[0], 1), 'to', round(x[-1], 1))
    root, shape = put_car(car, 5, lamps=1., tail=.35)
    for i, f in enumerate(F): root.location = (x[i], 0, 0); root.keyframe_insert('location', frame=int(f)); shape.rotation_euler = (0, .010 * float(ease(3.0, 3.8, t[i]) * (1 - ease(5.9, 6.4, t[i]))), 0); shape.keyframe_insert('rotation_euler', frame=int(f))
    key(shape, '["tail"]', F, .35 + .65 * ease(2.8, 3.1, t) * (1 - ease(6.6, 6.9, t)))
    for k in piv: key(piv[k][1], 'rotation_euler', F, x / R_TYRE, 1)
    for y in (-.66, .66):                                                    # headlamp beams on the road
        l = bpy.data.lights.new('Beam', 'SPOT'); l.energy = 5200; l.color = (.88, .94, 1.); l.spot_size = math.radians(46); l.spot_blend = .85; l.shadow_soft_size = .05; o = bpy.data.objects.new('Beam', l); bpy.context.scene.collection.objects.link(o); o.parent = root; o.location = (2.28, y, .70); o.rotation_euler = (Vector((13, y * .9, -.72))).to_track_quat('-Z', 'Y').to_euler()
    g = bpy.data.lights.new('Tail_Glow', 'AREA'); g.shape = 'RECTANGLE'; g.size, g.size_y = 1.4, .15; g.energy = 26; g.color = (1, .02, .012); o = bpy.data.objects.new('Tail_Glow', g); bpy.context.scene.collection.objects.link(o); o.parent = root; o.visible_glossy = False; o.location = (-2.36, 0, .80); o.rotation_euler = Vector((-1, 0, -.75)).to_track_quat('-Z', 'Y').to_euler()
    # ---- road, kerbs, rail, sea on the left, planted slope on the right
    asp = asphalt(); white = S.mat('Road_White', (.74, .74, .70), .55); conc = S.mat('Concrete', (.24, .24, .245), .72); from finish import cast; cast(conc, True); dark = S.mat('Hall_Dark', (.020, .021, .024), .38); steel = S.mat('Rail', (.42, .44, .46), .32, .9); x0 = STOP + 13.5
    obj('Sea', [(-900, 5.6, -5.2), (3000, 5.6, -5.2), (3000, 4000, -5.2), (-900, 4000, -5.2)], [(0, 1, 2, 3)], sea()); obj('Sea_2', [(-900, -4000, -5.2), (3000, -4000, -5.2), (3000, -5.6, -5.2), (-900, -5.6, -5.2)], [(0, 1, 2, 3)], bpy.data.materials['Sea'])
    A = STOP - 26; obj('Road', [(-130, -5.2, 0), (A, -5.2, 0), (A, 5.2, 0), (-130, 5.2, 0)], [(0, 1, 2, 3)], asp); obj('Court', [(A, -27, 0), (x0 + 30, -27, 0), (x0 + 30, 27, 0), (A, 27, 0)], [(0, 1, 2, 3)], asp)
    for s in (-1, 1):
        cube('Edge_Line', (A + 126, .13, .004), ((A - 130) / 2 + 2, s * 3.75, .003), white); cube('Kerb', (A + 130, .42, .30), ((A - 130) / 2, s * 5.1, .02), conc, .03); cube('Sea_Wall', (A + 130, .3, 5.6), ((A - 130) / 2, s * 5.3, -2.75), conc); cube('Court_Wall', (x0 + 30 - A, .3, 5.6), ((x0 + 30 + A) / 2, s * 27, -2.75), conc); cube('Court_Front', (.3, 21.6, 5.6), (A, s * 16.2, -2.75), conc)
        for z in (.55, .92): cube('Rail', (A + 130, .05, .05), ((A - 130) / 2, s * 5.1, z), steel)
        for i in range(int((A + 130) / 3)): cube('Post', (.06, .06, .86), (-129 + 3 * i, s * 5.1, .5), steel)
    for i in range(int((A + 126) / 9)): cube('Dash', (3.2, .13, .004), (-125 + 9 * i, 0, .003), white)
    lamp = emit('Post_Lamp', (1., .70, .40), 38.)
    for i, px in enumerate(np.arange(-118, A - 4, 22.)):
        s = 1 if i % 2 else -1; cube('Mast', (.09, .09, 6.2), (px, s * 5.1, 3.1), dark); cube('Arm', (.07, 1.6, .06), (px, s * 4.4, 6.2), dark); cube('Lamp', (.16, .62, .045), (px, s * 3.9, 6.15), lamp); l = bpy.data.lights.new('Pool', 'SPOT'); l.energy = 1500; l.color = (1, .72, .44); l.spot_size = math.radians(115); l.spot_blend = .9; l.shadow_soft_size = .2; o = bpy.data.objects.new('Pool', l); o.location = (px, s * 3.9, 6.1); bpy.context.scene.collection.objects.link(o)
    # ---- tunnel mouth behind us
    lm = emit('Mouth_Light', (.93, .965, 1.), 9.); mx = x[1] + 21.
    for s in (-1, 1): cube('Mouth_Side', (46, 1.4, 7.4), (mx - 22, s * 6.3, 3.7), dark, .04); cube('Mouth_Light', (.10, .10, 4.4), (mx + 1.02, s * 5.5, 2.2), lm)
    cube('Mouth_Top', (46, 14, 1.6), (mx - 22, 0, 6.6), dark, .04); cube('Mouth_Bar', (.10, 11.1, .10), (mx + 1.02, 0, 5.72), lm)
    for i in range(1, 12):
        for s in (-1, 1): cube('Inner_Light', (.09, .10, 4.6), (mx - 3.6 * i, s * 5.54, 2.3), lm)
        cube('Inner_Bar', (.09, 11.1, .10), (mx - 3.6 * i, 0, 5.74), lm)
    # ---- the other five colours wait in two rows, nose to the middle
    for i, (g_, px, s) in enumerate(((0, STOP - 9, 1), (4, STOP - 9, -1), (1, STOP - 3.2, 1), (3, STOP - 3.2, -1), (2, STOP + 2.6, 1), (0, STOP + 2.6, -1), (4, STOP - 14.8, 1), (1, STOP - 14.8, -1))): put_car(car, g_, (px, s * 7.4, 0), -s * math.pi / 2, .55, .12, f'Waiting_{i}')
    for s in (-1, 1):
        for i in range(-3, 5): cube('Bay', (.10, 5.4, .004), (STOP - 11.9 + 5.8 * i, s * 7.6, .003), white)
    building(x0, None, conc, dark)
    # ---- camera: low behind the car, up to straight above, then down behind it to face the hall
    kt = np.array([-.1, .9, 1.7, 3.0, 4.3, 5.4, 6.4, 7.3, 8.2]); back_ = np.array([8.6, 8.0, 9.5, 3.2, .5, 4.5, 11.0, 10.6, -9.5]); h = np.array([1.05, 1.35, 6.0, 21., 23., 14.5, 1.7, 1.9, 2.5]); look_ = np.array([6., 6., 3.4, 2.6, 1.8, 2.6, 6.0, 8.2, 20.]); lk_z = np.array([.9, .8, .2, 0, 0, 0, 2.5, 2.8, 2.4]); lens = np.array([32, 32, 32, 34, 34, 32, 30, 31., 30.])
    def spline(y):                                                           # smooth curve through the stops
        d = np.gradient(y, kt); d[0] = d[-1] = 0; i = np.clip(np.searchsorted(kt, t, 'right') - 1, 0, len(kt) - 2); H = kt[i + 1] - kt[i]; u = (t - kt[i]) / H; return y[i] * (1 + 2 * u) * (1 - u) ** 2 + d[i] * H * u * (1 - u) ** 2 + y[i + 1] * u * u * (3 - 2 * u) + d[i + 1] * H * u * u * (u - 1)
    P = np.stack([x - spline(back_), .9 * np.sin(t * .8) * 0, spline(h)], -1); T = np.stack([x + spline(look_), 0 * t, spline(lk_z)], -1); past = ease(-9, -3, P[:, 0] - x); camera(F, P, T, spline(lens), np.linalg.norm(np.stack([x, 0 * x, .7 + 0 * x], -1) - P, axis=1) * (1 - past) + past * np.maximum(x0 + 1 - P[:, 0], 2.), 5.6)
    engine(int(os.environ.get('SPP', 24)), blur=.45, look='AgX - High Contrast', exposure=.35)


if __name__ == '__main__':
    want = list(range(*[int(v) for v in ARGS[:3]])) if ARGS and ',' not in ARGS[0] else ([int(v) for v in ARGS[0].split(',') if v] if ARGS else list(range(N))); build(); shoot(os.environ.get('OUT', 'road'), want)
