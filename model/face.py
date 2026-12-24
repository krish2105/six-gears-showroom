"""The face of December 2026 on the same body: gloss band, corner pieces in body colour, square fog lamps, diamond mesh, new tail-light graphics, black rear band and two-tone wheels.
Drawn by eye: positions are read off straight-on views and laid onto our own surfaces."""
from kit import *
import body as K, back
from body import B, SMAX
from cuts import A, RMAX, r_at
from tail import I, O
from wheel import HUB, HUB2, STEER, SPIN, turn, curve, RING
from lamp import wall, rounded

FRONT, REAR = (6.6517, 1.1609, 12370.8, 3031.7, 1324.9, -.0119, 1), (-6.7807, .7175, 8880.3, 2855.9, 2146.3, -.0104, -1)                   # where the viewer stands
def seen(c, X): X = np.asarray(X); D = (c[0] - X[..., 0]) * c[6]; return np.stack([c[3] + c[2] * (X[..., 1] * c[6] - c[5]) / D, c[4] + c[2] * (c[1] - X[..., 2]) / D], -1)
def F(q): q = np.array(q, float)[:, :2]; q[:, 0] = np.where(q[:, 0] < 330, 330 - (330 - q[:, 0]) * .741, q[:, 0]); return q * 1.09375 + [1290, 2520]      # our shell turns the corner a little earlier
RL = lambda q: np.asarray(q, float)[:, :2] * 1.09375 + [850, 1350]
RO = lambda q: RL(np.array(q, float)[:, :2] * [.82, 1] + [72.4, 0])                                                                   # the hook stays on the part that faces backwards
RB = lambda q: np.asarray(q, float)[:, :2] * 1.09375 + [850, 2500]


class On:
    """From a place in the view to a place on a surface P(u, v)."""
    def __init__(self, S, cam, u, v, flip=False): self.S, self.cam, self.flip = S, cam, flip; self.g = np.stack(np.meshgrid(u, v, indexing='ij'), -1).reshape(-1, 2); self.I = self.see(self.g); self.h = (u[1] - u[0], v[1] - v[0])
    def see(self, g): X = self.S.P(g[:, 0], g[:, 1]); return seen(self.cam, X * [1, -1, 1] if self.flip else X)
    def __call__(self, px):
        px = np.atleast_2d(px); q = self.g[np.argmin(((px[:, None] - self.I[None]) ** 2).sum(-1), 1)].astype(float)
        for _ in range(6):
            e = 1e-3; f = self.see(q); a, b = (self.see(q + [e, 0]) - f) / e, (self.see(q + [0, e]) - f) / e; d = px - f; det = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]; s = np.stack([(d[:, 0] * b[:, 1] - d[:, 1] * b[:, 0]) / det, (a[:, 0] * d[:, 1] - a[:, 1] * d[:, 0]) / det], -1); q = q + np.clip(s, -.02, .02)
        return q


def corner(q, r, n=5):
    """Round each corner of an outline by its own radius (third number of every point)."""
    q = np.asarray(q, float); o = []
    for i in range(len(q)):
        p, a, b = q[i], q[i - 1], q[(i + 1) % len(q)]; u, v = unit(a - p), unit(b - p); rr = r[i]
        if rr <= 0: o.append(p); continue
        c = np.clip((u * v).sum(), -1, 1); d = min(rr / max(math.tan(math.acos(c) / 2), .05), .45 * min(np.linalg.norm(a - p), np.linalg.norm(b - p))); s, e = p + u * d, p + v * d; t = np.linspace(0, 1, n)[:, None]; o += list((1 - t) ** 2 * s + 2 * t * (1 - t) * p + t ** 2 * e)
    return np.array(o)


def rail(S, q, w, h, off, closed=False, r=None, step=.004, tilt=0., ends=False):
    """A bar of constant width along a line on a surface."""
    q = resample(np.asarray(q, float), step, closed); P, n = S.P(q[:, 0], q[:, 1]), S.N(q[:, 0], q[:, 1]); n = unit(n + [0, 0, tilt]); sc = None
    if ends: t = np.linspace(0, 1, len(q)); k = np.clip(np.minimum(t, 1 - t) / .16, .12, 1); sc = np.stack([k, np.ones(len(q))], -1)
    return bar(P + n * off, n, w, h, r, closed, sc)


