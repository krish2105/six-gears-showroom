"""One-piece side with roof and sill, both doors, fuel flap, window frames, glass and the bright window line."""
from kit import *
from cuts import *
import skin

kw = dict(P=K.P, N=K.N)
def line(u, lo, hi, d, n=160): r = np.linspace(lo, hi, n); return (np.c_[u(r), r], d, 1)
zE = lambda r: np.interp(r, K.g, K.zE); w_ = lambda r: np.interp(r, K.g, K.w)
def cant_u(r): a = np.interp(r, *U.cant); a0, a1, w = [np.interp(r, K.g, q) for q in (K.a0, K.a1, K.w)]; return w + (a - a0) / (a1 - a0) * (K.UC - w)
CREASES = [line(lambda r: 0 * r, .3, RMAX, .005, 400), line(w_, .3, 3.75, .006, 400)]
SILL = [line(lambda r: np.interp(r, *A.su) - zE(r), A.su[0][0], A.su[0][-1], .008), line(lambda r: np.interp(r, *A.sd) - zE(r), A.sd[0][0], A.sd[0][-1], .008)]


_t = np.linspace(-.35, math.pi + .35, 160)
def ring(rad): x, z = HUB2[0] + rad * np.cos(_t), HUB2[1] + rad * np.sin(_t); r = r_at(x); return np.c_[z - zE(r), r]
ARCH = [(ring(RF2 - .014), .009)]


HAND = [K.uv(np.array([[x, -.84, z]]))[0] for x, z in ((-1.392, .8790), (-2.370, .9350))]                     # middle of the hollow behind each handle


class Dished:
    """The door skin with the hollows for the fingers pressed in."""
    def dish(self, u, r):
        d = 0.
        for u0, r0 in HAND: d = d + .0215 * np.maximum(1 - ((r - r0) / .062) ** 2 - ((u - u0) / .050) ** 2, 0) ** 1.7                    # a bowl whose rim melts into the door
        return d
    def P(self, u, r, off=0.): u, r = np.broadcast_arrays(np.asarray(u, float), np.asarray(r, float)); return K.P(u, r, off - self.dish(u, r))
    def N(self, u, r, h=.0010): n = np.cross(self.P(u, r + h) - self.P(u, r - h), self.P(u + h, r) - self.P(u - h, r)); n /= np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-12); return n * np.sign((n * K.N(u, r)).sum(-1, keepdims=True))


DK = Dished(); dkw = dict(P=DK.P, N=DK.N); _q = np.linspace(0, 2 * np.pi, 60); BOWL = [(np.c_[u0 + .050 * k * np.sin(_q), r0 + .062 * k * np.cos(_q)], .0044) for u0, r0 in HAND for k in (.32, .50, .67, .84, 1.0)]


def edge_bar(q, w, h, off, tilt=0., r=None, du=0.):
    """A strip that follows a line on the skin."""
    q = np.asarray(q, float); P, n = K.P(q[:, 0] + du, q[:, 1], off), K.N(q[:, 0] + du, q[:, 1]); return both(bar(P, n, w, h, r))


