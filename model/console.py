"""Centre console, gear lever, handbrake, armrest, steering wheel, stalks and pedals."""
from kit import *
from soft import *
from dash import revolve_z, face, DRV

C = Bend([(-.735, .726), (-.772, .668), (-.822, .603), (-.900, .562), (-1.00, .548), (-1.22, .538), (-1.40, .535), (-1.70, .530)])
def W(s): return np.interp(s, [0, .16, .26, .50, .58, .95], [.120, .107, .101, .092, .088, .084])
def oct(s0, s1, w0, w1, c=.022): return np.array([[s0, w0 - c], [s0 + c, w0], [s1 - c, w1], [s1, w1 - c], [s1, -w1 + c], [s1 - c, -w1], [s0 + c, -w0], [s0, -w0 + c]])


def bend(name, g, d, mat, which=None): m = C.solid(g.mesh(g.full(d))); return put(name, m, mat, which(m) if which else None)


def console(M):
    g = Grid((-.01, -.13, -.33), (.96, .13, .02), .0030); s, y, h = g.X, g.Y, g.Z; w = W(s); ay = np.abs(y)
    body = cut(ay - w + .004, h + .0035, .006); body = cut(body, .565 - s, .004); body = cut(body, s - .945, .02); sock = np.hypot(s - .615, y + .034) - .0165; cups = np.minimum(np.hypot(s - .690, y + .026) - .0385, np.hypot(s - .772, y + .026) - .0385); cups = np.minimum(cups, cut(np.abs(s - .731) - .041, np.abs(y + .026) - .017)); slot = cut(cut(np.abs(y - .056) - .0155, np.abs(s - .690) - .115), -h - .06); body = less(body, cut(cups, -h - .062), .003); body = less(body, cut(sock, -h - .02), .002); body = less(body, slot, .003); bend('Console_Rear', g, body, M['plastic'])
    side = cut(np.abs(ay - w + .010) - .008, h + .006, .004); side = cut(cut(side, s - .945), -.245 - h); m = g.mesh(g.full(side)); C.solid(m); keep = m.P[:, 2] > .345; m.drop(lambda c: ~keep[m.F].all(1)); put('Console_Sides', m, [M['cream'], M['soft_black']], (m.L[m.F].mean(1)[:, 0] > .57).astype(int))
    # ---- upper part: bright rails, gloss panels, tray
    g = Grid((-.02, -.14, -.10), (.60, .14, .02), .0022); s, y, h = g.X, g.Y, g.Z; w = W(s); ay = np.abs(y); out = cut(np.maximum(ay - w - .006, -.012 - s), g.poly('xy', oct(-.02, .560, .20, .098, .030)) , .0); inn = cut(ay - w + .0105, g.poly('xy', oct(-.03, .542, .20, .082, .026)), .0); rail = cut(cut(less(out, inn, .0), h - .0075 * step(-.02, .03, s), .0040), -.030 - h); bend('Console_Rails', g, rail, M['decor'])
    pan = cut(cut(inn - .001, h + .0030, .0015), -.020 - h); tray = g.poly('xy', oct(.088, .196, .088, .083, .012), .004); pan = less(pan, tray, .0025); bez = oct(.216, .520, .076, .071, .020); boot = g.poly('xy', [[.248, .046], [.415, .050], [.415, -.030], [.248, -.026]], .014); pan = less(pan, boot, .002); start = np.hypot(s - .268, y + .052) - .0158; pan = less(pan, start, .001); bend('Console_Gloss', g, pan, M['piano'])
    o = resample(fillet(bez, .004, 3), .004, True); add('Console_Outline', C.mesh(bar(np.c_[o, np.full(len(o), -.0026)], np.tile([0, 0, 1.], (len(o), 1)), .0030, .0026, .0008, True)), M['silver_edge'], 50); o = resample(fillet(oct(.088, .196, .088, .083, .012), .004, 3), .004, True); add('Tray_Outline', C.mesh(bar(np.c_[o, np.full(len(o), -.0028)], np.tile([0, 0, 1.], (len(o), 1)), .0020, .0022, .0007, True)), M['silver_edge'], 50)
    q = np.minimum(cut(cut(tray - .004, np.abs(h + .062) - .003), 0 * h - 1), cut(cut(np.abs(tray + .0) - .003, h + .012), -.064 - h)); q = np.minimum(q, cut(cut(cut(tray + .006, np.abs(s - .150) - .034), h + .057 - .0014 * np.sign(np.sin(s * 2 * np.pi / .0075))), -.062 - h)); bend('Console_Tray', g, q, M['plastic'])
    for i, k in enumerate((-.020, .020)): P, R = C.frame([.097, k, -.040]); add(f'USB_{i}', [box((.004, .0125, .0068), P, R, .002)], M['silver_edge']); add(f'USB_In_{i}', [box((.0046, .0095, .0040), P, R, .0015)], M['vent'])
    # ---- climate touch strip
    u, v = np.meshgrid(np.linspace(0, 1, 20), np.linspace(0, 1, 8)); sheet_('Screen_Climate', M['screen_climate'], C.at(np.stack([.082 - .076 * v, .106 - .212 * u, np.full(u.shape, -.0022)], -1).reshape(-1, 3))[0], u, v)
    # ---- start button, five flat buttons, 12 V socket
    P, R = C.frame([.268, -.052, 0]); R3 = np.c_[R[:, 1], -R[:, 0], R[:, 2]]; add('Start_Button', place(revolve_z([(0, .0012), (.0125, .0014), (.0136, .0004), (.0138, -.012)]), P, R3), M['plastic'], 40); add('Start_Ring', place(revolve_z([(.0140, -.004), (.0143, .0012), (.0160, .0008), (.0166, -.0030)]), P, R3), M['chrome'], 40)
    B, D = [], []
    for i in range(5): P, R = C.frame([.318 + i * .040, -.0565 + .0008 * i, -.0022]); B.append(box((.034, .022, .0030), P, R, .003)); D.append(box((.0050, .0085, .0034), P, R, .001))
    add('Console_Buttons', B, M['plastic']); add('Console_Button_Marks', D, M['ink']); P, R = C.frame([.615, -.034, -.0030]); R3 = np.c_[R[:, 1], -R[:, 0], R[:, 2]]; add('Socket_Cap', place(revolve_z([(0, .0030), (.0125, .0030), (.0145, .0014), (.0148, -.006)]), P, R3), M['plastic'], 40); add('Socket_Ring', place(revolve_z([(.0152, -.004), (.0155, .0012), (.0175, .0008), (.0180, -.003)]), P, R3), M['silver_edge'], 40)
    g2 = Grid((.55, -.09, -.10), (.86, .09, .0), .0024); s, y, h = g2.X, g2.Y, g2.Z; cup = np.minimum(np.hypot(s - .690, y + .026), np.hypot(s - .772, y + .026)) - .0385; cup = np.minimum(cup, cut(np.abs(s - .731) - .041, np.abs(y + .026) - .017)); bend('Cup_Holders', g2, np.minimum(cut(cut(np.abs(cup) - .0012, h + .0040), -.063 - h), cut(cup, np.abs(h + .0625) - .0015)), M['plastic'])
    lever(M); brake(M); arm(M)


