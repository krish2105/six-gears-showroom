"""Dashboard: soft top with a hood over the instruments, champagne band, gloss black island with vents and screens, soft middle, cream lower part.
Outlines are (y, z) as seen from the back seat; y points to the car's left, the driver sits on the right (y < 0)."""
from kit import *
from soft import *

DRV = -.362                                                                                  # middle of the driver
def px(q): q = np.asarray(q, float); return np.c_[(632 - q[:, 0]) * .00110, .905 - (q[:, 1] - 245) * .00120]          # a sketch grid of 1.1 x 1.2 mm


def face(y, z, lean=.26): return -.742 + .078 * (np.abs(y) / .68) ** 2.3 + (z - .90) * lean     # how far forward the panel is
BAND_OUT = px([(14, 168), (760, 163), (800, 158), (1090, 158), (1125, 176), (1246, 204), (1250, 236), (1206, 304), (1110, 303), (1060, 325), (512, 325), (424, 286), (330, 268), (22, 250)])
BAND_IN = px([(34, 184), (742, 184), (785, 172), (1092, 172), (1120, 192), (1230, 218), (1233, 236), (1194, 288), (1112, 287), (1060, 306), (522, 306), (436, 266), (338, 249), (42, 231)])
VENT_L = px([(38, 189), (170, 190), (182, 234), (62, 229), (38, 206)]); VENT_R = px([(1112, 207), (1226, 226), (1228, 238), (1200, 281), (1112, 275)])
CLUS = np.array([[.176, -.036], [.166, .040], [.112, .073], [-.112, .073], [-.166, .034], [-.170, -.030], [-.150, -.046], [.160, -.046]]) + [DRV + .008, .912]   # opening for the instruments
MID = px([(16, 246), (330, 262), (424, 280), (512, 319), (1060, 319), (1110, 298), (1206, 299), (1250, 240), (1254, 318), (1120, 330), (842, 350), (768, 392), (730, 402), (536, 402), (506, 390), (360, 326), (20, 302)])
CVENT = px([(511, 341), (763, 341), (757, 386), (738, 396), (530, 396), (516, 386)]); CV = [px([(531, 350), (632, 350), (632, 385), (538, 385)]), px([(643, 350), (742, 350), (735, 385), (643, 385)])]
LOW = px([(16, 296), (360, 320), (506, 384), (536, 398), (730, 398), (768, 386), (842, 344), (1120, 324), (1254, 312), (1250, 372), (1180, 420), (1000, 446), (760, 446), (744, 430), (520, 430), (506, 440), (150, 440), (40, 420), (12, 370)])
GLOVE = px([(64, 312), (356, 334), (432, 366), (470, 424), (440, 434), (150, 432), (112, 408)]); LATCH = px([(314, 352), (398, 362), (404, 384), (322, 376)])


def hood(y): return step(.300, .150, np.abs(y - DRV - .008))
def slats(g, poly, n, depth=.030, front=0., th=.0016, face_=face, tip=.0045):
    """Louvres that follow the panel, a middle rib and a small bright slider."""
    y, z, x = g.Y, g.Z, g.X; lo, hi = poly.min(0), poly.max(0); X = face_(y, z); d = np.full(1, 9., T); inside = g.poly('yz', inset(poly, .002))
    for k in range(n): zc = lo[1] + (hi[1] - lo[1]) * (k + .55) / n; tilt_ = (x - X - .012) * -.22; q = cut(np.abs(z - zc - tilt_) - th, np.abs(x - X - .013) - .010, .0012); d = np.minimum(d, q)
    ribs = [np.abs(y - (lo[0] + (hi[0] - lo[0]) * f)) - .0011 for f in np.linspace(.14, .86, 6)]; r = cut(np.minimum.reduce(ribs), np.abs(x - X - .030) - .006, .0006); return cut(np.minimum(d, r), inside, 0)


def rim(poly, w): return np.asarray(poly), inset(poly, w)


