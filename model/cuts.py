"""Where the rest of the body is cut: every outline as (u, r) on the skin, placed exactly behind the photo's own edges."""
import numpy as np
from rear import *
import skin
from skin import to_sd

K = Skin(); A, U = K.S, K.U; X2 = C2


def sm(q, k=1.6, step=.010):
    """Even out a line, ends fixed."""
    q = np.asarray(q, float); t = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]); m = max(8, int(t[-1] / step)); f = np.linspace(0, t[-1], m); r = np.stack([np.interp(f, t, q[:, i]) for i in range(q.shape[1])], -1); s = np.minimum(f, f[-1] - f); g = np.exp(-.5 * ((f[:, None] - f[None]) / np.maximum(np.minimum(k * step, s[:, None] / 2.5), 1e-5)) ** 2); return (g @ r) / g.sum(1, keepdims=True)


def cut(name, k='D', smooth=1.6, part=slice(None)):
    X = X2[name][part]; return sm(onto(K.P, K.uv(X), k, pixels(k, X)), smooth)


def at(uv, k='D', near=None):
    """Skin position (u, r) behind photo pixels, near a rough 3D place."""
    uv = np.atleast_2d(np.asarray(uv, float)); q = K.uv(np.atleast_2d(near)); return onto(K.P, np.repeat(q, len(uv), 0) if len(q) == 1 else q, k, uv, n=40)


def spot(X, k='D'): X = np.atleast_2d(X); return onto(K.P, K.uv(X), k, pixels(k, X))
def join_(*a): return np.concatenate(a)
def meet(a, b):
    """Shorten two lines (end of a, start of b) to where they cross."""
    d = ((a[:, None] - b[None]) ** 2).sum(-1); i, j = np.unravel_index(d.argmin(), d.shape); m = (a[i] + b[j]) / 2; return np.vstack([a[:i], m]), np.vstack([m, b[j + 1:]])