def sheet_(name, mat, P, u, v):
    nv, nu = u.shape; F = [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)]; me = bpy.data.meshes.new(name); me.from_pydata(P.tolist(), [], F); me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); l = me.uv_layers.new(name='screen'); UV = np.stack([u, v], -1).reshape(-1, 2); l.data.foreach_set('uv', UV[np.array(F).ravel()].astype(np.float32).ravel()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def lever(M):
    # leather boot with folds, then the stem and the knob
    P0, R = C.frame([.335, .010, 0]); g = Grid((-.11, -.075, -.03), (.11, .075, .165), .0022, at=P0, R=R); s, y, h = g.X, g.Y, g.Z; t = np.clip(h / .105, 0, 1); bx = .078 * (1 - t) ** 1.25 + .013; by = .037 * (1 - t) ** 1.2 + .012; sx = s + .010 * t; ang = np.arctan2(y / .037, sx / .078); rr = np.sqrt((sx / bx) ** 2 + (y / by) ** 2 + 1e-6); fold = .055 * np.sin(ang * 4 + 6 * t) * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) + .035 * np.sin(h * 210 + np.cos(ang * 2) * 1.6) * np.sin(np.pi * np.clip(t, 0, 1)); d = (rr - 1 - fold) * np.minimum(bx, by) * .75; d = cut(d, h - .104, .003); d = cut(d, -.028 - h); put('Lever_Boot', g.mesh(g.full(d)), M['leather'])
    g = Grid((-.045, -.035, .09), (.040, .035, .215), .0017, at=P0, R=R); s, y, h = g.X, g.Y, g.Z; stem = g.rod((-.010, 0, .095), (-.010, 0, .145), .0095); collar = g.rod((-.010, 0, .098), (-.010, 0, .108), .0140, flat=True, edge=.002); top = .0215 + .003 * step(.150, .185, h); prof = g.poly('xz', [[-.030, .138], [.014, .138], [.024, .160], [.021, .190], [.008, .203], [-.026, .201], [-.034, .182], [-.035, .158]], .010); kn = cut(prof, np.abs(y) - top + 6. * (s + .008) ** 2 * .6, .010); put('Lever_Collar', g.mesh(g.full(collar)), M['chrome']); d = fuse(stem, kn, .010); m = g.mesh(g.full(d)); cap = lambda m: ((m.C[:, 2] > .1915) & (np.abs(m.C[:, 1]) < .0165) & (m.C[:, 0] < .004)).astype(int); put('Lever_Knob', m, [M['leather'], M['piano']], cap(m)); add('Lever_Trim', place(box((.0030, .026, .046), [.0215, 0, .172], tilt(-6), .001), P0, R), M['silver_edge']); add('Lever_Unlock', place(box((.0050, .018, .020), [.0205, 0, .181], tilt(-6), .002), P0, R), M['plastic'])


