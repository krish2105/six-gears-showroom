"""Painted panels and the gloss black nose piece, cut along the lines traced from the photo."""
from kit import *
from skin import build_belt, build_bonnet, to_sd, C3, PT, SMAX, REAR, plan, ray, ease
from rear import C2
from trace import px, T, ONLY_A

B = build_belt(False); H = build_bonnet(False, B)


def land(uv, off=0.): h = B.hit(np.asarray(uv, float), off=off); return h[~np.isnan(h[:, 0])]
def crop(c, p): return px(c, p)
def sm(q, k=2.0, n=None):
    """Even out hand-traced points along a line, ends fixed."""
    q = np.asarray(q, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); m = n or max(12, int(t[-1] / .012)); f = np.linspace(0, t[-1], m); r = np.stack([np.interp(f, t, q[:, i]) for i in (0, 1)], -1); w = k * .012
    G = np.exp(-.5 * ((f[:, None] - f[None]) / w) ** 2); s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(w, s[:, None] / 2.5), 1e-5)) ** 2); return (g @ r) / g.sum(1, keepdims=True)


# ---- lines in (s, z) on the belt, from outside in
from skin import edge_line
bonnet_side = np.stack(to_sd(edge_line(B))[:2], -1); lamp_corner = np.stack(to_sd(PT['lamp_outer'])[:2], -1)[0]
wing_top_front = sm(land(np.concatenate([crop('A1', [(160, 203), (200, 180), (250, 155), (285, 148), (340, 147), (400, 155), (470, 167), (540, 178), (577, 186)])])), 1.2)
seam = sm(land(crop('A5', [(1113, 575), (1070, 595), (1000, 640), (930, 690), (867, 742), (840, 780), (808, 822)])), 2)
lamp_low = sm(land(crop('A1', [(160, 203), (170, 222), (200, 280), (240, 350), (290, 430), (340, 490), (390, 540), (440, 570), (500, 592), (600, 610), (700, 620), (800, 632), (900, 640), (1000, 648), (1100, 652), (1165, 661)])), 1.6)
lamp_in = land(crop('A7', [(308, 668), (345, 662), (400, 640), (500, 605), (600, 580), (700, 545), (780, 520), (828, 512)]))
lamp_end = land([(2838, 1221), (2831, 1204), (2818, 1175), (2802, 1150), (2789, 1135), (2776, 1130)])
lamp_top = sm(land(np.concatenate([[(2255, 1050)], crop('A1', [(612, 206), (700, 224), (800, 243), (900, 254), (1000, 267), (1100, 282), (1200, 296)]), crop('A7', [(500, 319), (600, 329), (700, 338)])])), 1.6)
grille_low = sm(np.r_[land(np.concatenate([[(2600, 1296), (2640, 1291)], crop('A7', [(520, 645), (600, 650), (700, 652), (800, 650), (900, 646), (1000, 642)]), crop('A2', [(400, 612), (600, 598), (690, 588)])])), [[SMAX, np.nan]]][:-1], 2.5)
grille_low = np.r_[grille_low, [[SMAX, grille_low[-1, 1]]]]
mask_out = np.concatenate([crop('A8', [(400, 365), (330, 335), (270, 285), (230, 235), (205, 190)]), crop('A3', [(137, 690), (150, 630), (180, 500), (220, 380), (260, 290), (300, 225), (360, 180), (420, 145), (490, 130), (600, 133), (750, 143), (900, 157), (1000, 170)]),
                           [(2690, 1481), (2730, 1488), (2787, 1500), (2844, 1517), (2873, 1524), (2916, 1528), (2980, 1528), (3051, 1521), (3107, 1515), (3200, 1501), (3290, 1488)]])
