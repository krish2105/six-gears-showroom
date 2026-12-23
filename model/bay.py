"""Under the bonnet: engine cover, air intake, bottles, battery, fuse box, hoses, looms, inner wings, front panel, scuttle, wipers; underside of the bonnet and the inside of the boot lid.
Car's right is y < 0. Names: Bonnet_*, Boot_Lid_* move with their panels; Wiper_1_*, Wiper_2_* turn; Prop_* swings up."""
from kit import *
from soft import *
import body as K
from body import H, C3
from skin import REAR
from console import tube, revolve_z

top = lambda x, y: H.h(np.asarray(x, float), np.asarray(y, float))
_e = C3['bonnet_side']; _o = np.argsort(_e[:, 0]); side = lambda x: np.interp(x, _e[_o, 0], -_e[_o, 1])          # half width of the bonnet along the car


def cap(at, r, h, axis=(0, 0, 1.), n=0, ridge=.0):
    """A screw cap: revolved, with grips round its edge."""
    m = revolve_z([(0, h), (r * .80, h), (r * .92, h * .93), (r, h * .72), (r * 1.01, 0), (r * .99, -.004)], 72)
    if n: a = np.arctan2(m.P[:, 1], m.P[:, 0]); k = np.linalg.norm(m.P[:, :2], axis=1) > r * .85; m.P[k, :2] *= (1 + ridge * np.sign(np.cos(a[k] * n)))[:, None]
    return place(m, at, frame(axis))


def bolt(at, axis=(0, 0, 1.), r=.0075): a = np.linspace(0, 2 * np.pi, 6, endpoint=False); return [place(revolve_z([(0, .0016), (r * 1.55, .0016), (r * 1.75, 0)], 20), at, frame(axis)), place(Mesh(np.concatenate([np.c_[r * np.cos(a), r * np.sin(a), np.full(6, .0075)], np.c_[r * np.cos(a), r * np.sin(a), np.zeros(6)]]), [tuple(range(6))] + [(i, i + 6, (i + 1) % 6 + 6, (i + 1) % 6) for i in range(6)]), at, frame(axis))]


def loom(pts, r, ribs=True, n=90):
    """Wires in a corrugated sleeve, or a plain hose."""
    P = spline(pts, n); t = unit(np.gradient(P, axis=0)); up = np.where(np.abs(t[:, 2:3]) > .92, [[1., 0, 0]], [[0, 0, 1.]]); N = unit(up - t * (t * up).sum(1, keepdims=True)); a = np.linspace(0, 2 * np.pi, 12, endpoint=False); sc = 1 + (.07 * np.sign(np.sin(np.arange(n) * 2.2)) if ribs else np.zeros(n)); return sweep(P, N, np.stack([np.cos(a), np.sin(a)], -1) * r, scale=np.stack([sc, sc], -1))


def structure(M):
    """Painted inner wings, strut towers, bulkhead, floor."""
    for s, n in ((-1, 'R'), (1, 'L')):
        g = Grid((-.34, .43, .40), (.66, .80, .985), .0052); x, y, z = g.X, g.Y, g.Z; w = side(x[:, 0, 0])[:, None, None].astype(T); zt = np.stack([top(xx, np.minimum(y[0, :, 0], w[i, 0, 0])) for i, xx in enumerate(x[:, 0, 0])]).astype(T)[:, :, None]
        rail = zt - .030 - .020 * step(.0, -.045, y - w); shelf = rail - .055 * step(-.050, -.085, y - w) - .30 * step(-.110, -.170, y - w); tower = .800 - 1.6 * np.maximum(0, np.hypot(x - .005, (y - .565) * .95) - .085) ** 1.15 - .012 * step(.050, .046, np.hypot(x - .005, y - .565)); f = np.maximum(shelf, np.where(y < w - .01, tower, 0)); d = cut(cut(z - f, y - w + .010, .006), np.maximum(-.330 - x, x - .600), .01); d = np.maximum(d, .42 - z); d = d + .0040 * bell(np.abs(y - w + .034), .0045) * (z > rail - .01); m = g.mesh(g.full(d)); m.drop(lambda c: (c[:, 1] > side(c[:, 0]) - .0125) | (c[:, 2] < .43)); put('Bay_Wing_' + n, m, M['paint'], mirror=s < 0)
    t = np.array([.005, .565, .789]); add('Bay_Tower_Tops', both(join([place(revolve_z([(0, .018), (.014, .018), (.018, .012), (.040, .009), (.046, .002), (.046, -.01)], 40), t, np.eye(3))] + [b for k in range(3) for b in bolt(t + [.032 * np.cos(k * 2.09 + .5), .032 * np.sin(k * 2.09 + .5), .009])])), M['metal'], 35)
    B = []
    for x in (-.24, -.13, .13, .26, .39, .52): p = [x, float(side(x)) - .028, 0]; p[2] = float(top(p[0], p[1])) - .0335; B += bolt(p)
    add('Bay_Wing_Bolts', both(join(B)), M['bolt'], 35)
    g = Grid((-.36, -.62, .42), (-.17, .62, .93), .0065); x, y, z = g.X, g.Y, g.Z; d = cut(x + .205 + .05 * step(.80, .90, z) + .018 * np.sin(y * 17) * .4 - .012 * bell(np.abs(y) - .33, .02), z - .905, .02); d = np.maximum(d, -.35 - x); d = d + .004 * np.sin(y * 60) * step(.60, .70, z) * step(.88, .84, z) * .5; m = g.mesh(g.full(d)); m.drop(lambda c: (c[:, 0] < -.30) | (np.abs(c[:, 1]) > .612)); put('Bay_Bulkhead', m, M['felt'])
    add('Bay_Bottom', [box((.92, 1.12, .012), [.20, 0, .420], np.eye(3), .004)], M['liner'])