def build(M):
    kw = dict(P=B.P, N=B.N); at = On(B, FRONT, np.linspace(1.55, SMAX, 150), np.linspace(.22, .62, 60)); L = lambda q: at(F(q)); mid = lambda q: np.vstack([q, [[SMAX, q[-1, 1]]]]); rad = lambda q: np.array([p[2] if len(p) > 2 else 0 for p in q]) * 1.
    # ---- outlines: the corner piece in body colour, the dark recess in it, the opening in the middle
    c_out = [(126, 112, .030), (330, 128, .05), (480, 166, .06), (585, 216, .05), (688, 297, 0)]; c_top = [(480, 279, .02), (404, 262, 0), (326, 163, .004), (182, 137, .012)]; c_side = [(163, 210, .02), (145, 447, .010), (236, 477, .012), (388, 386, .030)]; c_low = [(560, 393, .02), (692, 402, 0), (478, 532, .02), (372, 587, .010)]; c_foot = [(240, 562, .05), (122, 498, .045), (98, 390, .05)]
    piece = c_out + c_top + c_side + c_low + c_foot; C = corner(L(piece), rad(piece)); open_top, open_low = mid(L([(850, 306), (1055, 303), (1220, 303), (1500, 303)])), mid(L([(560, 592), (700, 594), (1000, 596), (1500, 597)]))
    out = np.concatenate([corner(L(c_foot[::-1] + []), [0, 0, 0]), ]); left = c_low[-1:] + c_foot + c_out; q = corner(L(left), rad(left)); hole = np.concatenate([open_top[::-1], q[::-1], open_low])
    add('Face_Band', panel(loops=[np.concatenate([K.mask_out[::-1], K.lip_top[1:], hole[::-1]])], gap=.0025, step=.006, centre=SMAX, off=-.0025, hem=.016, r=.003, **kw), M['gloss'])
    add('Face_Corner', panel(loops=[C], gap=.0022, step=.0055, edge=.003, off=.0010, hem=.020, r=.0034, **kw), M['paint'])
    # ---- the recess: ribbed above and below, a gloss bar with the lamp across it
    rec = [(182, 137), (326, 163), (404, 262), (480, 279), (690, 297), (692, 402), (560, 393), (388, 386), (236, 477), (145, 447), (163, 210)]; add('Face_Recess', panel(loops=[L(rec)], gap=-.004, step=.010, hem=0, off=-.030, **kw), M['dark'])
    blade = [(164, 206, 0), (404, 262, .01), (480, 279, .02), (600, 288, 0), (694, 297, 0), (694, 402, 0), (560, 392, 0), (388, 384, .02), (152, 330, 0)]; add('Face_Blade', panel(loops=[corner(L(blade), rad(blade))], gap=.001, step=.006, off=-.0095, hem=.016, r=.003, **kw), M['piano'])
    add('Face_Upper_Pad', panel(loops=[L([(184, 139), (322, 164), (396, 254), (172, 202)])], gap=.002, step=.007, off=-.0145, hem=.012, r=.002, **kw), M['satin']); add('Face_Upper_Edge', both(rail(B, L([(326, 165), (362, 207), (400, 256)]), .0022, .006, -.004, r=.0008)), M['chrome'])
    add('Face_Ribs', [both(rail(B, L([(xa, y), (xb, y + 8)]), .0036, .012, -.016, r=.001)) for y, xa, xb in ((352, 156, 402), (374, 155, 372), (396, 154, 336), (418, 153, 298), (438, 152, 262), (456, 165, 236))], M['satin'])
    s0 = L([(262, 190)])[0]; add('Face_Sensor', both(rail(B, [s0 + .0088 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * np.pi, 32, endpoint=False)], .0016, .004, -.0135, True, r=.0006, step=.002)), M['satin']); add('Face_Sensor_Eye', panel(loops=[np.array([s0 + .0078 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * np.pi, 28, endpoint=False)])], gap=0, step=.004, off=-.0125, hem=.004, r=.001, **kw), M['grey'])
    # ---- the square lamp: chrome rim, a bowl, a clear cover
    c0 = L([(250, 286)])[0]; sq = lambda w, h, r: rbox(w, h, r, 6) + c0; add('Face_Fog_Rim', panel(loops=[sq(.054, .047, .013), sq(.0465, .0395, .0105)[::1]], gap=0., step=.003, edge=.002, off=-.0040, hem=.010, r=.0012, **kw), M['chrome'])
    o = even(sq(.047, .040, .011), .0024); add('Face_Fog_Bowl', both(wall(o, -.0045, -.030, .012)), M['reflector']); add('Face_Fog_Back', panel(loops=[inset(o, .010)], gap=0., step=.005, hem=0, off=-.0295, **kw), M['reflector']); X, N_ = B.P(*c0), B.N(*c0)
    add('Face_Fog_Lens', [both(rail(B, [c0 + [-.0145, dz], c0 + [.0145, dz]], .0092, .008, -.0215, r=.003, step=.003)) for dz in (-.0068, .0068)], M['frost']); add('Face_Fog_Cover', panel(loops=[o], gap=.0006, step=.005, hem=.002, r=.0008, off=-.0036, **kw), M['clear'])
    # ---- diamonds: closed and sunken at the sides, open in the middle
    zz = np.linspace(1.75, SMAX, 400); yy = B.P(zz, np.full(400, .39))[:, 1]; S_of = lambda y: np.interp(y, yy, zz); a, b = .0730, .0480; zc = float(B.P(*L([(692, 402)])[0])[2]); lo, hi = open_low[:, 1].min() - .012, .455; Pd = lambda y, z, off: B.P(np.atleast_1d(S_of(-abs(y))), np.atleast_1d(np.clip(z, lo, hi)), off=off)[0] * [1, 1 if y <= 0 else -1, 1]
    V, Fa, bars = [], [], []
    for i in range(-16, 17):
        for j in range(-7, 5):
            if (i + j) % 2: continue
            y, z = i * a / 2, zc + j * b / 2
            if abs(y) > .60 or z - b / 2 > hi or z + b / 2 < lo: continue
            lim = float(np.interp(z, [.25, .31, .35, .37, .40, .45], [.60, .545, .475, .43, .50, .55]))
            if abs(y) > lim + .05: continue
            c = [(y - a / 2, z), (y, z + b / 2), (y + a / 2, z), (y, z - b / 2)]; E = [Pd(*q, -.016) for q in c]
            if abs(y) > .225:
                m = Pd(y, z, -.036); n = len(V); V += E + [m]; Fa += [(n + k, n + (k + 1) % 4, n + 4) for k in range(4)]; bars += [(E[k], E[(k + 1) % 4], .0030) for k in range(4)]
            else: bars += [(E[k], E[(k + 1) % 4], .0052) for k in range(4)]
    m = Mesh(np.array(V), Fa); nn = np.cross(m.P[[f[1] for f in Fa]] - m.P[[f[0] for f in Fa]], m.P[[f[2] for f in Fa]] - m.P[[f[0] for f in Fa]]); m.F = [f if n_[0] > 0 else f[::-1] for f, n_ in zip(Fa, nn)]; add('Face_Diamonds', m, M['piano'], 0)
    done, L2 = set(), []
    for p, q, w in bars:
        k = tuple(sorted((tuple(np.round(p, 3)), tuple(np.round(q, 3)))))
        if k in done: continue
        done.add(k); n = unit(np.array([1., .35 * (p[1] + q[1]) / 1.0, 0])); L2.append(bar(np.array([p, q]), np.array([n, n]), w, .013 if w > .004 else .007, .0008, k=2))
    add('Face_Mesh', L2, M['gloss'], 40)
    add('Face_Shutter', [box((.004, .52, .0045), [.800, 0, z], np.eye(3), .0008) for z in np.arange(.285, .445, .0125)], M['smoke'])
    # ---- the step above the lip and one bright line along it
    low = K.lip_top[np.linspace(0, len(K.lip_top) - 1, 90).astype(int)]; low = low[low[:, 0] > 1.72]; add('Face_Step', both(rail(B, low + [0, .024], .0030, .006, .0002, r=.001)), M['piano']); add('Face_Chrome', both(rail(B, low + [0, .0085], .0115, .009, .0004, r=.0034, tilt=.15)), M['chrome'])
    add('Face_Grille_Bar', both(rail(B, L([(1062, 262), (1130, 262), (1500, 262)]), .030, .010, .0, r=.003)), M['gloss'])
    # ---- tail lamps: smoked, with a red hook at the corner and a bar running inwards
    u = np.linspace(float(r_at(-3.10)), float(r_at(-3.499)) + .10, 90); outer = On(O, REAR, u, np.linspace(.80, 1., 40), True); inner = On(I, REAR, np.linspace(-.62, -.30, 60), np.linspace(.80, 1., 40), True); OL, IL = lambda q: outer(RO(q)), lambda q: inner(RL(q))
    def field(name, S, q, off, mat, r=.004, hem=.012, rr=.002, step=.005): return add(name, panel(S.P, S.N, [corner(q, [r] * len(q))], gap=0., step=step, edge=.0025, off=off, hem=hem, r=rr), mat)
    hook = [(104, 152), (128, 150), (152, 212), (180, 250), (222, 262), (402, 262), (402, 303), (92, 303), (90, 232)]; field('Face_Tail_Hook', O, OL(hook), -.006, M['bright'], .003); field('Face_Tail_Drop', O, OL([(94, 316), (160, 316), (138, 350), (112, 376), (97, 370)]), -.006, M['bright'], .002)
    field('Face_Tail_Red_Outer', O, OL([(84, 140), (142, 136), (172, 214), (202, 246), (404, 247), (404, 316), (86, 316)]), -.012, M['tail_red'], .003); field('Face_Tail_Bar_Inner', I, IL([(440, 265), (700, 265), (862, 266), (866, 274), (822, 297), (440, 302)]), -.006, M['bright'], .0025); field('Face_Tail_Red_Inner', I, IL([(436, 250), (870, 252), (884, 274), (832, 312), (436, 318)]), -.012, M['tail_red'], .003)
    field('Face_Tail_Shade_Outer', O, OL([(168, 128), (404, 124), (404, 240), (210, 238), (182, 208)]), -.018, M['tail_smoke']); field('Face_Tail_Shade_Inner', I, IL([(436, 122), (740, 130), (846, 158), (920, 226), (880, 244), (436, 242)]), -.018, M['tail_smoke'])
    for y0, y1, xr in ((322, 364, 760), (372, 410, 640), (418, 444, 540)): field(f'Face_Tail_Rib_{y0}_Outer', O, OL([(150 if y0 < 330 else 118, y0), (404, y0), (404, y1), (128, y1)]), -.013, M['turn' if y0 < 330 else 'tail_grey'], .002); field(f'Face_Tail_Rib_{y0}_Inner', I, IL([(436, y0), (xr, y0), (xr - 100, y1), (436, y1)]), -.013, M['back_lamp' if y0 < 330 else 'tail_grey'], .002)
    for i in range(4): x = 640 + i * 58; add(f'Face_Tail_Dash_{i}_Inner', both(rail(I, IL([(x, 214 - i * 1), (x + 38, 188 + i * 3)]), .0050, .006, -.010, r=.0015, step=.003, ends=True)), M['reflector'])
    # ---- rear band across the bumper, reflectors, diamonds in relief
    v = np.linspace(.34, .60, 60); band = On(A, REAR, np.linspace(float(r_at(-3.05)), RMAX, 260), v, True); BL = lambda q: band(RB(q)); skb = dict(P=A.P, N=A.N); midr = lambda q: np.vstack([q, [[RMAX, q[-1, 1]]]])
    add('Face_Rear_Band', panel(loops=[back.val_loop], gap=.0015, step=.009, off=-.0030, centre=RMAX, hem=.06, r=.004, **skb), M['gloss']); q = [(80, 336, .006), (230, 348, 0), (440, 356, 0), (522, 356, .003), (436, 428, .006), (300, 428, 0), (190, 418, 0), (82, 402, .006)]
    add('Face_Rear_Reflector', panel(loops=[corner(BL(q), rad(q))], gap=0, step=.007, off=.0004, hem=.006, r=.0016, **skb), M['reflector_red']); add('Face_Rear_Split', both(rail(A, BL([(378, 356), (379, 428)]), .0030, .004, .0006, r=.0008)), M['gloss'])
    add('Face_Rear_Crease', both(rail(A, BL([(408, 516), (500, 462), (600, 414), (700, 384), (820, 376), (1200, 378), (1700, 378)]), .0052, .008, -.0024, r=.0020)), M['gloss']); add('Face_Rear_Line', both(rail(A, BL([(90, 306), (300, 318), (540, 320), (900, 312), (1700, 314)]), .0040, .006, -.0024, r=.0014)), M['piano'])
    sk = [(108, 482, .004), (430, 494, .002), (404, 548, .004), (150, 536, .010)]; add('Face_Rear_Foot', panel(loops=[corner(BL(sk), rad(sk))], gap=0., step=.009, off=-.0008, hem=.016, r=.003, **skb), M['alu'] if 'alu' in M else M['satin'])
    g0, g1 = BL([(1000, 412)])[0, 1], BL([(1000, 500)])[0, 1]; ys = A.P(np.linspace(float(r_at(-3.45)), RMAX, 300), np.full(300, .43)); Rr = lambda y: np.interp(y, ys[:, 1], np.linspace(float(r_at(-3.45)), RMAX, 300)); zc2, h2, w2 = (g0 + g1) / 2, (g0 - g1), .098; Pr = lambda y, z, off: A.P(np.atleast_1d(Rr(-abs(y))), np.atleast_1d(z), off=off)[0] * [1, 1 if y <= 0 else -1, 1]; V, Fa = [], []
    for i in range(-10, 11):
        y = i * w2 / 2; up = i % 2 == 0; e = [(y - w2 / 2, zc2), (y, zc2 + h2 / 2), (y + w2 / 2, zc2), (y, zc2 - h2 / 2)] if up else None
        if abs(y) > .50: continue
        if up: E = [Pr(*q, -.0028) for q in e]; n = len(V); V += E + [Pr(y, zc2, .0042)]; Fa += [(n + k, n + (k + 1) % 4, n + 4) for k in range(4)]
        else:
            for s in (1, -1): E = [Pr(y - w2 / 2, zc2 + s * h2 / 2, -.0028), Pr(y + w2 / 2, zc2 + s * h2 / 2, -.0028), Pr(y, zc2, -.0028)]; n = len(V); V += E + [Pr(y, zc2 + s * h2 * .36, .0026)]; Fa += [(n + k, n + (k + 1) % 3, n + 3) for k in range(3)]
    P = np.array(V); nn = np.cross(P[[f[1] for f in Fa]] - P[[f[0] for f in Fa]], P[[f[2] for f in Fa]] - P[[f[0] for f in Fa]]); add('Face_Rear_Diamonds', Mesh(P, [f if n_[0] < 0 else f[::-1] for f, n_ in zip(Fa, nn)]), M['piano'], 0)
    wheels(M)