# ---- outlines on the side
win_low = cut('win_low'); win_top = cut('win_top')                             # both start at the rear tip of the quarter glass
ax = np.asarray(X2['win_top']); front_a = ax[:, 0] > -1.25; wa = cut('win_top', 'A', part=front_a); mix = win_top[win_top[:, 1] > wa[0, 1] + .10]; win_top = sm(join_(mix, wa), 2.)
seal = PT['tri_front']; tri = spot(seal, 'A')
win_low = win_low[win_low[:, 1] > float(tri[0, 1]) + .16]; win_low = sm(join_(win_low, spot([-.50, -.80, .987], 'A'), tri), 1.2)
win_top = join_(win_top[win_top[:, 1] > tri[0, 1] + .02], tri)
def turn_(a, b, r):
    """Round the corner where a ends and b starts, and share the arc between them."""
    da, db = np.linalg.norm(a - a[-1], axis=1), np.linalg.norm(b - b[0], axis=1); p, q, m = a[da > r][-1], b[db > r][0], (a[-1] + b[0]) / 2; t = np.linspace(0, 1, 11)[:, None]; c = (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t * t * q; return np.vstack([a[da > r][:-1], c[:6]]), np.vstack([c[5:], b[db > r][1:]])


_a, win_low = turn_(win_top[::-1], win_low, .034); win_top = _a[::-1]
door12 = cut('door12'); door2 = cut('door2'); arch2 = cut('arch2', smooth=1.2); door_low = cut('door_low'); sill_low = cut('sill_low')
fd = skin.C3['door']; door1 = sm(K.uv(fd[np.argsort(-fd[:, 2])]), 1.5)            # front door, front edge
i = np.argmin(((win_low - door12[0]) ** 2).sum(1)); top12 = win_low[i]; j = np.argmin(((win_low - door2[0]) ** 2).sum(1)); top2 = win_low[j]
door12 = join_(top12[None], door12[1:]); door2 = join_(top2[None], door2[1:])
_t = (door12[:, 1] - door12[0, 1]) / (door12[-1, 1] - door12[0, 1]); _c = np.linalg.lstsq(np.stack([_t, _t ** 2, _t ** 3], -1), door12[:, 0] - door12[0, 0], rcond=None)[0]; door12[:, 0] = door12[0, 0] + np.stack([_t, _t ** 2, _t ** 3], -1) @ _c   # one calm curve: hand tracing left it wavy
# foot of the doors runs from the front edge to the rear one, with rounded corners
def corner(a, b, r=.02):
    """a runs into b: replace the corner with a small arc."""
    a, b = meet(a, b); from meshops import fillet; da = np.linalg.norm(a - a[-1], axis=1); db = np.linalg.norm(b - b[0], axis=1); p, q = a[da > r][-1], b[db > r][0]; t = np.linspace(0, 1, 7)[:, None]; return a[da > r], (1 - t) ** 2 * p + 2 * t * (1 - t) * a[-1] + t * t * q, b[db > r]


def extend(q, d, end=True):
    v = q[-1] - q[-4] if end else q[0] - q[3]; v = v / np.linalg.norm(v); e = (q[-1] if end else q[0]) + v * d; return np.vstack([q, e]) if end else np.vstack([e, q])


door_low = door_low[np.argsort(door_low[:, 1])]                                # front to back
foot = extend(extend(door_low, .05), .05, False); d1 = extend(door1, .12); d2 = extend(door2, .06); d12 = extend(door12, .04)
f1 = corner(d1, foot, .012); f2 = corner(foot, d2[::-1], .030)
mid = np.argmin(((foot[None] - d12[-1]) ** 2).sum(-1)); a12, foot_r = meet(d12, foot); foot_f = foot[:np.argmin(((foot - a12[-1]) ** 2).sum(1))]
Afront, Bfront = f1[0], f1[1]; low_front = np.vstack([f1[2][f1[2][:, 1] < a12[-1, 1] - .002], a12[-1]]); low_rear = np.vstack([a12[-1], f2[0][f2[0][:, 1] > a12[-1, 1] + .002]])
near = lambda L, p: int(np.argmin(((L - p) ** 2).sum(1)))
wf = win_low[near(win_low, top12):]; wr = win_low[near(win_low, top2):near(win_low, top12) + 1]                  # window line over each door (back to front)
front_door = join_(wf, Afront[1:], Bfront, low_front, a12[::-1][1:-1]); rear_door = join_(wr, a12[1:-1], low_rear, f2[1], f2[2][:-1])
door_foot = join_(Afront[-1:], Bfront, f1[2], f2[0], f2[1], f2[2][:1])
window = join_(win_top, win_low[::-1][1:-1])

# ---- the one-piece side: roof, pillars, quarter, sill
screen_side = cut('screen_side', 'A'); screen_top = cut('screen_top', 'A'); glass_top = cut('glass2_top'); glass_side = cut('glass2_side'); lid_side_top = cut('lid_side_top'); lid_side_up = cut('lid_side_up'); lamp_top = cut('lamp2_top'); lamp_front = cut('lamp2_front', smooth=.8); seam2 = cut('seam2'); lamp_low = cut('lamp2_low'); lid_side_low = cut('lid_side_low'); lid_low = cut('lid_low')
screen_top = sm(np.vstack([[K.UC, screen_top[0, 1]], screen_top[screen_top[:, 0] < K.UC - .01]]), 3); glass_top = sm(np.vstack([[K.UC, glass_top[0, 1]], glass_top[glass_top[:, 0] < K.UC - .01]]), 3)
lamp_top[:, 0] = np.minimum(lamp_top[:, 0], np.where(lamp_top[:, 1] < 3.60, -.0140 * np.clip((3.60 - lamp_top[:, 1]) / .12, 0, 1), 1.))                    # the lamp's front corner stays clear of the shoulder line
lamp_top, lamp_front = turn_(lamp_top, lamp_front, .024); lid_side_up, lid_side_top = turn_(lid_side_up, lid_side_top, .017)
wing_seam = join_(at([(1497, 720)], 'A', [-.42, -.74, 1.04]), at([(1535, 700)], 'A', [-.40, -.72, 1.06]), at([(1579, 689)], 'A', [-.38, -.69, 1.08]))
ws = near(screen_side, wing_seam[-1]); screen_side = join_(screen_side[:ws], wing_seam[-1:]); wt = near(win_top, wing_seam[0])
flange = sill_low[np.argsort(sill_low[:, 1])]; front_foot = K.uv([[-.379, -.835, .333], [-.386, -.83, .28], [-.392, -.822, .235]])
k0 = near(arch2, seam2[-1]); rear_arch = arch2[k0:]; bump_arch = arch2[:k0 + 1]
def across(y, x):
    """(u, r) on the roof at a chosen distance from the middle of the car."""
    uu = np.linspace(.35, K.UC, 400); r = float(r_at(np.array([x]))[0]); Q = K.P(uu, np.full(400, r)); return [float(np.interp(-y, Q[:, 1], uu)), r]


SUN = (-1.150, -1.605, .405)                                                   # sunroof: front, back, half width
_c = np.array([[K.UC, r_at(SUN[1])]] + [across(SUN[2] * k, SUN[1] - .010 * (1 - k * k)) for k in (.2, .4, .6, .8, .9)] + [across(SUN[2], x) for x in np.linspace(SUN[1], SUN[0], 16)] + [across(SUN[2] * k, SUN[0] - 0 + .012 * (1 - k * k)) for k in (.9, .8, .6, .4, .2)] + [[K.UC, float(r_at(SUN[0] + .012))]]); _c[0, 1] = float(r_at(SUN[1] - .010))
from meshops import fillet as _f; sun = np.vstack([_c[:1], _f(np.vstack([_c, [[1.3, _c[-1, 1]], [1.3, _c[0, 1]]]]), .045, 8)]); sun = sun[(sun[:, 0] < K.UC - 1e-6)]; sun = np.vstack([_c[:1], sun, _c[-1:]])
sill_top = foot[(foot[:, 1] > front_foot[0, 1] + .01) & (foot[:, 1] < f2[0][-1, 1])][::-1]
side_loop = join_(wing_seam[::-1], win_top[:wt][::-1], win_low[1:near(win_low, top2) + 1], door2[1:near(door2, f2[2][0])], f2[1][::-1], sill_top, front_foot, flange[(flange[:, 1] < rear_arch[-1, 1] - .01) & (flange[:, 1] > front_foot[-1, 1] + .01)], rear_arch[::-1], seam2[::-1][1:], lamp_front[::-1][1:], lamp_top[::-1][1:], lid_side_up[1:], lid_side_top[1:], glass_side[::-1][1:], glass_top[::-1][1:], sun, screen_top, screen_side[1:-1])
on3 = lambda q: K.P(q[:, 0], q[:, 1]) * [1, 1, 1]
EDGES = dict(screen_top=on3(screen_top[np.argsort(-screen_top[:, 0])]), screen_side=on3(screen_side), glass2_top=on3(glass_top[np.argsort(-glass_top[:, 0])]), glass2_side=on3(glass_side), lid_side_top=on3(lid_side_top), lid_side_up=on3(lid_side_up))
EDGES['glass2_low'] = C2['glass2_low'] + np.linspace(0, 1, len(C2['glass2_low']))[:, None] ** 2 * (EDGES['glass2_side'][-1] - C2['glass2_low'][-1]); EDGES['lid_lip'] = C2['lid_lip'] + np.linspace(0, 1, len(C2['lid_lip']))[:, None] ** 2 * (EDGES['lid_side_top'][0] - C2['lid_lip'][-1])
gx = np.stack(np.meshgrid(np.linspace(-.2, .09, 60), np.linspace(2.6, 3.3, 90), indexing='ij'), -1).reshape(-1, 2)
fuel = land(K.P, gx, 'D', np.concatenate([px2('D3', [(822, 720), (815, 695), (802, 665), (780, 640), (745, 610), (715, 596), (680, 592), (630, 593), (600, 597), (589, 606), (594, 628), (615, 672), (637, 720)]), [(2262, 1025), (2278, 1047), (2300, 1052)], px2('D5', [(80, 142), (112, 130), (118, 95)])]))
def loop_sm(q, s, step=.003):
    """An outline with all its corners softened by the same amount."""
    from meshops import resample; q = resample(np.asarray(q), step, True); n = len(q); k = np.minimum(np.arange(n), n - np.arange(n)) * step; g = np.exp(-.5 * (k / s) ** 2); g /= g.sum(); return np.stack([np.real(np.fft.ifft(np.fft.fft(q[:, i]) * np.fft.fft(g))) for i in (0, 1)], -1)
fuel = loop_sm(fuel, .015)
grid = np.stack(np.meshgrid(np.linspace(.10, .56, 70), np.linspace(.5, 3.0, 260), indexing='ij'), -1).reshape(-1, 2)
def wall(k, crop, a, b): return land(K.P, grid, k, px2(crop, [a, b]))
POST = dict(q_l=wall('D', 'D3', (735, 222), (766, 472)), q_r=wall('D', 'D3', (753, 214), (784, 476)), bar_l=wall('D', 'D3', (808, 180), (926, 470)), bar_r=wall('D', 'D3', (829, 174), (945, 470)), b_l=wall('D', 'D4', (277, 112), (432, 450)), b_m=wall('D', 'D4', (306, 102), (490, 450)), b_r=wall('D', 'D4', (350, 110), (515, 448)), tri=wall('A', 'Ae', (492, 160), (437, 480)))


def side_of(poly, line, back):
    """Keep the part of an outline behind (towards the tail) or ahead of a post."""
    a, b = line[np.argsort(line[:, 0])]; f = lambda p: (p[1] - (a[1] + (b[1] - a[1]) * (p[0] - a[0]) / (b[0] - a[0]))) * (1 if back else -1); out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]; fp, fq = f(p), f(q)
        if fp >= 0: out.append(p)
        if fp * fq < 0: out.append(p + (q - p) * fp / (fp - fq))
    return np.array(out)


if __name__ == '__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    f, ax = plt.subplots(2, 1, figsize=(16, 13))
    print({k: v.round(3).tolist() for k, v in POST.items()})
    for n in ('front_door', 'rear_door', 'window', 'side_loop', 'fuel'): q = globals()[n]; print(n, len(q), q.min(0).round(3), q.max(0).round(3)); [a.plot(np.r_[q[:, 1], q[0, 1]], np.r_[q[:, 0], q[0, 0]], '.-', ms=3, lw=1, label=n) for a in ax]
    ax[0].invert_xaxis(); ax[1].invert_xaxis(); ax[1].set_ylim(-.2, .45); ax[0].legend(); f.tight_layout(); f.savefig(sys.argv[1], dpi=70)