def front(M):
    """Black panel behind the grille with the lock, the strip that guides air, radiator fan behind it."""
    ZF = lambda x, y: top(x, np.minimum(np.abs(y), .60)) - .036; f = C3['bonnet_front']; o = np.argsort(-f[:, 1]); xf = lambda y: np.interp(np.abs(y), -f[o, 1], f[o, 0])
    g = Grid((.44, -.60, .60), (.86, .60, .93), .0042); x, y, z = g.X, g.Y, g.Z; X, Y = x[:, 0, 0], y[0, :, 0]; zt = np.stack([ZF(np.minimum(X, xf(v) - .004), np.full(len(X), v)) for v in Y], 1).astype(T)[:, :, None]; xe = xf(Y).astype(T)[None, :, None]; zt = zt - .012 * step(.565, .545, x) - .006 * bell(np.abs(y) - .21, .006) - .005 * bell(np.abs(y) - .40, .006) + .005 * bell(x - .640, .006); hole = g.poly('xy', [[.600, -.085], [.690, -.075], [.700, .070], [.655, .095], [.595, .075]], .014); d = cut(cut(z - zt, np.maximum(x - xe + .022, .505 + .05 * step(.38, .50, np.abs(y)) - x), .005), np.abs(y) - .585, .01); d = less(d, hole, .004); d = np.maximum(d, zt - .030 - z); m = g.mesh(g.full(d)); m.drop(lambda c: c[:, 2] < ZF(np.minimum(c[:, 0], xf(c[:, 1]) - .004), c[:, 1]) - .040); put('Bay_Front_Panel', m, M['plastic'])
    lz = float(ZF(.645, 0)) - .034; add('Bay_Lock', [box((.060, .046, .004), [.645, .0, lz], np.eye(3), .001), box((.012, .014, .030), [.628, .012, lz + .012], tilt(20), .003), box((.044, .008, .010), [.650, -.012, lz + .008], np.eye(3), .002), tube([.665, -.028, lz + .010], [.665, .030, lz + .010], .0040), *bolt([.628, -.014, lz + .002]), *bolt([.664, .016, lz + .002])], M['metal'], 35); add('Bay_Lock_Box', [box((.115, .180, .004), [.647, .0, lz - .030], np.eye(3), .001)], M['vent'])
    F = [];
    for v in (-.50, -.30, -.14, .14, .30, .50): p = [.600, v, float(ZF(.600, v)) - .011]; F += [cap(p, .0095, .0040)]
    add('Bay_Front_Clips', F, M['vent'], 40)
    P = spline([[.478, -.47, .0], [.470, -.20, .0], [.468, .05, .0], [.462, .30, .0]], 40); P[:, 2] = ZF(P[:, 0], P[:, 1]) - .012; add('Bay_Air_Strip', bar(P, np.tile([-.25, 0, 1.], (40, 1)), .072, .030, .012, k=5), M['strip_grey'], 50)
    S = []
    for v, w_ in ((-.455, .050), (-.385, .070)): p = np.array([.655, v, float(ZF(.655, v)) - .0055]); n = H.N(np.array(.655), np.array(v)); S.append((p, frame(n, (1., 0, 0)), w_))
    add('Bay_Label_White', [place(box((w_, .042, .0008), [0, 0, 0], np.eye(3), .0002), p, R) for p, R, w_ in S], M['label'], 0); add('Bay_Label_Yellow', [place(box((w_, .011, .0011), [0, .0155, 0], np.eye(3), .0002), p, R) for p, R, w_ in S], M['yellow'], 0); add('Bay_Label_Ink', [place(box((.012, .0026, .0012), [-w_ / 2 + .012 + .017 * i, -.004 - .006 * j, 0], np.eye(3), .0002), p, R) for p, R, w_ in S for i in range(int(w_ / .018)) for j in range(3)], M['vent'], 0)
    g = Grid((.415, -.38, .44), (.475, .36, .80), .0045); x, y, z = g.X, g.Y, g.Z; r = np.hypot(y + .06, z - .60); d = cut(cut(g.poly('yz', [[-.36, .46], [.34, .46], [.34, .775], [-.36, .775]], .03), np.abs(x - .445) - .022, .006), .155 - r, .005); a = np.arctan2(z - .60, y + .06); fan = cut(np.abs(np.sin(a * 3.5 + r * 9)) * r * .28 - .034, np.maximum(np.abs(x - .445) - .004, r - .148), .002); hub = cut(r - .042, np.abs(x - .440) - .018, .006); put('Bay_Fan', g.mesh(g.full(np.minimum(np.minimum(d, fan), hub))), M['plastic'])