mask_out = sm(land(mask_out), .8, 200); mask_out = np.r_[mask_out, [[SMAX, mask_out[-1, 1]]]]
lip_top = sm(land(np.concatenate([crop('A8', [(400, 365), (480, 378), (600, 387), (700, 392), (800, 400), (900, 405), (1000, 405), (1100, 402), (1205, 392)]), crop('A9', [(200, 602), (400, 568), (560, 542)])])), 3); lip_top = np.r_[lip_top, [[SMAX, lip_top[-1, 1]]]]
lip_low = sm(land(np.concatenate([[(2036, 1869)], crop('A8', [(100, 410), (240, 435), (420, 458), (600, 465), (800, 472), (900, 470), (1000, 462), (1200, 434)]), crop('A9', [(200, 625), (400, 598), (560, 572)])])), 3); lip_low = np.r_[lip_low, [[SMAX, lip_low[-1, 1]]]]
arch = np.stack(to_sd(C3['arch'])[:2], -1); i = np.argmin(np.hypot(*(arch - seam[-1]).T)); arch_back, arch_front = arch[:i][::-1], arch[i + 1:]
arch_front = arch_front[arch_front[:, 1] > .36]; arch_down = sm(np.r_[arch_front[:-1], land(crop('A11', [(1085, 400), (1092, 470)])), lip_low[:1]], 5)
door = np.stack(to_sd(C3['door'])[:2], -1); door = door[np.argsort(-door[:, 1])]; xs = lambda x, z: np.stack(to_sd([[x, -.83, z]])[:2], -1)[0]
import cuts
Kr = cuts.K; foot_z = float(Kr.P(*cuts.f1[1].T)[0, 2]); door_low = np.r_[door[door[:, 1] > foot_z + .03], [xs(-.478, foot_z)]]
arch_rear = sm(np.r_[arch_back[arch_back[:, 1] > .50], [xs(-.366, .42), xs(-.379, foot_z)]], 4)
pillar_seam = np.stack(to_sd(Kr.P(*cuts.wing_seam.T))[:2], -1); screen_foot = C2['screen_side']; screen_foot = np.stack(to_sd(screen_foot[screen_foot[:, 0] > float(Kr.P(*cuts.wing_seam[-1])[0]) + .012])[:2], -1)


def W(s, z, off=0.):
    """The wing's skin; above the shoulder it runs over into the foot of the windscreen pillar."""
    s, z = np.broadcast_arrays(np.asarray(s, float), np.asarray(z, float)); X = B.P(s, z, off); k = np.nonzero((z.ravel() > .972) & (X[..., 0].ravel() < -.16))[0]
    if len(k):
        f = X.reshape(-1, 3); x = f[k]; q = Kr.uv(x); Y = Kr.P(q[:, 0], q[:, 1], off); w = (ease(.972, 1.035, z.ravel()[k]) * ease(.16, .32, -x[:, 0]))[:, None]; f[k] = x * (1 - w) + Y * w; X = f.reshape(X.shape)
    return X


def WN(s, z, h=.0015):
    n = np.cross(W(s + h, z) - W(s - h, z), W(s, z + h) - W(s, z - h)); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * np.sign((n * B.N(s, z)).sum(-1, keepdims=True))


def _rear_edge():
    """The last hand's width of the wing's top edge runs on towards the glass, level with the bonnet, instead of climbing the pillar."""
    X = B.P(*bonnet_side.T); k = int(np.argmax(X[:, 0] > -.10)); a, b = X[k], W(*screen_foot[-1]); x = np.linspace(b[0], a[0], 30)[1:-1]; y = np.interp(x, [b[0], a[0]], [b[1], a[1]])
    for _ in range(4): f = ease(b[0], b[0] + .07, x); z = np.asarray(H.h(x, np.abs(y))) * f + b[2] * (1 - f); q = np.stack(to_sd(np.stack([x, y, z], -1))[:2], -1); y = W(q[:, 0], q[:, 1])[:, 1]
    return np.concatenate([q, bonnet_side[k:]])


bonnet_side = _rear_edge()
wing_loop = np.concatenate([door_low[::-1], np.stack(to_sd(PT['tri_front'])[:2], -1), pillar_seam, screen_foot, bonnet_side, wing_top_front[::-1], seam, arch_rear, [[arch_rear[-1, 0], .3085], [door_low[-1, 0], .3110]]])                    # down to the sill
bumper_loop = np.concatenate([seam[::-1], lamp_low[1:], grille_low, mask_out[::-1], lip_top[1:], lip_low[::-1], arch_down[::-1][1:]])
mask_loop = np.concatenate([mask_out[::-1], lip_top[1:]])
lamp_loop = np.concatenate([wing_top_front, lamp_top[1:], lamp_end[::-1], lamp_in[::-1], lamp_low[::-1][1:-1]])
_c = W(*bonnet_side.T); _c = _c[_c[:, 0] > REAR(.72) + .003]                    # the bonnet's rear corner reaches back along the wing, almost to the glass
bonnet_xy = np.concatenate([_c[:, :2], C3['bonnet_front'][::-1][1:, :2], [[REAR(0), 0]], [[REAR(y), -y] for y in np.linspace(.08, .70, 12)]])
o = np.abs(bonnet_xy[:, 1]) < 1e-3; bonnet_xy[o, 1] = 0