def wheels(M):
    """Five broad bright spokes that narrow outwards, five black ones between them with a bright wedge at the rim."""
    R = np.stack([[math.cos(STEER), -math.sin(STEER), 0], [0, 0, 1.], np.cross([math.cos(STEER), -math.sin(STEER), 0], [0, 0, 1.])], 1); R2 = np.stack([[1., 0, 0], [0, 0, 1.], [0, -1., 0]], 1); g = lambda m: join([both(place(m, HUB, R)), both(place(Mesh(np.asarray(m.P) @ SPIN.T, m.F), HUB2, R2))]); T72 = 2 * np.pi / 5
    top = lambda p: -.0085 + .0155 * np.clip(np.hypot(p[:, 0], p[:, 1]) / .205, 0, 1.06) ** 1.7; deep = lambda p: np.interp(np.hypot(p[:, 0], p[:, 1]), [.03, .08, .19, .22], [-.036, -.050, -.046, -.006]); edge = .0028 * min(DRAFT, 1.5)
    broad, slim, wedge, ring = [], [], [], []
    lean = lambda p, d: p + np.stack([np.zeros(len(p)), d * (p[:, 0] - .03) / .185], -1)
    for k in range(5):
        q = k * T72; l = curve([(.024, .0105), (.060, .0118), (.110, .0140), (.165, .0170), (.2150, .0205)]); broad.append(turn(lean(np.vstack([l, (l * [1, -1])[::-1]]), .016), q))
        l = curve([(.030, .0125), (.080, .0110), (.130, .0125), (.170, .0165), (.2150, .0290)]); slim.append(turn(lean(np.vstack([l, (l * [1, -1])[::-1]]), .010), q + T72 * .54))
        for w in ([(.1500, -.0040), (.1560, .0020), (.2100, .0225), (.2150, .0235), (.2150, .0100)], [(.1850, -.0065), (.2150, .0040), (.2150, -.0190), (.2060, -.0165)]): wedge.append(turn(lean(np.array(w)[::-1], .010), q + T72 * .54))
    a = np.linspace(0, 2 * np.pi, 180, endpoint=False); c = np.c_[np.cos(a), np.sin(a)]; hub = c * .0330; rim = [np.vstack([np.c_[np.cos(t), np.sin(t)] * .2200, (np.c_[np.cos(t), np.sin(t)] * .2125)[::-1]]) for t in (np.linspace(q, q + T72 + .001, 40) for q in np.arange(5) * T72)]
    T, W = plate(broad + [hub], .006 * DRAFT, top, deep, edge=edge, flare=.0030); add('Face_Wheel_Broad', g(T), M['silver'], 40); add('Face_Wheel_Broad_Sides', g(W), M['black_metal'], 50)
    T, W = plate(slim, .006 * DRAFT, lambda p: top(p) - .0035, deep, edge=edge, flare=.0024); add('Face_Wheel_Slim', g(T), M['gloss'], 40); add('Face_Wheel_Slim_Sides', g(W), M['black_metal'], 50)
    T, W = plate(wedge, .004 * DRAFT, lambda p: top(p) - .0012, lambda p: top(p) - .0070, edge=.0010, bevel=.0004); add('Face_Wheel_Wedge', g(T), M['silver'], 40)
    T, W = plate(rim, .006 * DRAFT, top, lambda p: np.full(len(p), -.010), edge=edge); add('Face_Wheel_Ring', g(T), M['silver'], 40); add('Face_Wheel_Ring_Sides', g(W), M['black_metal'], 50)
    hexa = np.c_[np.cos(np.arange(6) * np.pi / 3), np.sin(np.arange(6) * np.pi / 3)] * .0092; lathe = lambda pr, seg: (lambda q: Mesh(np.stack([q.P[:, 0], q.P[:, 2], q.P[:, 1]], -1), q.F))(revolve(pr, seg)); add('Face_Wheel_Dish', g(lathe([(.0001, -.012), (.052, -.013), (.062, -.026), (.074, -.050)], 120)), M['black_metal'], 50)
    add('Face_Wheel_Bolts', [g(Mesh(np.concatenate([np.c_[hexa + q, np.full(6, z)] for z in (-.030, -.0085)]), [tuple(range(6, 12))] + [(i, (i + 1) % 6, 6 + (i + 1) % 6, 6 + i) for i in range(6)])) for q in [turn([[.050, 0]], (k + .54) * T72)[0] for k in range(5)]], M['bolt'], 20)