def engine(M):
    """Cover with ribs, intake hose, charge pipe, and the engine below."""
    R = tilt(6.5); g = Grid((-.215, -.185, -.085), (.215, .185, .060), .0026, at=(.150, .015, .800), R=R); x, y, z = g.X, g.Y, g.Z
    pl = g.poly('xy', [[-.195, -.140], [-.165, -.165], [.150, -.172], [.192, -.140], [.196, .130], [.160, .165], [-.150, .160], [-.195, .115]], .020); t = .030 - .16 * np.maximum(0, np.abs(y) - .10) - .22 * np.maximum(0, -x - .10) - .10 * np.maximum(0, x - .13)
    for k in (.125, .060, -.005, -.070): t = t - .0085 * step(-.004, .004, cut(np.abs(x - k) - .0185, np.abs(y + .012 * (x - k > 0)) - .118) * -1.) * .9
    fins = np.minimum.reduce([np.abs(y - k + .25 * (x + .12)) for k in (-.080, -.032, .016, .064)]); t = t + .010 * step(.0085, .0045, fins) * step(-.105, -.118, x) * step(-.190, -.175, x) - .0045 * bell(np.abs(y) - .137, .003); d = cut(pl, z - t, .007); d = np.maximum(d, -.030 - z); low = cut(g.poly('xy', [[-.185, -.150], [.180, -.160], [.184, .150], [-.180, .145]], .015), np.abs(z + .052) - .030, .004); rim_ = cut(pl - .004, np.abs(z + .0265) - .0035, .002); put('Engine_Cover', g.mesh(g.full(np.minimum(np.minimum(d, low), rim_))), M['engine_black'])
    clips = [box((.018, .010, .030), g.at + R @ np.array([a, b, -.030]), R, .003) for a in (-.12, .0, .12) for b in (-.170, .167)] + [box((.010, .018, .030), g.at + R @ np.array([.198, b, -.030]), R, .003) for b in (-.09, .02, .10)]; add('Engine_Cover_Clips', clips, M['plastic'], 40); add('Engine_Cover_Letters', letters('TSI', g.at + R @ np.array([.160, .0, .0275]), R, .024), M['strip_grey'], 0)
    # intake hose with bellows
    pts = spline([[.420, .345, .690], [.425, .240, .722], [.418, .110, .742], [.402, -.030, .752], [.372, -.120, .756], [.315, -.140, .752], [.270, -.120, .745]], 70); g = Grid((.22, -.20, .63), (.48, .40, .82), .0030); a = np.linspace(0, 1, 70); r = .040 + .002 * np.cos(a * 9); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]); plain = g.tube(pts[:28], r[:28]); bel = g.tube(pts[24:46], r[24:46] + .0015, wave=.0036, pitch=.0105); rest = g.tube(pts[43:], r[43:]); put('Intake_Hose', g.mesh(np.minimum(np.minimum(plain, bel), rest)), M['engine_black']); B = []
    for i in (25, 45, 62): t = unit(pts[i + 1] - pts[i - 1]); B.append(place(revolve_z([(.0445, -.005), (.0462, -.0045), (.0462, .0045), (.0445, .005)], 48), pts[i], frame(t)))
    add('Hose_Clamps', B, M['metal'], 40)
    # charge pipe from behind the cover round to the car's right
    pts = spline([[-.060, .080, .800], [-.085, .000, .845], [-.080, -.110, .852], [-.040, -.205, .845], [.050, -.262, .825], [.135, -.285, .790], [.190, -.292, .725], [.200, -.290, .640]], 70); g = Grid((-.14, -.35, .60), (.26, .13, .91), .0030); put('Charge_Pipe', g.mesh(g.tube(pts, .0285 + .0035 * np.exp(-((np.linspace(0, 1, 70) - .5) / .12) ** 2))), M['engine_black']); add('Charge_Pipe_Rings', [place(revolve_z([(.029, -.007), (.0345, -.006), (.0345, .006), (.029, .007)], 40), pts[i], frame(unit(pts[i + 1] - pts[i - 1]))) for i in (6, 60)], M['plastic'], 40)
    # engine underneath: head, block, gearbox, belt side
    g = Grid((-.16, -.30, .43), (.36, .42, .76), .0055); x, y, z = g.X, g.Y, g.Z; h = g.box((.10, -.02, .700), (.26, .40, .070), .012); blk = g.box((.10, -.02, .57), (.24, .38, .22), .02); rib = .004 * np.sign(np.sin(y * 2 * np.pi / .045)) * (z < .66); gb = fuse(g.rod((.06, .18, .55), (.06, .40, .55), .125, .095, True, .02), g.box((.12, .26, .62), (.16, .16, .14), .03), .03); d = np.minimum(np.minimum(h, blk - rib), gb - .0030 * np.sign(np.sin(np.arctan2(z - .55, x - .06) * 12))); put('Engine_Block', g.mesh(g.full(d)), M['alloy'])
    A = np.array([.235, -.245, .610]); add('Alternator', [place(revolve_z([(0, .050), (.020, .050), (.024, .040), (.056, .036), (.060, .024), (.060, -.040), (.050, -.050)], 48), A, frame([0, -1., 0]))], M['alloy'], 35); add('Belt_Wheels', [place(revolve_z([(0, .010), (r * .5, .010), (r * .55, .004), (r * .9, .004), (r, .008), (r, -.012)], 40), p, frame([0, -1., 0])) for p, r in ((A + [0, -.055, 0], .030), ([.08, -.262, .56], .070), ([-.03, -.262, .64], .042), ([.10, -.262, .695], .038))], M['metal'], 35)
    add('Oil_Cap', cap([.045, -.215, .765], .026, .022, n=9, ridge=.05), M['plastic'], 40); add('Dipstick', loom([[.135, -.205, .70], [.140, -.215, .775], [.150, -.235, .812], [.166, -.240, .818], [.172, -.226, .806], [.160, -.212, .792], [.146, -.214, .776]], .0052, False), M['orange'], 60); add('Coil_Plugs', [box((.030, .024, .030), [.310, k, .735], tilt(12), .006) for k in (-.10, .0, .10)] + [box((.05, .035, .045), [.330, .17, .70], tilt(-10), .008), box((.040, .060, .035), [.30, -.215, .715], tilt(10), .008)], M['plastic'], 40)