def rolled(lines):
    """The skin with its edge rolled in along some lines: (points, width, slope). Catches a bright line of light, as pressed and moulded edges do."""
    L = [(even(q, .002), w, k) for q, w, k in lines]
    def P(s, z):
        q = np.stack([np.ravel(s), np.ravel(z)], -1); drop = np.zeros(len(q))
        for e, w, k in L:
            lo, hi = e.min(0) - w - .004, e.max(0) + w + .004; i = np.nonzero(((q > lo) & (q < hi)).all(1))[0]
            for c in range(0, len(i), 3000): j = i[c:c + 3000]; r = np.sqrt(((q[j, None] - e[None]) ** 2).sum(-1).min(1)); u = np.clip(1 - r / w, 0, 1); drop[j] = np.maximum(drop[j], k * w * u * u * (1.5 - .5 * u))
        return B.P(s, z, -drop.reshape(np.shape(s)))
    def N(s, z, h=.0006): n = np.cross(P(s + h, z) - P(s - h, z), P(s, z + h) - P(s, z - h)); n /= np.linalg.norm(n, axis=-1, keepdims=True); return n * np.sign((n * B.N(s, z)).sum(-1, keepdims=True))
    return dict(P=P, N=N)


def build(M):
    zc = np.stack([np.linspace(1.62, SMAX, 200)] * 2, -1); zc[:, 1] = B.zc(zc[:, 0]); zs = np.stack([np.linspace(.36, B.shoulder[0][-1], 160)] * 2, -1); zs[:, 1] = B.zs(zs[:, 0])
    B.blade(1., .8); q = np.linspace(.4, B.s_tip, 120); up, dn = np.stack([q, np.polyval(B.up, np.maximum(q, B.s_door))], -1), np.stack([q, np.polyval(B.dn, np.maximum(q, B.s_door))], -1)
    kw = dict(P=B.P, N=B.N); _s = np.linspace(.3, 1.75, 1500); _x = plan(_s)[0][:, 0]; _a = np.linspace(-.35, math.pi + .35, 160); RING = [(np.stack([np.interp((.468 - .014) * np.cos(_a), _x, _s), .308 + (.468 - .014) * np.sin(_a)], -1), .009)]                    # the edge round the wheel arch
    add('Wing', panel(loops=[wing_loop], gap=.0042, step=.0055, rows=[(up, .005), (dn, .005)], lines=[(zs - [0, .020], .008), (zs, .008)] + RING, P=W, N=WN, ring=True), M['paint'])
    add('Bumper', panel(loops=[bumper_loop], gap=.0040, step=.0036, edge=.0032, rows=[(zc, .007)], lines=RING, centre=SMAX, **rolled([(lamp_low, .013, .42), (mask_out, .0065, .55), (lip_top, .0065, .55)])), M['paint'])
    rx = np.stack([np.linspace(-.5, .95, 200)] * 2, -1); rx[:, 1] = -H.yr(rx[:, 0])
    q = panel_centre(bonnet_xy, rx); add('Bonnet', q, M['paint'])
    e = np.concatenate([Kr.P(*cuts.wing_seam.T)[:1], W(*screen_foot.T), W(*bonnet_side.T)]); e = e[np.argsort(e[:, 0])]; x = np.linspace(-.42, -.17, 26); y1 = -np.interp(x, e[:, 0], e[:, 1]) - .006; v = np.linspace(0, 1, 12); X = np.repeat(x[:, None], 12, 1); Y = .585 + (y1[:, None] - .585) * v; Z = np.asarray(H.h(np.maximum(X, -.36), Y)) - .017 - .010 * v ** 4
    add('Scuttle_Corner', both(Mesh(np.stack([X, -Y, Z], -1).reshape(-1, 3), [(i * 12 + j, i * 12 + j + 1, (i + 1) * 12 + j + 1, (i + 1) * 12 + j) for i in range(25) for j in range(11)])), M['satin'], 40)                    # black cover in the corner between wing, bonnet and glass