def brake(M):
    P0, R = C.frame([.790, .056, -.010]); g = Grid((-.30, -.022, -.03), (.04, .022, .13), .0019, at=P0, R=R); s, y, h = g.X, g.Y, g.Z; c = np.array([[.02, -.005], [-.05, .012], [-.13, .036], [-.235, .062]]); L = dist(spline(c, 24), s, h); r = .0118 + .0030 * step(-.10, -.20, s); d = np.hypot(np.maximum(L, 0), y * 1.05) - r; put('Handbrake', g.mesh(g.full(d)), M['leather']); e, t = np.array([-.235, 0, .062]), unit(np.array([-.105, 0, .026])); add('Handbrake_Button', [place(m, P0, R) for m in (tube(e - t * .0125, e + t * .022, .0062), )], M['chrome'], 50); add('Handbrake_Ring', place(tube(e + t * .0118, e + t * .0150, .0128), P0, R), M['chrome'], 50)


def tube(a, b, r, k=24): a, b = np.asarray(a, float), np.asarray(b, float); t = unit(b - a); n = unit(np.cross(t, [0, 1., .01])); an = np.linspace(0, 2 * np.pi, k, endpoint=False); e = .0012; return sweep(np.array([a, a + t * e, b - t * e, b]), np.tile(n, (4, 1)), np.stack([np.cos(an), np.sin(an)], -1) * r, scale=np.array([.86, 1, 1, .86]))


def arm(M):
    g = Grid((-1.70, -.09, .36), (-1.34, .09, .70), .0032); x, y, z = g.X, g.Y, g.Z; prof = g.poly('xz', [[-1.352, .600], [-1.372, .662], [-1.60, .668], [-1.632, .640], [-1.628, .598]], [.012, .030, .030, .016, .008]); d = cut(prof, np.abs(y) - .073, .020); d = d + .0042 * bell(z - .618, .0028); m = g.mesh(d); put('Armrest', m, M['cream']); box_ = cut(g.poly('xz', [[-1.372, .53], [-1.372, .600], [-1.622, .600], [-1.668, .53], [-1.690, .37], [-1.372, .37]], .010), np.abs(y) - .070, .010); put('Armrest_Box', g.mesh(box_), M['plastic'])
    # ---- vents and sockets for the back seat
    R = np.array([[.985, 0, -.17], [0, 1, 0], [.17, 0, .985]]); f = Grid((-.012, -.066, -.050), (.020, .066, .050), .0014, at=(-1.688, 0, .470), R=R); a, b, c = f.X, f.Y, f.Z; fr = cut(f.poly('yz', [[-.062, -.046], [.062, -.046], [.062, .046], [-.062, .046]], .008), np.abs(a) - .006, .003); hole = f.poly('yz', [[-.054, .000], [.054, .000], [.054, .038], [-.054, .038]], .004); lou = np.minimum.reduce([cut(np.abs(c - k - a * .3) - .0014, np.abs(a) - .005, .001) for k in (.0085, .0180, .0275)]); d = less(fr, hole, .002); d = np.minimum(d, cut(np.minimum(lou, np.abs(b) - .003), hole)); put('Rear_Vent', f.mesh(f.full(d)), M['plastic']); add('Rear_Vent_Rim', [box((.0030, .114, .0022), np.array([-1.688, 0, .470]) + R @ np.array([-.006, 0, k]), R, .0006) for k in (-.002, .040)], M['silver_edge']); add('Rear_USB', [box((.003, .0125, .0068), np.array([-1.688, 0, .470]) + R @ np.array([-.0060, k, -.024]), R, .002) for k in (-.020, .020)], M['silver_edge']); add('Rear_USB_In', [box((.0036, .0095, .0040), np.array([-1.688, 0, .470]) + R @ np.array([-.0060, k, -.024]), R, .0015) for k in (-.020, .020)], M['vent'])