def letters(txt, at, R, h):
    c = bpy.data.curves.new('t', 'FONT'); c.body = txt; c.size = h; c.extrude = .0006; c.align_x = 'CENTER'; c.resolution_u = 3; o = bpy.data.objects.new('t', c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); P = np.array([v.co[:] for v in me.vertices]); F = [tuple(p.vertices) for p in me.polygons]; bpy.data.objects.remove(o); return Mesh(P @ np.array([[0, 1., 0], [-1., 0, 0], [0, 0, 1.]]) @ R.T + at, F)


def around(M):
    """Bottles, battery, fuse box, washer filler, looms."""
    g = Grid((-.09, -.09, -.10), (.09, .09, .075), .0030, at=(.045, -.455, .775)); x, y, z = g.X, g.Y, g.Z; d = fuse(g.box((0, 0, -.015), (.145, .125, .120), .038), g.rod((.0, .0, .02), (.0, .0, .062), .030, flat=True, edge=.004), .02); d = d - .0022 * bell(z + .012, .0022) + .0016 * bell(np.abs(x) - .035, .003) * (z < .02); put('Coolant_Bottle', g.mesh(g.full(d)), M['bottle']); add('Coolant_Level', [box((.128, .108, .055), [.045, -.455, .728], np.eye(3), .030)], M['coolant'], 60); add('Coolant_Cap', cap([.045, -.455, .836], .0335, .020, n=12, ridge=.035), M['plastic'], 40)
    g = Grid((-.07, -.06, -.07), (.07, .06, .060), .0028, at=(-.130, -.300, .815)); d = fuse(g.box((0, 0, -.018), (.105, .080, .075), .016), g.rod((.012, 0, .01), (.012, 0, .040), .023, flat=True, edge=.003), .012); d = d - .0018 * bell(g.Z + .010, .002); put('Brake_Bottle', g.mesh(g.full(d)), M['bottle_amber']); add('Brake_Cap', cap([-.118, -.300, .856], .0255, .018, n=10, ridge=.045), M['plastic'], 40); add('Brake_Cap_Label', cap([-.118, -.300, .8745], .0165, .0008), M['yellow'], 0); add('Brake_Booster', place(revolve_z([(0, .055), (.03, .050), (.095, .030), (.115, .010), (.115, -.012), (.10, -.03)], 56), [-.215, -.300, .720], frame([1., 0, 0])), M['plastic'], 40)
    # battery in its jacket
    B0 = np.array([.115, .375, .690]); g = Grid((-.125, -.095, -.105), (.125, .095, .105), .0036, at=B0); x, y, z = g.X, g.Y, g.Z; d = g.box((0, 0, -.010), (.215, .160, .170), .010); d = d + .0022 * np.sin(x * 43) * np.sin(z * 37) * .5; put('Battery_Jacket', g.mesh(g.full(np.maximum(d, z - .052))), M['felt']); add('Battery', [box((.196, .146, .10), B0 + [0, 0, .022], np.eye(3), .006)], M['plastic'], 40); g = Grid((-.11, -.05, -.02), (.11, .06, .03), .0024, at=B0 + [0, .028, .078]); x, y, z = g.X, g.Y, g.Z; d = cut(g.poly('xy', [[-.092, -.032], [.092, -.032], [.092, .042], [-.092, .042]], .010), np.abs(z) - .010 + .10 * np.maximum(0, y), .005); d = d + .0025 * bell(np.abs(x) - .045, .002); put('Battery_Cover', g.mesh(g.full(d)), M['engine_black']); add('Battery_Red', [box((.046, .030, .020), B0 + [-.076, -.050, .080], np.eye(3), .006), box((.014, .014, .010), B0 + [-.105, -.035, .078], np.eye(3), .003)], M['buckle'], 40); add('Battery_Post', [tube(B0 + [.070, -.050, .070], B0 + [.070, -.050, .088], .0085), box((.030, .024, .010), B0 + [.070, -.050, .080], np.eye(3), .003)] + bolt(B0 + [.085, -.050, .085]), M['metal'], 35); lb = place(box((.072, .036, .0008), [0, 0, 0], np.eye(3), .0002), B0 + [.0, -.044, .0725], np.eye(3)); add('Battery_Label', lb, M['label'], 0); add('Battery_Label_Red', place(revolve_z([(0, .0012), (.0125, .0012), (.0130, 0)], 28), B0 + [-.018, -.044, .0725], np.eye(3)), M['buckle'], 0); add('Battery_Label_White', [box((.014, .0030, .0010), B0 + [-.018, -.044, .0741], np.eye(3), .0002), box((.0030, .014, .0010), B0 + [-.018, -.044, .0741], np.eye(3), .0002)], M['label'], 0)
    # fuse box with a finned lid
    g = Grid((-.165, -.055, -.07), (.165, .055, .045), .0028, at=(.150, .520, .760)); x, y, z = g.X, g.Y, g.Z; d = g.box((0, 0, -.022), (.290, .078, .080), .010); fin = .0065 * step(-.2, .2, np.cos(x * 2 * np.pi / .034)); lid = cut(cut(np.abs(x) - .150, np.abs(y) - .043, .008), np.abs(z - .012) - .014 - fin, .003); put('Fuse_Box', g.mesh(g.full(np.minimum(d, lid))), M['engine_black']); add('Fuse_Clips', [box((.014, .008, .040), [.150 + k, .520 + s * .046, .758], np.eye(3), .002) for k in (-.12, .12) for s in (-1, 1)], M['plastic'], 40)
    # washer filler with its blue cap
    w = np.array([.470, .455, .765]); add('Washer_Neck', [loom([w + [.0, .02, -.17], w + [.0, .012, -.09], w + [0, .0, -.03], w + [0, 0, .004]], .024, False)], M['bottle'], 60); g = Grid((-.05, -.05, -.012), (.055, .05, .022), .0018, at=w + [0, 0, .010]); x, y, z = g.X, g.Y, g.Z; d = cut(np.hypot(x, y) - .036, np.abs(z - .002) - .007, .003); d = fuse(d, g.box((.040, 0, .001), (.024, .020, .007), .003), .004); d = less(d, cut(np.abs(np.hypot(x, y) - .023) - .002, .0065 - z), .001); put('Washer_Cap', g.mesh(g.full(d)), M['blue_cap'])
    # hoses and looms, each going from something to something
    Hh = [([[.010, -.390, .750], [-.045, -.365, .735], [-.075, -.300, .700], [-.030, -.230, .660]], .0135), ([[.100, -.500, .730], [.180, -.530, .700], [.280, -.490, .640], [.330, -.400, .600]], .0135), ([[.045, -.395, .800], [.120, -.360, .800], [.180, -.335, .760], [.230, -.300, .700]], .0085), ([[.300, .080, .640], [.360, .200, .640], [.400, .270, .620], [.430, .300, .560]], .020), ([[-.175, -.250, .745], [-.170, -.120, .800], [-.165, .05, .815], [-.150, .20, .790], [-.110, .27, .720]], .0075), ([[.420, -.330, .700], [.360, -.300, .700], [.310, -.250, .690]], .0165)]; add('Bay_Hoses', [loom(p, r, False) for p, r in Hh], M['hose'], 60)
    Lh = [([[.030, .300, .755], [-.060, .280, .800], [-.120, .180, .815], [-.140, .020, .800], [-.120, -.100, .790]], .0085), ([[.180, .300, .760], [.260, .250, .720], [.320, .180, .735], [.330, .060, .738], [.325, -.090, .738], [.300, -.200, .735]], .0080), ([[.270, .480, .740], [.350, .440, .700], [.390, .380, .690], [.400, .300, .640]], .0095), ([[.080, .470, .745], [.0, .440, .770], [-.090, .400, .780], [-.170, .330, .760]], .0100), ([[.300, .520, .700], [.400, .545, .690], [.500, .540, .680], [.560, .500, .640]], .0080), ([[.210, .285, .690], [.240, .200, .660], [.215, .185, .720]], .0065), ([[-.10, .30, .74], [-.03, .22, .755], [-.055, .155, .78]], .0060), ([[.36, -.52, .72], [.45, -.52, .70], [.54, -.50, .66]], .0075)]; add('Bay_Looms', [loom(p, r, True, 150) for p, r in Lh], M['plastic'], 30)
    add('Bay_Plugs', [box((.034, .020, .018), p, frame(a), .004) for p, a in (([-.120, -.10, .792], (0, 1, .2)), ([.300, -.20, .742], (1, .3, 1)), ([.215, .185, .728], (.2, .1, 1)), ([-.055, .155, .786], (0, .4, 1)), ([-.10, .03, .806], (.2, .1, 1)), ([-.02, .33, .775], (.1, .1, 1)))], M['strip_grey'], 40)
    # backs of the headlamps
    for s in (-1, 1): g = Grid((.40, .42, .58), (.62, .66, .77), .0045); d = fuse(g.box((.52, .545, .665), (.13, .19, .13), .03), g.rod((.47, .51, .665), (.440, .505, .665), .042, flat=True, edge=.006), .015); d = d - .0025 * np.sign(np.sin(np.arctan2(g.Z - .665, g.Y - .51) * 14)) * (g.X < .455); put('Lamp_Back_' + ('R' if s < 0 else 'L'), g.mesh(g.full(d)), M['plastic'], mirror=s < 0)


