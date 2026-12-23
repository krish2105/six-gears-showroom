"""32 to 42 s: through the door into the showroom, six colours on turntables, then one of them close up. Also writes where each label sits."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stage import *
from bpy_extras.object_utils import world_to_camera_view as seen
N = 300; ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
#        gear, x, y, which way it faces
SPOTS = [(0, 10.6, 6.0, 222), (4, 10.6, -6.0, 138), (1, 16.8, 3.1, 205), (5, 16.8, -3.1, 155), (2, 23.0, 8.5, 215), (3, 23.0, -8.5, 145)]; PICK = 1


def floor():
    m = bpy.data.materials.new('Hall_Floor'); m.use_nodes = True; nt = m.node_tree; n = nt.nodes.new; b = nt.nodes['Principled BSDF']; tc, a, mr, r = n('ShaderNodeTexCoord'), n('ShaderNodeTexNoise'), n('ShaderNodeMapRange'), n('ShaderNodeValToRGB'); a.inputs['Scale'].default_value = .5; a.inputs['Detail'].default_value = 8; a.inputs['Roughness'].default_value = .6
    r.color_ramp.elements[0].position = .3; r.color_ramp.elements[0].color = (.030, .028, .027, 1); r.color_ramp.elements[1].position = .7; r.color_ramp.elements[1].color = (.062, .058, .054, 1); mr.inputs['To Min'].default_value = .05; mr.inputs['To Max'].default_value = .20; nt.links.new(tc.outputs['Object'], a.inputs['Vector']); nt.links.new(a.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs['Base Color']); nt.links.new(a.outputs[0], mr.inputs[0]); nt.links.new(mr.outputs[0], b.inputs['Roughness']); b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .04
    return obj('Floor', [(-14, -13, 0), (34, -13, 0), (34, 13, 0), (-14, 13, 0)], [(0, 1, 2, 3)], m)


def disc(name, r, z0, z1, m, at, n=96):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = [(r * math.cos(q), r * math.sin(q), z) for z in (z0, z1) for q in a]; F = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n))]; o = obj(name, V, F, m); o.location = at; b = o.modifiers.new('B', 'BEVEL'); b.width = .012; b.segments = 2; b.limit_method = 'ANGLE'; return o


def build():
    clean(); M, car, piv = load_car(); F = np.arange(-1, N + 2); t = F / FPS; world((.010, .008, .007)); floor()
    wood = S.mat('Slat_Wood', (.25, .118, .050), .42); dark = S.mat('Hall_Dark', (.018, .018, .020), .4); plaster = S.mat('Hall_Wall', (.045, .040, .037), .7); top = S.mat('Table_Top', (.022, .022, .024), .16, 0., Coat_Weight=1., Coat_Roughness=.03); warm = emit('Warm_Line', (1., .80, .60), 9.); cool = emit('Ceiling_Line', (1., .93, .85), 8.); rim = emit('Table_Rim', (1., .72, .46), 6.)
    cube('Ceiling', (48, 26, .2), (10, 0, 6.1), dark); cube('End_Wall', (.2, 26, 6), (33.4, 0, 3), plaster); [cube('Side_Wall', (48, .2, 6), (10, s * 12.6, 3), plaster) for s in (-1, 1)]
    for i in range(150): [cube('Slat', (.11, .16, 5.7), (-9 + .28 * i, s * 12.3, 2.95), wood) for s in (-1, 1)]
    for i in range(-42, 43): cube('Slat_End', (.16, .11, 5.7), (33.1, i * .28, 2.95), wood)
    for s in (-1, 1): cube('Cove', (46, .06, .05), (10, s * 12.12, .06), warm); cube('Cove_Top', (46, .06, .05), (10, s * 12.12, 5.86), warm)
    for y in (-7.8, -4.4, -1.4, 1.4, 4.4, 7.8): cube('Ceiling_Line', (36, .085, .05), (15, y, 5.72), cool)
    for x in np.arange(3, 33, 5.): cube('Cross_Line', (.085, 15.6, .05), (x, 0, 5.72), cool)
    # ---- the inside of the door we come through
    q = [(-1.2, s * y, z) for s in (1,) for y, z in ((3.55, 0), (2.45, 5.2))]
    for s in (-1, 1):
        V = [(x, s * y, z) for x in (-4.4, -.6) for y, z in ((13, 0), (3.3, 0), (2.25, 5.0), (13, 5.0))]; obj('Door_Side', V, [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (0, 4, 5, 1), (3, 2, 6, 7)], dark); a, b = Vector((-.56, s * 3.28, .05)), Vector((-.56, s * 2.25, 4.95)); c = cube('Door_Line', (.05, .05, (b - a).length), (a + b) / 2, warm); c.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); a.x = b.x = -4.44; c = cube('Door_Line_Out', (.05, .05, (b - a).length), (a + b) / 2, warm); c.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
    cube('Door_Top', (3.8, 26, 1.2), (-2.5, 0, 5.6), dark); cube('Door_Bar', (.05, 4.5, .05), (-.56, 0, 4.97), warm)
    for x, y in ((9, 0), (15.6, 0), (22.4, 0)): area('Panel', (x, y, 5.6), (x, y, 0), (4.5, 14.), 1150, (1, .94, .87)).visible_glossy = False
    for s in (-1, 1): area('Aisle', (6.5, s * .8, 2.6), (13, s * 6, .6), (3.5, 1.2), 260, (1, .95, .89)).visible_glossy = False
    area('Front_Soft', (1.5, 0, 3.4), (14, 0, .5), (9, 1.2), 420, (1, .95, .9)).visible_glossy = False
    tops = {}
    for i, (g, x, y, a) in enumerate(SPOTS):
        disc('Table', 2.95, .0, .13, top, (x, y, 0)); disc('Rim', 2.97, .035, .062, rim, (x, y, 0)); r, sh = put_car(car, g, (x, y, .13), math.radians(a), .75, .25, f'Show_{i}'); key(r, 'rotation_euler', F, np.radians(a + (2.4 if y > 0 else -2.4) * (t - 3.)), 2); tops[i] = (g, x, y); r.rotation_euler[0] = r.rotation_euler[1] = 0
    # ---- camera: in through the door, a look round, then across to the chosen car
    kt = np.array([-.1, 1.7, 2.6, 4.9, 6.3, 7.4, 10.2]); g, cx, cy, _ = SPOTS[PICK]
    P = np.array([[-6.8, 0, 1.75], [.2, 0, 1.9], [1.0, .15, 1.95], [2.0, .35, 1.95], [cx - 5.6, cy + 4.1, 1.15], [cx - 5.4, cy + 3.7, 1.10], [cx - 5.1, cy + 2.9, 1.04]]); T = np.array([[10, 0, 1.6], [14, 0, 1.35], [14, -.1, 1.25], [14, -.4, 1.2], [cx - .25, cy - .45, .72], [cx - .40, cy - .62, .70], [cx - .40, cy - .62, .70]]); L = np.array([24, 22, 22, 23, 33, 35, 36.])
    def spline(y): d = np.gradient(y, kt, axis=0); d[0] = d[-1] = 0; i = np.clip(np.searchsorted(kt, t, 'right') - 1, 0, len(kt) - 2); H = kt[i + 1] - kt[i]; u = (t - kt[i]) / H; f = lambda q: q[:, None] if y.ndim > 1 else q; return y[i] * f((1 + 2 * u) * (1 - u) ** 2) + d[i] * f(H * u * (1 - u) ** 2) + y[i + 1] * f(u * u * (3 - 2 * u)) + d[i + 1] * f(H * u * u * (u - 1))
    P, T = spline(P), spline(T); c = camera(F, P, T, spline(L), np.linalg.norm(np.array([cx - 1.2, cy + .5, .8]) - P, axis=1), 6.3)
    engine(int(os.environ.get('SPP', 24)), blur=.35, look='AgX - High Contrast', exposure=.3); sc = bpy.context.scene; out = []
    for f in range(N): sc.frame_set(f); out.append([[round(v, 4) for v in seen(sc, c, Vector((x, y, 1.72)))] for g, x, y, _ in SPOTS])
    json.dump(dict(gears=[q[0] for q in SPOTS], at=[[[q[0], round(1 - q[1], 4), round(q[2], 2)] for q in f] for f in out]), open(os.path.join(HERE, 'labels.json'), 'w'))


if __name__ == '__main__':
    want = list(range(*[int(v) for v in ARGS[:3]])) if ARGS and ',' not in ARGS[0] else ([int(v) for v in ARGS[0].split(',') if v] if ARGS else list(range(N))); build(); shoot(os.environ.get('OUT', 'show'), want)