# ---------------------------------------------------------------- steering wheel (own frame: x right, y up, z towards the driver)
WC = np.array([-.985, DRV - .003, .842]); WZ = unit(np.array([-.905, 0, .425])); WR = np.stack([np.array([0, -1., 0]), unit(np.cross(WZ, [0, 1., 0])), WZ], 1)
if WR[2, 1] < 0: WR[:, 1] *= -1
def ring():
    a = np.linspace(-np.pi / 2, 1.5 * np.pi, 361)[:-1]; p = np.stack([.1720 * np.cos(a), .1720 * np.sin(a)], -1); p[:, 1] = np.maximum(p[:, 1], -.1440); k = 7; w = np.ones(2 * k + 1) / (2 * k + 1); q = np.concatenate([p[-k:], p, p[:k]]); return np.stack([np.convolve(q[:, i], w, 'valid') for i in (0, 1)], -1)
def mir(q): q = np.asarray(q, float); m = (q * [-1, 1])[::-1]; return np.concatenate([q, m[np.abs(m[:, 0]) > 1e-6]])


def wheel(M):
    RING = ring(); at = dict(at=WC, R=WR); g = Grid((-.205, -.175, -.032), (.205, .205, .026), .0023, **at); x, y, z = g.X, g.Y, g.Z; L = g.line('xy', RING[::3], True); ang = np.arctan2(y, np.abs(x)); th = bell(ang - .32, .22); inner = np.hypot(x, y) < .172; d = np.sqrt((L / 1.10) ** 2 + (z / (.96 + .10 * th)) ** 2) - (.0150 + .0018 * th); m = g.mesh(g.full(d)); aa = np.arctan2(m.C[:, 1], np.abs(m.C[:, 0])); put('Wheel_Rim', m, M['leather'])
    ang_ = np.arctan2(RING[:, 1], RING[:, 0]); S = []                                         # stitching round the inside, and the seams
    nr = unit(RING); P = np.c_[RING - nr * .0163, np.full(len(RING), .0010)]; P = resample(P, .001, True)
    for i in range(0, len(P) - 5, 6): a, b = P[i], P[i + 4]; S.append(box((.0011, .0011, np.linalg.norm(b - a)), (a + b) / 2, frame(b - a), .0003))
    add('Wheel_Stitch', [place(m, WC, WR) for m in S], M['stitch'], 0)
    # hub and airbag cover
    g = Grid((-.115, -.105, -.075), (.115, .085, .030), .0022, **at); x, y, z = g.X, g.Y, g.Z; cov = mir([[0, .063], [.052, .060], [.082, .036], [.080, -.006], [.056, -.056], [.030, -.070], [0, -.072]]); c = g.poly('xy', cov, .010); dome = .0145 - 1.35 * (x * x) - 1.2 * (y + .005) ** 2; d = cut(cut(c, z - dome, .010), -.012 - z, .004); r = np.hypot(x, y - .004); d = d + .0011 * bell(r - .0265, .0014); put('Wheel_Airbag', g.mesh(g.full(d)), M['soft_black']); add('Wheel_Badge', place(revolve_z([(0, .0152), (.0222, .0146), (.0238, .0136), (.0242, .0115)]), WC + WR @ np.array([0, .004, 0]), WR), M['piano'], 40); add('Wheel_Badge_Ring', place(revolve_z([(.0232, .0128), (.0238, .0150), (.0252, .0148), (.0258, .0120)]), WC + WR @ np.array([0, .004, 0]), WR), M['chrome'], 40)
    back = cut(g.poly('xy', mir([[0, .056], [.05, .054], [.074, .030], [.070, -.010], [.045, -.055], [0, -.066]]), .012), np.abs(z + .035) - .027, .008); put('Wheel_Hub', g.mesh(g.full(back)), M['plastic'])
    # spokes: satin frames with gloss pads
    g = Grid((-.185, -.160, -.026), (.185, .060, .018), .0021, **at); x, y, z = g.X, g.Y, g.Z; ax = np.abs(x); q = lambda p, r=.006: sdf_(p, r, ax, y); arm_ = q([[.070, .043], [.110, .040], [.162, .024], [.166, -.010], [.160, -.026], [.118, -.030], [.086, -.030], [.066, -.044]], .008); pad = q([[.084, .034], [.108, .032], [.148, .019], [.1535, .004], [.146, -.010], [.110, -.0155], [.0835, -.014]], .007); low = q([[.052, -.040], [.079, -.026], [.062, -.090], [.044, -.140], [.012, -.146], [-.02, -.146], [-.02, -.130], [.010, -.130], [.030, -.118]], .008); low2 = q([[.050, -.050], [.031, -.112], [.012, -.128], [-.02, -.128], [-.02, -.05]], .006)
    zt = .0060 - .9 * np.maximum(ax - .09, 0) ** 1.6 * 1.2 - .012 * step(-.05, -.14, y); sp = np.minimum(arm_, low); sil = cut(cut(less(sp, pad, .0015), z - zt, .0035), zt - .016 - z, .002); put('Wheel_Spokes', g.mesh(g.full(sil)), M['silver_edge']); gl = cut(np.minimum(pad - .0004, less(low2, low, 0)), np.abs(z - zt + .0075 + .004 * (y < -.03)) - .0062, .002); lines = np.minimum(np.minimum(np.abs(ax - .104 - .02 * y), np.abs(ax - .131)), np.where((ax > .104) & (ax < .131), np.abs(y - .0095), 9)); gl = gl + .0010 * bell(lines, .0010) * (pad < -.002); put('Wheel_Pads', g.mesh(g.full(gl)), M['piano'])
    K = []; zz = .0044
    for s in (-1, 1):
        for u, v, a, b in ((.117, .018, .008, .0014), (.117, .0008, .008, .0014), (.0945, .017, .0014, .006), (.0945, .001, .006, .0014), (.141, .013, .0014, .0055), (.141, -.001, .0045, .0014)): K.append(box((a, b, .0006), [s * u, v, zz - 1.08 * max(u - .09, 0) ** 1.6 + .0001], np.eye(3), .0002))
    add('Wheel_Marks', [place(m, WC, WR) for m in K], M['ink'], 0)
    # column cover and stalks
    g = Grid((-.075, -.080, -.29), (.075, .060, -.050), .0032, **at); x, y, z = g.X, g.Y, g.Z; d = cut(g.poly('xy', mir([[0, .046], [.046, .042], [.058, .012], [.052, -.038], [.030, -.062], [0, -.066]]), .014), np.abs(z + .17) - .118, .012); d = d + .0030 * bell(y - .004, .0020); put('Column', g.mesh(g.full(d)), M['plastic']); g = Grid((-.185, -.025, -.115), (.185, .040, -.060), .0022, **at); x, y, z = g.X, g.Y, g.Z; ax = np.abs(x); d = np.sqrt((y - .012 - .10 * np.maximum(ax - .05, 0)) ** 2 * (1 + .9 * step(.09, .14, ax)) + ((z + .085) * 1.25) ** 2) - (.0078 + .0045 * step(.085, .125, ax)); d = cut(d, ax - .170, .004); d = cut(d, .045 - ax); put('Stalks', g.mesh(g.full(d)), M['plastic']); add('Stalk_Marks', [place(box((a, .0014, .0010), [s * u, .0225 + .1 * (u - .125), -.0755], np.eye(3), .0003), WC, WR) for s in (-1, 1) for u, a in ((.118, .008), (.135, .004), (.150, .006))], M['ink'], 0)