def build(M):
    # ---- soft top
    g = Grid((-.86, -.72, .930), (-.28, .72, 1.075), .0034); x, y, z = g.X, g.Y, g.Z; h = hood(y); edge = face(y, 1.0) - .014 - .040 * h; top = 1.008 - .020 * (np.abs(y) / .7) ** 3 + .040 * h * step(-.44, -.62, x) + .006 * bell(x + .55, .15); bot = .981 + .026 * h - .018 * (np.abs(y) / .7) ** 6; d = cut(cut(z - top, edge - x, .015), bot - z, .006); d = cut(d, np.abs(y) - .700, .012); d = cut(d, x + .300 + .10 * (np.abs(y) / .7) ** 2, .004)
    seam = np.abs(x - (edge + .055 + .05 * h)); d = d + .0016 * bell(seam, .0022) * (z > top - .02)
    dv = cut(np.abs(np.abs(y) - .585) - .062, np.abs(x + .435) - .014, .004); d = less(d, cut(dv, .985 - z), .002); dw = cut(np.abs(y) - .50, np.abs(x + .368) - .010, .004); d = less(d, cut(dw, .985 - z), .002)
    m = g.mesh(d); put('Dash_Top', m.drop(lambda C: (C[:, 2] < .985) & (C[:, 0] > -.70)), M['soft_black']); S = []
    for s in (-1, 1): S += [box((.0022, .118, .010), [-.435 + .0055 * (k - 2), s * .585, .986], np.eye(3), .0006) for k in range(5)]
    S += [box((.018, .0024, .010), [-.368, t, .986], np.eye(3), .0006) for t in np.linspace(-.49, .49, 90)]; S += [box((.034, .130, .004), [-.435, s * .585, .9785], np.eye(3), .0004) for s in (-1, 1)] + [box((.026, 1.01, .004), [-.368, 0, .9785], np.eye(3), .0004)]; add('Dash_Demist', S, M['vent'], 40)
    # ---- gloss black island, with holes
    g = Grid((-.80, -.71, .79), (-.60, .72, 1.02), .0028); x, y, z = g.X, g.Y, g.Z; X = face(y, z); isl = g.poly('yz', np.asarray(BAND_IN), .0) - .004; d = cut(cut(isl, X - x, .0015), x - X - .040, .001); holes = np.minimum(g.poly('yz', VENT_L, .006), g.poly('yz', VENT_R, .006)); d = less(d, holes, .0030); d = less(d, g.poly('yz', CLUS, .014), .004); m = g.mesh(d); put('Dash_Island', m.drop(lambda C: C[:, 0] > face(C[:, 1], C[:, 2]) + .036), M['piano'])
    ring = less(g.poly('yz', BAND_OUT, .010), g.poly('yz', BAND_IN, .010), .0); under = cut(np.abs(y - DRV - .008) - .205, .930 - z, .02); ring = less(ring, under, .004); ring = np.maximum(ring, z - (.992 - .020 * (np.abs(y) / .7) ** 3)); d = cut(cut(ring, X - .0065 - x, .0034), x - X - .030, .001); m = g.mesh(d); put('Dash_Band', m.drop(lambda C: C[:, 0] > face(C[:, 1], C[:, 2]) + .024), M['decor'])
    L = resample(inset(np.asarray(fillet(BAND_IN, .010, 5)), -.0002), .006, True); keep = ~((np.abs(L[:, 0] - DRV - .008) < .212) & (L[:, 1] > .925)); i0 = int(np.argmax(keep & ~np.roll(keep, 1))); L = np.roll(L, -i0, 0)[:keep.sum()]; P = np.c_[face(L[:, 0], L[:, 1]) - .0055, L]; add('Dash_Band_Line', bar(P, np.tile([-1., 0, .26], (len(P), 1)), .0026, .0040, .0010), M['silver_edge'], 50)
    # ---- vents at both ends
    for n, poly in (('L', VENT_L), ('R', VENT_R)):
        lo, hi = poly.min(0) - .012, poly.max(0) + .012; q = Grid((-.76, lo[0], lo[1]), (-.60, hi[0], hi[1]), .0013); d = slats(q, poly, 5); put('Vent_Slats_' + n, q.mesh(q.full(d)), M['plastic']); Xq = face(q.Y, q.Z); a = q.poly('yz', poly, .006); b = q.poly('yz', inset(poly, .0028), .005); put('Vent_Rim_' + n, q.mesh(q.full(cut(less(a - .0002, b, .0006), np.abs(q.X - Xq - .001) - .0022, .0010))), M['silver_edge']); c = poly.mean(0); xc = float(face(c[0], c[1])); add('Vent_Slider_' + n, box((.008, .050, .0070), [xc + .001, c[0], c[1] + .001], np.eye(3), .0028), M['chrome'])
        add('Vent_Back_' + n, plate_at(poly, .036), M['vent'])
    # ---- soft middle with the two central vents
    g = Grid((-.83, -.72, .70), (-.55, .72, .925), .0032); x, y, z = g.X, g.Y, g.Z; X = face(y, z, .10) - .020 - .010 * bell(z - (.855 - .055 * step(.30, .10, np.abs(y))), .045); d = cut(cut(g.poly('yz', MID, .012), X - x, .013), x + .60, .002); fr = g.poly('yz', CVENT, .008); d = less(d, cut(fr, x - X - .032), .003); d = cut(d, np.abs(y) - .692, .010); m = g.mesh(d); put('Dash_Middle', m.drop(lambda C: C[:, 0] > -.62), M['soft_black'])
    fc = lambda y, z: face(y, z, .10) - .020
    q = Grid((-.80, -.155, .715), (-.70, .145, .800), .0014); Xq = fc(q.Y, q.Z); fr = q.poly('yz', CVENT, .008); hole = np.minimum(q.poly('yz', CV[0], .004), q.poly('yz', CV[1], .004)); d = less(cut(cut(fr - .0004, Xq - .0070 - q.X, .0022), q.X - Xq - .030, .001), hole, .0030); put('Centre_Vent_Frame', q.mesh(q.full(d)), M['dash_grey']); add('Centre_Vent_Back', plate_at(CVENT, .028, fc), M['vent'])
    for i, p in enumerate(CV): lo, hi = p.min(0) - .01, p.max(0) + .01; q = Grid((-.80, lo[0], lo[1]), (-.70, hi[0], hi[1]), .0013); put(f'Centre_Vent_Slats_{i}', q.mesh(q.full(slats(q, p, 4, face_=fc))), M['plastic']); c = p.mean(0); add(f'Centre_Vent_Slider_{i}', box((.008, .042, .0065), [float(fc(c[0], c[1])) + .001, c[0], c[1]], np.eye(3), .0026), M['chrome'])
    # ---- cream lower part, glovebox, light switch
    g = Grid((-.80, -.72, .635), (-.44, .72, .885), .0032); x, y, z = g.X, g.Y, g.Z; fl = lambda y, z: face(y, .80, 0) + .004 + .50 * np.maximum(0, .80 - z) - .012 * bell(z - .76, .05); X = fl(y, z); low = g.poly('yz', LOW, .014); d = cut(cut(low, X - x, .010), x - X - .05, .004); G_ = g.poly('yz', GLOVE, .012); d = d + .0048 * bell(G_, .0022); la = g.poly('yz', LATCH, .004); d = np.maximum(d, -cut(la, x - X - .010, 0)); sw = g.poly('yz', px([(1078, 352), (1190, 342), (1206, 366), (1172, 402), (1092, 408)]), .010); d = d + .0030 * bell(sw, .0020); m = g.mesh(d); put('Dash_Lower', m.drop(lambda C: C[:, 0] > fl(C[:, 1], C[:, 2]) + .03), M['cream'])
    lc = LATCH.mean(0); q = Grid((-.80, LATCH[:, 0].min(), LATCH[:, 1].min()), (-.60, LATCH[:, 0].max(), LATCH[:, 1].max()), .0016); Xq = fl(q.Y, q.Z); put('Glove_Latch', q.mesh(q.full(cut(cut(q.poly('yz', inset(LATCH, .0025), .004), Xq - .001 + .006 * step(.012, -.012, q.Z - lc[1]) - q.X, .002), q.X - Xq - .014, .001))), M['cream'])
    c = px([(1150, 374)])[0]; xc = float(fl(c[0], c[1])); n = unit(np.array([-1., 0, .42])); R = frame(n); add('Light_Switch', [place(revolve_z([(.0, .0145), (.0150, .0145), (.0165, .0125), (.0170, .0), (.0265, -.0005), (.0285, -.003), (.0290, -.012)]), [xc, c[0], c[1]], R), place(box((.036, .0075, .0110), [0, 0, .0175], np.eye(3), .0030), [xc, c[0], c[1]], R)], M['plastic'], 40); add('Light_Switch_Rim', place(revolve_z([(.0290, -.003), (.0300, .0005), (.0312, -.003)]), [xc, c[0], c[1]], R), M['silver_edge'], 50); c = px([(1098, 374)])[0]; add('Light_Dimmer', box((.008, .020, .026), [float(fl(c[0], c[1])) + .001, c[0], c[1]], tilt(-22), .002), M['plastic'])
    # ---- screens: flat glass with its own coordinates so the page can draw on it
    sheet('Screen_Main', M['screen_main'], (.122, -.122), (.8345, .9775), lambda y, z: face(np.zeros_like(y), z) - .0012)
    y0 = DRV + .008; back = lambda y, z: -.700 + (z - .912) * .30; q = Grid((-.775, y0 - .20, .850), (-.655, y0 + .20, .998), .0024); a, b = q.poly('yz', CLUS, .014), q.poly('yz', (CLUS - [y0, .912]) * [.90, .86] + [y0, .911], .012); t = np.clip((q.X - (-.752)) / .055, 0, 1); d = np.abs(a + .018 * t) - .0016; d = cut(d, cut(face(q.Y, q.Z) - .004 - q.X, q.X - back(q.Y, q.Z) - .002, .0), .001); put('Cluster_Shroud', q.mesh(q.full(d)), M['vent']); L = fillet(CLUS, .014, 5); L = resample(L, .006, True); P = np.c_[face(L[:, 0], L[:, 1]) - .0035, L]; add('Cluster_Rim', bar(P, np.tile([-1., 0, .26], (len(P), 1)), .0036, .0050, .0014, True), M['silver_edge'], 50)
    sheet('Screen_Cluster', M['screen_cluster'], (y0 + .172, y0 - .172), (.858, .986), back, CLUS)
    b = Grid((-.79, y0 - .29, .930), (-.60, y0 + .27, 1.02), .003); h = hood(b.Y); arch = .982 ; e = face(b.Y, 1.0) - .010 - .034 * h; d = cut(cut(b.Z - np.minimum(1.010 + .020 * h, .997 - .020 * (np.abs(b.Y) / .7) ** 3 + .040 * h * step(-.44, -.62, b.X)), (.984 - .004 * h) - b.Z, .004), e - b.X, .006); d = cut(cut(d, np.abs(b.Y - y0) - .262, .004), b.X + .640, .002); put('Hood_Under', b.mesh(b.full(d)), M['piano'])