def scuttle(M):
    """Black panel with slots below the windscreen, its rubber edge, and the wipers resting at the foot of the glass."""
    from cuts import EDGES; from rear import screens; FS, _ = screens(False, EDGES); fz = lambda x, y: FS(np.atleast_1d(np.asarray(x, float)), np.abs(np.atleast_1d(np.asarray(y, float)))); xc = lambda y: np.interp(np.abs(y), [0, .15, .3, .4, .5, .62, .70], [-.245, -.254, -.283, -.315, -.352, -.364, -.368])   # where the glass meets the bonnet
    g = Grid((-.42, -.68, .900), (-.120, .68, 1.020), .0036); x, y, z = g.X, g.Y, g.Z; X, Y = x[:, 0, 0], y[0, :, 0]; k = np.exp(-.5 * (np.arange(-14, 15) / 6) ** 2); e = np.convolve(np.pad(xc(Y), 14, 'edge'), k / k.sum(), 'valid'); zb = top(e, np.minimum(np.abs(Y), .66)); e, zb = e.astype(T)[None, :, None], zb.astype(T)[None, :, None]; u = x - e; f = zb - .024 - .13 * np.maximum(0, u + .01) - .008 * bell(u - .030, .006); near = np.abs(np.mod(y + .13, .26) - .13) < .098; slot = (np.mod(y, .0125) > .0045) & (np.abs(u - .056) < .017) & near; d = cut(cut(z - f + .0060 * slot, u - .092, .005), np.abs(y) - .640, .01); d = np.maximum(d, f - .012 - z); d = np.maximum(d, -.035 - u); m = g.mesh(g.full(d)); put('Scuttle', m, M['plastic']); i = np.arange(0, len(Y), 5); E = np.stack([e[0, :, 0] + .096, Y, zb[0, :, 0] - .036], -1)[i]; E = E[np.abs(E[:, 1]) < .635]; add('Scuttle_Seal', bar(E, np.tile([0, 0, 1.], (len(E), 1)), .013, .022, .0055, k=4), M['seal'], 60)
    for k, (py, ya, L0, L1) in enumerate(((-.520, -.270, .230, .330), (.030, .270, .230, .240)), 1):
        P = lambda y, back, up: np.stack([xc(y) - back, np.asarray(y, float), fz(xc(y) - back, y) + up], -1); p0 = P(np.array([py]), .030, .0)[0]; h = .004; n = unit(np.array([-float(fz(p0[0] + h, py)[0] - fz(p0[0] - h, py)[0]) / (2 * h), 0, 1.])); t = np.linspace(0, 1, 24); A = P(py + (ya - py) * t, .030 + .014 * t, .014 + .010 * np.sin(np.pi * t) ** .8); add(f'Wiper_{k}_Arm', [bar(A, np.tile(n, (24, 1)), 1., 1., .3, scale=np.stack([np.linspace(.024, .012, 24), np.linspace(.012, .008, 24)], -1)), place(revolve_z([(0, .020), (.012, .020), (.0155, .013), (.0155, -.012)], 32), p0, frame(n))], M['plastic'], 45); yy = np.linspace(ya - L0, ya + L1, 44); B = P(yy, .046, .0115); B[:, 0] = np.convolve(np.pad(B[:, 0], 4, 'edge'), np.ones(9) / 9, 'valid'); B[:, 2] = fz(B[:, 0], yy) + .0115; add(f'Wiper_{k}_Blade', [bar(B, np.tile(n, (44, 1)), .016, .0095, .003), bar(B - n * .0065, np.tile(n, (44, 1)), .0045, .008, .001)], M['seal'], 45); print('WIPER', k, p0.round(4).tolist(), n.round(4).tolist())