def sdf_(p, r, A, B): f = sdf2; A, B = np.broadcast_arrays(A, B); return f(fillet(np.asarray(p, float), r, 5), A.ravel(), B.ravel()).reshape(A.shape).astype(T)


def pedals(M):
    P = []; R = tilt(38); rub = []
    for y0, w, h, x0, z0 in ((-.330, .085, .055, -.560, .520), (-.455, .050, .115, -.545, .470)):
        g = Grid((-.02, -.06, -.075), (.02, .06, .075), .0020, at=(x0, y0, z0), R=np.array([[-.80, 0, .60], [0, 1, 0], [.60, 0, .80]])); a, b, c = g.X, g.Y, g.Z; d = cut(g.poly('yz', [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]], .008), np.abs(a) - .006, .003); u, v = (b + c) / 1.414, (b - c) / 1.414; d = d - .0014 * (np.maximum(np.cos(u * 2 * np.pi / .011), 0) * np.maximum(np.cos(v * 2 * np.pi / .011), 0) > .35) * (a > 0); put('Pedal_%d' % (w < .06), g.mesh(g.full(d)), M['mat_']); P.append(box((.016, .022, .26), [x0 + .055, y0, z0 + .13], np.array([[.93, 0, .36], [0, 1, 0], [-.36, 0, .93]]), .004))
    add('Pedal_Arms', P, M['plastic']); add('Foot_Rest', box((.012, .075, .20), [-.530, -.175, .450], np.array([[.80, 0, .60], [0, 1, 0], [-.60, 0, .80]]), .004), M['mat_'])


def build(M): console(M); wheel(M); pedals(M)