def panel_centre(loop, rx):
    """The bonnet: cut in (y, x) so its centre line is the fixed edge."""
    f = lambda v: np.stack([v[:, 1], v[:, 0]], -1); r = np.stack([-H.yr(np.linspace(-.5, .95, 200)), np.linspace(-.5, .95, 200)], -1)
    return panel(lambda y, x: H.P(x, y), lambda y, x: H.N(x, y), [f(loop)], gap=.0042, step=.0075, rows=[(r, .008, 1), (np.stack([-H.yi(r[:, 1]), r[:, 1]], -1), .009, 1)], centre=0.0, hem=.014)


def on(uv, off=0.):
    """Points on the skin (or off it) that sit exactly behind these photo pixels: position and outward direction."""
    h = B.hit(np.asarray(uv, float)[:, :2], off=off); ok = ~np.isnan(h[:, 0]); h = h[ok]; return B.P(h[:, 0], h[:, 1], off), B.N(h[:, 0], h[:, 1]), ok


def run(uvw, off=0., step=.004, tilt=0., px_m=.00074, k=2.):
    """A smooth path through photo pixels (x, y, width in pixels): positions, directions, widths in metres."""
    a = np.asarray(uvw, float); P, N, ok = on(a, off); w = a[ok, 2] * px_m if a.shape[1] > 2 else np.ones(ok.sum()); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = np.linspace(0, t[-1], max(8, int(t[-1] / step))); Q = np.concatenate([P, N, w[:, None]], 1)
    Q = np.stack([np.interp(f, t, Q[:, i]) for i in range(7)], -1); s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(k * .006, s[:, None] / 2.5), 1e-5)) ** 2); Q = (g @ Q) / g.sum(1, keepdims=True); n = unit(Q[:, 3:6])
    if tilt: n = unit(n * np.cos(tilt) + np.array([0, 0, np.sin(tilt)]))
    return Q[:, :3], n, Q[:, 6]


def to_centre(P, N, w):
    """Carry a run on to the centre line so that its mirror image joins it."""
    e = P[-1].copy(); m = (P[-1] - P[-6]) / 5; j = max(2, int(abs(e[1]) / .004)); f = np.linspace(0, 1, j + 1)[1:, None]; x1 = e[0] + m[0] / max(abs(m[1]), 1e-6) * abs(e[1]) * .35; z1 = e[2]; q = np.concatenate([e[0] + (x1 - e[0]) * f, e[1] * (1 - f), e[2] + (z1 - e[2]) * f], 1); q[-1, 1] = 0
    return np.vstack([P, q]), np.vstack([N, np.repeat(N[-1:] * [1, 0, 1], len(q), 0)]), np.r_[w, np.full(len(q), w[-1])]


def strip(uvw, h, off=0., tilt=0., centre=False, r=None, k=2., wide=1.):
    P, N, w = run(uvw, off, tilt=tilt, k=k); w = w * wide
    if centre: P, N, w = to_centre(P, N, w)
    m = both if not centre else (lambda q: q); 
    if centre: P = np.vstack([P, (P * [1, -1, 1])[::-1][1:]]); N = np.vstack([N, (N * [1, -1, 1])[::-1][1:]]); w = np.r_[w, w[::-1][1:]]
    t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = np.linspace(0, t[-1], max(8, int(t[-1] / .004))); Q = np.concatenate([P, N, w[:, None]], 1); Q = np.stack([np.interp(f, t, Q[:, i]) for i in range(7)], -1); s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(.016 if centre else .002, s[:, None] / 2.5), 1e-5)) ** 2); Q = (g @ Q) / g.sum(1, keepdims=True); P, N, w = Q[:, :3], unit(Q[:, 3:6]), Q[:, 6]                    # one even line, also where the traced part meets the middle
    ref = w.max(); return m(bar(P, N, ref, h, r, scale=np.stack([w / ref, np.ones(len(w))], -1)))