def revolve_z(prof, seg=40):
    a = np.linspace(0, 2 * np.pi, seg, endpoint=False); P = np.concatenate([np.c_[r * np.cos(a), r * np.sin(a), np.full(seg, z)] for r, z in prof]); n = len(prof); F = [(j * seg + i, (j + 1) * seg + i, (j + 1) * seg + (i + 1) % seg, j * seg + (i + 1) % seg) for j in range(n - 1) for i in range(seg)]; return Mesh(P, F)


def plate_at(poly, back, fc=face):
    p = np.asarray(poly); return Mesh(np.c_[fc(p[:, 0], p[:, 1]) + back, p], [tuple(range(len(p)))[::1]])


def sheet(name, mat, ys, zs, X, clip=None, nu=24, nv=14):
    """A glass pane whose uv runs 0..1 from its left to its right as the driver sees it, bottom to top."""
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); y = ys[0] + (ys[1] - ys[0]) * u; z = zs[0] + (zs[1] - zs[0]) * v; P = np.stack([X(y, z), y, z], -1).reshape(-1, 3); F = [(j * nu + i, j * nu + i + 1, (j + 1) * nu + i + 1, (j + 1) * nu + i) for j in range(nv - 1) for i in range(nu - 1)]
    me = bpy.data.meshes.new(name); me.from_pydata(P.tolist(), [], F); me.materials.append(mat); me.polygons.foreach_set('use_smooth', np.ones(len(F), bool)); l = me.uv_layers.new(name='screen'); UV = np.stack([u, v], -1).reshape(-1, 2); l.data.foreach_set('uv', UV[np.array(F).ravel()].astype(np.float32).ravel()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
