"""A simple cabin to see through the windows: seats, dashboard, wheel, roof lining. The detailed cabin comes in the next stage."""
from kit import *
from cuts import *


def slab(path, up, w, h, scale=None, r=None, k=6):
    """A soft cushion swept along a path, its ends rounded off."""
    p = np.asarray(path, float); t0 = np.linspace(0, 1, len(p)); t = np.linspace(0, 1, 44); q = np.stack([np.interp(t, t0, p[:, i]) for i in range(3)], -1); g = np.exp(-.5 * ((t[:, None] - t[None]) / np.maximum(np.minimum(.09, np.minimum(t, 1 - t)[:, None] / 2.5), 1e-5)) ** 2); q = (g @ q) / g.sum(1, keepdims=True); e = np.clip(np.minimum(t, 1 - t) / .16, 0, 1); c = np.sqrt(np.clip(1 - (1 - e) ** 2.4, .0, 1)); s = np.interp(t, np.linspace(0, 1, len(scale)), scale) if scale is not None else np.ones(44)
    T = unit(np.gradient(q, axis=0)); n = unit(np.asarray(up, float) - T * (T @ np.asarray(up, float))[:, None]); return sweep(q, n, rbox(w, h, r or h * .42, k), False, scale=np.stack([(.62 + .38 * c) * s, .08 + .92 * c], -1))


def seat(x, y, z=.0):
    m = [slab([[x + .30, y, .505 + z], [x + .10, y, .535 + z], [x - .22, y, .500 + z]], [0, 0, 1], .50, .15, (.92, 1, .96)), slab([[x - .20, y, .47 + z], [x - .30, y, .72 + z], [x - .42, y, 1.10 + z]], [1, 0, .3], .50, .13, (.94, 1.04, .80)), slab([[x - .405, y, 1.105 + z], [x - .425, y, 1.17 + z], [x - .440, y, 1.262 + z]], [1, 0, .2], .255, .095, (.96, 1.05, .9))]
    for s in (-1, 1): m += [slab([[x - .235, y + s * .215, .55 + z], [x - .315, y + s * .225, .76 + z], [x - .385, y + s * .195, .98 + z]], [1, 0, .3], .085, .175), slab([[x + .27, y + s * .225, .535 + z], [x + .05, y + s * .232, .565 + z], [x - .18, y + s * .225, .535 + z]], [0, 0, 1], .075, .165)]
    return m


def build(M):
    kw = dict(P=K.P, N=K.N)
    for s in (-1, 1): add(f'Front_Seat_{s}', seat(-1.27, s * .365), M['cloth'], 50)
    add('Rear_Bench', [slab([[-2.02, y, .575], [-2.20, y, .600], [-2.46, y, .570]], [0, 0, 1], .46, .15) for y in (-.45, 0, .45)] + [slab([[-2.44, y, .56], [-2.55, y, .80], [-2.66, y, 1.045]], [1, 0, .3], .46, .13, (1, 1, .95)) for y in (-.45, 0, .45)] + [slab([[-2.655, y, 1.055], [-2.675, y, 1.10], [-2.69, y, 1.165]], [1, 0, .2], .235, .085) for y in (-.42, 0, .42)], M['cloth'], 50)
    # ---- dashboard: a long moulding across the car, higher over the instruments
    yy = np.linspace(-.70, .70, 60); hood = .030 * np.exp(-((yy + .365) / .17) ** 4); rows = [[-.36, .965], [-.46, .992], [-.60, 1.000], [-.69, .985], [-.735, .945], [-.745, .885], [-.725, .800], [-.70, .70], [-.66, .55]]; V = np.concatenate([np.stack([np.full(60, x) + .05 * (yy / .7) ** 2, yy, np.full(60, z) + hood * np.clip((z - .85) / .12, 0, 1) - .012 * (yy / .7) ** 4], -1) for x, z in rows]); add('Dashboard', Mesh(V, [(j * 60 + i, j * 60 + i + 1, (j + 1) * 60 + i + 1, (j + 1) * 60 + i) for j in range(len(rows) - 1) for i in range(59)]), M['dash'], 60)
    add('Screen', box((.012, .27, .165), [-.752, 0, .905], np.array([[.97, 0, .24], [0, 1, 0], [-.24, 0, .97]]), .008), M['gloss']); add('Instruments', box((.010, .28, .12), [-.725, -.365, .965], np.array([[.94, 0, .34], [0, 1, 0], [-.34, 0, .94]]), .006), M['gloss'])
    c = np.array([-.945, -.365, .865]); ax = unit(np.array([-.90, 0, .43])); e1 = np.array([0, 1., 0]); e2 = np.cross(ax, e1); a = np.linspace(0, 2 * np.pi, 80, endpoint=False); ringp = c + .182 * (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2); add('Steering_Wheel', [sweep(ringp, np.tile(ax, (80, 1)), rbox(.030, .026, .012, 4), True), Mesh(*(lambda m: (m.P, m.F))(slab([c - .165 * e1, c, c + .165 * e1], ax, .040, .022))), Mesh(*(lambda m: (m.P, m.F))(slab([c - .02 * e2, c + .10 * e2, c + .165 * e2], ax, .045, .02))), box((.05, .15, .12), c - ax * .012, np.stack([ax, e1, e2], 1), .02)], M['dash'], 50)
    add('Inner_Mirror', box((.028, .235, .062), [-.905, 0, 1.275], np.eye(3), .012), M['gloss']); add('Mirror_Stem', box((.10, .035, .05), [-.93, 0, 1.325], np.eye(3), .01), M['dash']); add('Tunnel', box((1.25, .22, .26), [-1.35, 0, .47], np.eye(3), .03), M['dash']); add('Parcel_Shelf', box((.50, 1.22, .02), [-2.92, 0, 1.052], np.eye(3), .006), M['dash']); add('High_Brake_Light', box((.03, .21, .035), [-3.02, 0, 1.085], np.eye(3), .006), M['tail_red'])
    # ---- the inside of the shell
    add('Lining', panel(loops=[side_loop], gap=.004, step=.03, off=-.022, hem=0, centre=K.UC, **kw), M['lining']); [add(n, panel(loops=[l], gap=.004, step=.035, off=-.040, hem=0, **kw), M['dash']) for n, l in (('Door_Inside_Front', front_door), ('Door_Inside_Rear', rear_door))]
    x = np.linspace(-.62, -2.55, 50); rr = r_at(x); uu = np.linspace(.35, K.UC, 300); q = []
    for xi, ri in zip(x, rr):
        Q = K.P(uu, np.full(300, float(ri))); zt = np.interp(-xi, [.62, 1.4, 2.62], [.955, .975, .990]); k = int(np.argmin(np.abs(Q[:200, 2] - zt))); q.append([xi, Q[k, 1] + .085, zt])
    add('Door_Tops', both(bar(np.array(q), np.tile([0, 0, 1.], (50, 1)), .10, .045, .015)), M['dash'])          # placed from the door skin itself, so it can never show through it
    yy = np.linspace(-.66, .66, 40); c = np.stack([-.335 + .115 * np.abs(yy / .70) ** 2.2 - .055, yy, 1.018 - .03 * (yy / .66) ** 2], -1); add('Cowl', bar(c, np.tile([.2, 0, 1.], (40, 1)), .14, .012, .004), M['satin'])