def under(M):
    """Underside of the bonnet: pressed frame in the body colour with a dark sound pad; its prop; inside of the boot lid."""
    f = K.bonnet_xy; loop = np.stack([f[:, 1], f[:, 0]], -1)
    def ds(y, x):
        L = even(inset(loop, .004, 0.), .012); o = -sdf2(L, -np.abs(y), x); rim = step(.075, .060, o) * step(.016, .030, o); q = -np.abs(y); P_ = np.array([[-.43, -.14], [-.41, .36], [-.31, .52], [.31, .52], [.41, .36], [.43, -.14]]); inner_ = sdf2(fillet(P_, .05, 6), y, x); rib = np.maximum.reduce([step(.022, .012, np.abs(np.abs(y) - .50 + .10 * (x + .2))), step(.020, .010, np.abs(x + .195)), step(.020, .010, np.abs(x - .56))]); return -.0105 - .0170 * np.maximum(rim, rib * (o > .02)) * step(-.004, .010, inner_) - .010 * step(.004, -.010, inner_)
    P = lambda y, x: H.P(x, y, 0.) + np.stack([0 * x, 0 * x, ds(y, x)], -1)
    def N(y, x, e=.002): n = np.cross(P(y, x + e) - P(y, x - e), P(y + e, x) - P(y - e, x)); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * -np.sign(n[..., 2:3])
    add('Bonnet_Inner', panel(P, N, [loop], gap=.010, step=.0085, centre=0., hem=0), M['paint']); padl = np.array([[0, -.125], [-.415, -.125], [-.398, .350], [-.300, .505], [0, .505]]); padl = fillet(padl, [0, .03, .06, .06, 0], 6); quilt = lambda y, x: -.0245 - .0040 * np.minimum(1, np.abs(np.sin(y * 2 * np.pi / .165) * np.sin((x + .01) * 2 * np.pi / .165)) * 3); P2 = lambda y, x: H.P(x, y, 0.) + np.stack([0 * x, 0 * x, quilt(y, x)], -1); N2 = lambda y, x: -H.N(x, y); add('Bonnet_Pad', panel(P2, N2, [padl], gap=0, step=.012, centre=0., hem=0), M['felt']); C_ = [cap([x, y, float(top(x, y)) - .0275], .012, .003, (0, 0, -1.)) for x in (-.09, .20, .46) for y in (-.33, 0, .33) if not (x > .4 and y)]; add('Bonnet_Pad_Clips', C_, M['plastic'], 40)
    x = .735; z = float(top(x, 0)) - .028; add('Bonnet_Catch', [tube([x - .02, -.022, z], [x - .02, .022, z], .0040), tube([x - .02, -.022, z], [x - .02, -.022, z + .03], .0040), tube([x - .02, .022, z], [x - .02, .022, z + .03], .0040), box((.07, .08, .004), [x - .02, 0, z + .018], np.eye(3), .001)], M['metal'], 40)
    for s in (-1, 1): h = np.array([-.262, s * .655, float(top(-.26, .655)) - .034]); add(f'Bay_Hinge_{"R" if s < 0 else "L"}', [box((.085, .010, .022), h, tilt(8), .003), *bolt(h + [.02, -s * .006, .002], (0, -s * 1., 0), .006)], M['paint'], 40)
    a, b = np.array([.505, .515, .795]), np.array([.505, -.300, .822]); add('Prop_Rod', [loom([a, a + (b - a) * .3, a + (b - a) * .7, b, b + [.0, -.010, .012]], .0042, False, 40)], M['engine_black'], 60); add('Prop_Foot', [box((.022, .026, .020), a, np.eye(3), .004)], M['plastic'], 40)