def build(M):
    cant = line(cant_u, U.cant[0][0] + .02, U.cant[0][-1] - .02, .009, 300)
    add('Body_Side', panel(loops=[side_loop, fuel], gap=.0052, step=.0125, edge=.005, rows=CREASES + [cant], lines=ARCH, centre=K.UC, ring=True, **kw), M['paint'])
    m = panel(loops=[inset(sun, -.006, K.UC)], gap=0, step=.03, off=-.009, centre=K.UC, hem=0, **kw); add('Sunroof_Inside', Mesh(m.P, [f[::-1] for f in m.F]), M['window'])          # the tinted pane as people in the car see it
    add('Sunroof', panel(loops=[sun], gap=.0085, step=.014, off=-.0006, centre=K.UC, hem=0, **kw), M['glass']); add('Sunroof_Seal', panel(loops=[inset(sun, -.004, K.UC)], gap=0, step=.02, off=-.006, centre=K.UC, hem=0, **kw), M['dark'])
    add('Fuel_Flap', panel(loops=[even(fuel, .004)], gap=.0040, step=.007, rows=CREASES, ring=True, **kw), M['paint'])
    add('Front_Door', panel(loops=[front_door], gap=.0056, step=.0085, rows=CREASES + SILL, lines=BOWL[:5], ring=True, **dkw), M['paint'])
    add('Rear_Door', panel(loops=[rear_door], gap=.0056, step=.0085, rows=CREASES + SILL, lines=ARCH + BOWL[5:], ring=True, **dkw), M['paint'])
    # ---- windows: frame, posts, glass set back from it
    win = even(window, .006); open_ = inset(win, .020); add('Window_Seal', panel(loops=[win, inset(win, .010)], gap=.001, step=.006, off=-.0015, hem=.010, r=.0025, **kw), M['trim'])
    p = POST; panes = dict(Quarter=side_of(open_, p['q_l'], True), Rear_Fixed=side_of(side_of(open_, p['q_r'], False), p['bar_l'], True), Rear=side_of(side_of(open_, p['bar_r'], False), p['b_l'], True), Front=side_of(side_of(open_, p['b_r'], False), p['tri'], True))
    add('Window_Frame', panel(loops=[inset(win, .009)] + [inset(even(fillet(q, .012, 4), .005), .001) for q in panes.values()], gap=0., step=.010, off=-.0055, hem=.008, r=.0015, **kw), M['trim'])
    for n, q in panes.items(): add('Glass_' + n, panel(loops=[inset(even(q, .006), -.006)], gap=0., step=.016, off=-.0125, hem=0, **kw), M['window'])
    band = inset(win, .012); a = side_of(side_of(band, p['b_l'] - [0, .004], False), p['b_m'] + [0, .0018], True); b = side_of(side_of(band, p['b_m'] - [0, .0018], False), p['b_r'] + [0, .004], True)
    for n, q in (('Rear', a), ('Front', b)): add('Pillar_Trim_' + n, panel(loops=[even(q, .005)], gap=0., step=.010, off=-.0025, hem=.004, r=.0012, **kw), M['gloss'])
    # ---- chrome line under the glass, from the rear tip to the mirror
    c = win_low[win_low[:, 1] > POST['tri'][:, 1].min() - .02]; c = sm(c, 1.5, .006); add('Window_Chrome', [edge_bar(c, .0165, .008, .0010, r=.0034, du=.0072)], M['chrome']); add('Window_Chrome_Seat', edge_bar(c, .020, .004, -.004, du=.010), M['gloss'])
    # ---- windscreen and rear window: clear middle, black printed border
    FS, BS = screens(False, EDGES); C = {**C2, **EDGES}
    def pane(name, sheet, loop, border, dn=-.0035, gap=.0035):
        P = lambda y, x, off=0.: np.stack([x, y, sheet(x, np.abs(y))], -1); e = .002
        def N(y, x): gx = (sheet(x + e, np.abs(y)) - sheet(x - e, np.abs(y))) / (2 * e); gy = (sheet(x, np.abs(y + e)) - sheet(x, np.abs(y - e))) / (2 * e); n = np.stack([-gx, -gy, np.ones_like(gx)], -1); return n / np.linalg.norm(n, axis=-1, keepdims=True)
        q = np.asarray(loop)[:, [1, 0]].copy(); q[np.abs(q[:, 0]) < .004, 0] = 0; q = inset(even(q, .006), gap, 0.); inner = inset(q, border, 0.)
        if name == 'Windscreen': inner[:, 1] = np.minimum(inner[:, 1], np.interp(np.abs(inner[:, 0]), -foot[::-1, 1], foot[::-1, 0]) - .085)                    # the wide black print along the foot, which hides the wipers' works
        add(name + '_Border', panel(P, N, [q, inner], gap=0., step=.012, centre=0., hem=.003, off=dn), M['glass']); add(name, panel(P, N, [inner], gap=0., step=.02, centre=0., hem=0, off=dn), M['windscreen' if name == 'Windscreen' else 'window'])
    ss = C['screen_side']; ss = ss[ss[:, 0] < -.315]; y0 = -ss[-1, 1]; foot = np.array([[-.245 - (.245 - .315 if False else (-ss[-1, 0] - .245)) * (y / y0) ** 4, -y, 0] for y in np.linspace(y0, 0, 24)])
    pane('Windscreen', FS, np.concatenate([C['screen_top'][:-1], ss, foot[1:]]), .030); pane('Rear_Window', BS, np.concatenate([C['glass2_top'][:-1], C['glass2_side'], C['glass2_low'][::-1][1:]]), .022, -.0018, .0028)