def lid(M):
    """Inside of the boot lid: trim, handle, warning triangle holder, lock."""
    from back import L as LID, TOP, FACE, ZLIP, XLIP
    def P(y, t, off): return LID.P(y, t, off)
    h = lambda y: LID.marks(np.asarray(y, float))[0]; y = np.linspace(-.50, .50, 60); S = []; T_ = np.linspace(0, 1, 26)
    lo = -h(np.zeros(1))[0] + .012; rows = [P(y, np.full(60, lo + (-.018 - lo) * t), -.030 - .006 * np.sin(np.pi * t)) for t in T_[:16]] + [P(y, np.full(60, .008 + .29 * t), -.026) for t in np.linspace(0, 1, 16)]; Q = np.concatenate(rows); n = len(rows); F = [(j * 60 + i, j * 60 + i + 1, (j + 1) * 60 + i + 1, (j + 1) * 60 + i) for j in range(n - 1) for i in range(59)]; add('Boot_Lid_Trim', Mesh(Q, F), M['carpet'], 50)
    c = P(np.array([.22]), np.array([lo + .07]), -.044)[0]; add('Boot_Lid_Grip', [box((.012, .110, .034), c, np.eye(3), .008)], M['plastic'], 40); c = P(np.array([0.]), np.array([lo + .03]), -.044)[0]; add('Boot_Lid_Lock', [box((.028, .060, .045), c, np.eye(3), .006), tube(c + [0, -.012, -.03], c + [0, .012, -.03], .004)], M['metal'], 40)


def build(M): structure(M); front(M); engine(M); around(M); scuttle(M); under(M); lid(M)
