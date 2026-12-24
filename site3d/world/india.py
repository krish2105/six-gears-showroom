"""Pieces the Indian roads share: kerbs, medians, lamps, hedges, domes, scalloped arches, pavilions, boundary walls, signs. Works on a Chunk from kit.py."""
import numpy as np, math
from kit import Bumps
PINK, SAND, CREAM, WHITE, IRON = (1, 1, 1), (1, 1, 1), (1, 1, 1), (.97, .95, .91), (.05, .09, .07)
class India:
    def __init__(s, c, rng, L, seed=6): s.c, s.r, s.L = c, rng, L; s.T = {}; s.lamps, s.glow = [], []; s.B = Bumps(L, seed); s.own = None; c.trees = s.T
    def only(s, k=None, lake=False, rigid=None): s.own = k; s.rig = rigid; s.c.only(k, lake, rigid is not None)   # rigid: the place along the road it stands at, for what must not bend with the road
    def mine(s, x): return [] if s.own is None else [s.own] if s.rig is None else [s.own, round(float(s.rig - x), 2)]
    def tree(s, n, x, y, z=0., k=1., dim=1.): s.T.setdefault(n, []).append([round(float(v), 2) for v in (x % s.L, y, z, k, s.r.uniform(0, 6.283), dim)] + s.mine(x))
    def shine(s, x, y, z, size, col): s.glow.append([x, y, z, size, *col] + s.mine(x))
    def light(s, at, col, watt, size, aim=(0, 0, -1), cone=None): s.lamps.append((at, col, watt, size, aim, *((cone, s.own) if s.own is not None else (cone,) if cone else ())))
    # ---- ground
    def flat(s, x0, x1, y0, y1, z, tex, tint=(1, 1, 1), step=2., at=(0, 0)): y0, y1 = sorted((y0, y1)); s.c.quad((x0, y0, z), (x1 - x0, 0, 0), (0, y1 - y0, 0), tex, tint, step, at)
    def kerb(s, y, way, tex='kerb', h=.17, w=.16, x0=0, x1=None, z=0.): # way: +1 the road is on the smaller side
        x1 = s.L if x1 is None else x1; n = int(round((x1 - x0) / 1.8)); d = (x1 - x0) / n
        for i in range(n): x = x0 + i * d; s.c.quad(*(((x, y, z), (d, 0, 0)) if way > 0 else ((x + d, y, z), (-d, 0, 0))), (0, 0, h), tex, step=3)
        s.flat(x0, x1, y, y + way * w, z + h, 'plain', (.62, .60, .56), 6.)
    def land(s, ys, zs, tex, tint=(1, 1, 1), rough=0., st=2., per=2, x0=0., x1=None): # soft ground from side to side; rough: height of its bumps
        x1 = s.L if x1 is None else x1; X = np.linspace(x0, x1, int(round((x1 - x0) / st)) + 1); ys = np.asarray(ys, float); order = np.argsort(ys); ys = ys[order]; Z = [np.broadcast_to(zs[i](X) if callable(zs[i]) else zs[i], X.shape) for i in order]; P = np.stack([np.stack([X, np.full(len(X), y), z + (rough * s.B(X, np.full(len(X), y), 9, 3) if 0 < i < len(ys) - 1 else 0)], -1) for i, (y, z) in enumerate(zip(ys, Z))], 1); t = (1 + .35 * s.B(P[..., 0], P[..., 1], 17, 3))[..., None] * np.array(tint); s.c.grid(P, tex, per, t); return P
    # ---- a wall across or along: p corner, u the direction it runs (unit), n: which way it looks is the right-hand side of u
    def wall(s, p, u, l, h, tex, tint=(1, 1, 1), step=1., at=(0, 0), kind=0): s.c.quad(p, np.asarray(u, float) * l, (0, 0, h), tex, tint, step, at, kind)
    def card(s, x0, x1, y, z0, z1, tex, long, tint=(1, 1, 1)): # a see-through strip seen from both sides, in pieces of its own length
        n = max(1, int(round((x1 - x0) / long))); d = (x1 - x0) / n; [s.c.quad((x0 + i * d, y, z0), (d, 0, 0), (0, 0, z1 - z0), tex, tint, 1.2, kind=3) for i in range(n)]
    def hedge(s, x0, x1, y, w=.8, h=.7, z=0., tex='hedge', tint=(1, 1, 1)):
        s.c.box((x0, y - w / 2 + .06, z), (x1, y + w / 2 - .06, z + h - .12), 'grass', np.array(tint) * .62, 1.2, 'z'); [s.card(x0, x1, y + a * w / 2, z, z + h, tex, 2.6, tint) for a in (-1, 1)]; n = max(1, int((x1 - x0) / 2.6)); d = (x1 - x0) / n; [s.c.quad((x0 + i * d, y - w / 2, z + h - .10), (d, 0, 0), (0, w, .06), tex, np.array(tint) * 1.1, 1.2, kind=3) for i in range(n)]
    # ---- turned shapes
    def lathe(s, at, prof, tex='marble', tint=(1, 1, 1), n=12, per=3, a0=0., a1=2 * math.pi): # prof: (radius, height) from below
        cell = max(.12, max(r for r, _ in prof) * abs(a1 - a0) / n); full = [prof[0]]                          # tall stretches are cut up, so the stone pattern keeps its shape
        for (r0, z0), (r1, z1) in zip(prof, prof[1:]): m = max(1, int(round(math.hypot(r1 - r0, z1 - z0) / cell / 1.3))); full += [(r0 + (r1 - r0) * i / m, z0 + (z1 - z0) * i / m) for i in range(1, m + 1)]
        prof = full; a = np.linspace(a0, a1, n + 1); P = np.array([[(at[0] + r * math.cos(q), at[1] + r * math.sin(q), at[2] + z) for r, z in prof] for q in a]); s.c.grid(P, tex, per, tint)
    def dome(s, x, y, z, r, tex='marble', tint=(1, 1, 1), n=14, ribs=False, tip=(1.25, .92, .35)):
        tex, k = {'cream': ('marble', (.90, .76, .56)), 'sand': ('marble', (.72, .40, .30)), 'pink': ('pink', (1, 1, 1))}.get(tex, (tex, (1, 1, 1))); tint = np.array(tint) * k   # domes are plastered smooth
        prof = [(r * 1.04, 0), (r * 1.10, .06 * r), (r * 1.02, .12 * r)] + [(r * (1.02 * math.cos(q) ** .85 + .05 * math.sin(2 * q)), r * (.12 + .92 * math.sin(q))) for q in np.linspace(.15, 1.42, 7)]; s.lathe((x, y, z), prof, tex, tint, n); t = r * 1.04; s.lathe((x, y, z + t - .03 * r), [(.17 * r, 0), (.24 * r, .05 * r), (.05 * r, .12 * r), (.12 * r, .22 * r), (.03 * r, .32 * r), (.012 * r, .62 * r)], 'plain', tip, 7)
    def column(s, x, y, z, h, r=.13, tex='sand', tint=(1, 1, 1), n=8): s.lathe((x, y, z), [(r * 1.7, 0), (r * 1.7, h * .06), (r * 1.15, h * .10), (r * 1.25, h * .16), (r, h * .22), (r * .9, h * .80), (r * 1.3, h * .88), (r * 1.8, h * .95), (r * 1.8, h)], tex, tint, n)
    def eave(s, x0, x1, y0, y1, z, out, drop, tex, tint=(1, 1, 1), thick=.10): # the wide stone sunshade around a roof
        a = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]; b = [(x0 - out, y0 - out), (x1 + out, y0 - out), (x1 + out, y1 + out), (x0 - out, y1 + out)]
        for i in range(4):
            j = (i + 1) % 4; m = max(2, int(math.dist(b[i], b[j]) / 1.) + 1); t = np.linspace(0, 1, m); lo = np.array([[b[i][k] * (1 - q) + b[j][k] * q for k in (0, 1)] + [z - drop] for q in t]); hi = np.array([[a[i][k] * (1 - q) + a[j][k] * q for k in (0, 1)] + [z] for q in t]); s.c.grid(np.stack([lo, (lo + hi) / 2, hi], 1), tex, 3, tint); s.c.grid(np.stack([hi - [0, 0, thick], lo - [0, 0, thick]], 1), tex, 3, tint); s.c.grid(np.stack([lo - [0, 0, thick], lo], 1), tex, 3, np.array(tint) * 1.12)
    def chhatri(s, x, y, z, w=2.2, h=2.2, tex='sand', tint=(1, 1, 1), cap='marble', captint=(1, 1, 1), n=1, plinth=.25): # an open pavilion under a dome
        s.c.box((x - w / 2 - .15, y - w / 2 - .15, z), (x + w / 2 + .15, y + w / 2 + .15, z + plinth), tex, tint, 1.2, 'z'); e = w / 2 - .12; q = np.linspace(-e, e, n + 1); [s.column(x + a, y + b, z + plinth, h, .085 * w ** .5, tex, tint, 7) for a in q for b in q if abs(a) > e - .01 or abs(b) > e - .01]
        for a, b, u in ((x - e, y - e, (1, 0, 0)), (x + e, y + e, (-1, 0, 0)), (x + e, y - e, (0, 1, 0)), (x - e, y + e, (0, -1, 0))): [s.scallop(np.array([a, b, z + plinth + h * .62]) + np.array(u) * (2 * e / n) * i, u, 2 * e / n, h * .38, tex, tint) for i in range(n)]
        s.eave(x - w / 2, x + w / 2, y - w / 2, y + w / 2, z + plinth + h + .12, .42 * w ** .5 * .8, .20, tex, tint); s.c.box((x - w / 2, y - w / 2, z + plinth + h), (x + w / 2, y + w / 2, z + plinth + h + .30), tex, tint, 1.2, 'z'); s.dome(x, y, z + plinth + h + .30, w * .47, cap, captint)
    def scallop(s, p, u, w, h, tex, tint=(1, 1, 1), foils=5, thick=0): # the filling between two columns with a scalloped lower edge, both sides
        p = np.asarray(p, float); u = np.asarray(u, float); t = np.linspace(0, np.pi, 19); sc = 1 - .10 * (1 - np.abs(np.cos((t - np.pi / 2) * foils))); X = w / 2 - np.cos(t) * w / 2 * np.where(sc < 1, sc, 1); X[0], X[-1] = 0, w; Z = np.sin(t) * h * .82 * sc; Z[0] = Z[-1] = 0; s.c.grid(np.stack([p + u * X[:, None] + np.array([0, 0, 1.]) * Z[:, None], p + u * X[:, None] + np.array([0, 0, h])], 1), tex, 3, tint)
    def archway(s, p, u, w, h, open_w, spring, rise, deep, tex, tint=(1, 1, 1), foils=5, inner=None, back=True, step=1.2): # a thick wall with a scalloped opening; u unit; the front is the right-hand side of u
        p, u = np.asarray(p, float), np.asarray(u, float); nrm = np.array([u[1], -u[0], 0]); side = (w - open_w) / 2; up = np.array([0, 0, 1.]); t = np.linspace(0, np.pi, 25); sc = 1 - .07 * (1 - np.abs(np.cos((t - np.pi / 2) * foils))); X = side + open_w / 2 * (1 - np.cos(t) * sc); Z = spring + np.sin(t) ** .9 * rise * (.88 * sc + .12 * np.exp(-((t - np.pi / 2) / .15) ** 2)); inner = inner or tint
        for q, uu in ((p, u),) + (((p - nrm * deep + u * w, -u),) if back else ()):
            s.c.quad(q, uu * X[0], up * h, tex, tint, step); s.c.quad(q + uu * X[-1], uu * (w - X[-1]), up * h, tex, tint, step); s.c.quad(q, uu * 0.0001, up * h, tex, tint, step); k = np.linspace(0, 1, max(2, int((h - spring) / step) + 1)); s.c.grid(np.stack([q + uu * X[:, None] + up * (Z + (h - Z) * j)[:, None] for j in k], 1), tex, 4, tint)
        edge = np.concatenate([[[X[0], 0]], np.stack([X, Z], 1), [[X[-1], 0]]]); d = np.linspace(0, 1, max(2, int(deep / 1.2) + 1)); P = np.stack([p + u * edge[:, :1] + up * edge[:, 1:] - nrm * deep * j for j in d], 1); s.c.grid(P[::-1], tex, 4, inner)
    # ---- street things
    def lamp(s, x, y, h=8., arms=((0, 1), (0, -1)), reach=1.7, col=IRON, fancy=True, bulb=(1., .80, .55), size=0., watt=0):
        c = s.c; s.lathe((x, y, 0), [(.20, 0), (.22, .30), (.13, .42), (.15, .60), (.075, .75), (.065, h * .55), (.05, h)], 'plain', col, 7)
        for ax, ay in arms:
            t = np.linspace(0, 1, 6); P = np.stack([x + ax * reach * t, y + ay * reach * t, h - .1 + .55 * np.sin(t * 2.2)], -1); [c.rod(P[i], P[i + 1], .028, 'plain', col, 5, 9) for i in range(5)]; e = P[-1]
            if fancy: c.rod(P[1] - [0, 0, .5], P[3], .016, 'plain', col, 4, 9); s.lathe((e[0], e[1], e[2] - .62), [(.02, 0), (.13, .06), (.17, .36), (.06, .50), (.03, .62)], 'bulb' if size else 'plain', (.95, .92, .84), 7)
            else: c.box((e[0] - .14 - abs(ax) * .2, e[1] - .14 - abs(ay) * .2, e[2] - .07), (e[0] + .14 + abs(ax) * .2, e[1] + .14 + abs(ay) * .2, e[2] + .02), 'plain', (.7, .7, .72), 2, faces={'z': ('bulb' if size else 'plain', (1, 1, 1))})
            if size: s.shine(e[0], e[1], e[2] - .3, size, bulb)
            if watt: s.light((e[0], e[1], e[2] - .75), bulb, watt, .35, (0, 0, -1), 2.5)
    def sign(s, x, y, tex, w, h, z=2.2, posts=2, two=False, frame=(.45, .46, .48)): # a board looking back at the driver
        [s.c.rod((x, y + a, 0), (x, y + a, z + h), .045, 'plain', frame, 6, 2) for a in ((-w * .36, w * .36) if posts == 2 else (0,))]; s.c.quad((x - .06, y + w / 2, z), (0, -w, 0), (0, 0, h), tex, step=1); s.c.quad((x - .04, y - w / 2, z), (0, w, 0), (0, 0, h), tex if two else 'plain', (1, 1, 1) if two else (.34, .35, .37), 1)
    def gantry(s, x, y0, y1, boards, h=6.4): # signs over the road: (middle, picture)
        [s.c.rod((x, y, 0), (x, y, h + 1.2), .16, 'plain', (.62, .64, .66), 8, 2) for y in (y0, y1)]; [s.c.rod((x, y0, z), (x, y1, z), .07, 'plain', (.62, .64, .66), 6, 2) for z in (h, h + 1.1)]; n = int((y1 - y0) / 1.1); [s.c.rod((x, y0 + (y1 - y0) * i / n, h + (i % 2) * 1.1), (x, y0 + (y1 - y0) * (i + 1) / n, h + (1 - i % 2) * 1.1), .035, 'plain', (.62, .64, .66), 4, 9) for i in range(n)]
        for y, tex in boards: s.c.quad((x - .22, y + 2.5, h - .35), (0, -5, 0), (0, 0, 1.56), tex, step=1.2); s.c.quad((x - .19, y - 2.5, h - .35), (0, 5, 0), (0, 0, 1.56), 'plain', (.36, .37, .39), 1.2)
    def jaliwall(s, x0, x1, y, h=1.5, tex='sand', tint=(1, 1, 1), z=0., bay=3.2, face=-1): # low boundary wall with stone lattice and posts
        n = max(1, int(round((x1 - x0) / bay))); d = (x1 - x0) / n; s.c.box((x0, y - .16, z), (x1, y + .16, z + h * .42), tex, tint, 1.2, 'z'); s.c.box((x0, y - .19, z + h * .90), (x1, y + .19, z + h), tex, np.array(tint) * 1.1, 1.6)
        for i in range(n): a = x0 + i * d; s.c.quad((a + .22, y, z + h * .42), (d - .44, 0, 0), (0, 0, h * .48), 'jali', tint, 1., kind=3); s.c.box((a - .22, y - .24, z), (a + .22, y + .24, z + h * 1.10), tex, tint, .9, 'z'); s.lathe((a, y, z + h * 1.10), [(.26, 0), (.28, .05), (.20, .10), (.16, .22), (.05, .33), (.012, .46)], tex, np.array(tint) * 1.08, 7)
    def rail(s, x0, x1, y, z=0., h=.95, long=3.2): s.card(x0, x1, y, z, z + h, 'rail', long)
    def bench(s, x, y, way=1): s.c.box((x, y - .22, .42), (x + 1.7, y + .22, .49), 'sand', step=1); [s.c.box((x + a, y - .18, .0), (x + a + .14, y + .18, .42), 'sand', step=1) for a in (.12, 1.44)]
    def block(s, x0, x1, y0, y1, h, tex, tint=(1, 1, 1), roof=(.62, .58, .54), step=2.4, kind=0, faces='xXyY', cap=.5, z=0.): # a plain building with a parapet
        at = (float(s.r.uniform(0, 20)), 0); s.c.box((x0, y0, z), (x1, y1, z + h), tex, tint, step, 'zZ' + ''.join(q for q in 'xXyY' if q not in faces), kind=kind); s.flat(x0, x1, y0, y1, z + h - .3, 'plain', roof, 4.); s.c.box((x0 - .05, y0 - .05, z + h), (x1 + .05, y1 + .05, z + h + cap), 'plain', np.array(tint) * .85, 2.4, 'zZ')
    # ---- one side of a street. way: +1 left (looks to -y), -1 right (looks to +y); y0: the building line; d: metres behind it
    def side(s, way, y0):
        class Q: pass
        q = Q(); Y = q.Y = lambda d: y0 + way * d
        def face(x0, x1, d, z0, z1, tex, tint=(1, 1, 1), step=1.2, at=(0, 0), kind=0): s.c.quad((x0 if way > 0 else x1, Y(d), z0), ((x1 - x0) * way, 0, 0), (0, 0, z1 - z0), tex, tint, step, at, kind)
        def bx(x0, x1, d0, d1, z0, z1, tex, tint=(1, 1, 1), step=1.2, skip='z', faces={}, kind=0): a, b = sorted((Y(d0), Y(d1))); s.c.box((x0, a, z0), (x1, b, z1), tex, tint, step, skip, faces, kind=kind)
        def shade(x0, x1, d, z, out, drop, tex='pink', tint=(1, 1, 1)): # a sloping stone or cloth sunshade over a front
            for k, t in ((0, 1.), (.07, .8)): s.c.quad((x0, Y(d), z - k), (x1 - x0, 0, 0), (0, -way * out, -drop), tex, np.array(tint) * t, 1.4)
            face(x0, x1, d - out, z - drop - .07, z - drop, tex, np.array(tint) * 1.1, 2.4)
        def arch(x0, x1, d, z, h, open_w, spring, rise, deep, tex, tint=(1, 1, 1), **k): s.archway((x0 if way > 0 else x1, Y(d), z), (way, 0, 0), x1 - x0, h, open_w, spring, rise, deep, tex, tint, back=False, **k)
        def ends(x0, x1, d0, d1, z0, z1, tex, tint=(1, 1, 1), step=2.4): s.wall((x0, max(Y(d0), Y(d1)), z0), (0, -1, 0), abs(d1 - d0), z1 - z0, tex, tint, step); s.wall((x1, min(Y(d0), Y(d1)), z0), (0, 1, 0), abs(d1 - d0), z1 - z0, tex, tint, step)
        q.face, q.box, q.shade, q.arch, q.ends, q.way = face, bx, shade, arch, ends, way; q.flat = lambda x0, x1, d0, d1, z, tex, tint=(1, 1, 1), step=2.: s.flat(x0, x1, Y(d0), Y(d1), z, tex, tint, step); return q
    def oriel(s, q, x, d, z, w, h, out=.8, rows=1, tex='hawa', tint=(1, 1, 1), top='dome', cols=2, cap='pink'): # a window bay standing out from the wall in three faces
        f = w * .5; a = (w - f) / 2; Y = q.Y; P = [(x - w / 2, d), (x - f / 2, d - out), (x + f / 2, d - out), (x + w / 2, d)]; rh = h / rows; P = P if q.way > 0 else P[::-1]
        for i in range(3):
            (ax, ad), (bx, bd) = P[i], P[i + 1]; n = cols if i == 1 else 1
            for r in range(rows):
                for j in range(n): t0, t1 = j / n, (j + 1) / n; A = np.array([ax + (bx - ax) * t0, Y(ad + (bd - ad) * t0), z + r * rh]); B = np.array([ax + (bx - ax) * t1, Y(ad + (bd - ad) * t1), z + r * rh]); s.c.quad(A, B - A, (0, 0, rh), tex, tint, 1.6)
            k = 1.28; A = np.array([x + (ax - x) * k, Y(d + (ad - d) * k - .05), z + h - .10]); B = np.array([x + (bx - x) * k, Y(d + (bd - d) * k - .05), z + h - .10]); A2, B2 = np.array([ax, Y(ad), z + h + .10]), np.array([bx, Y(bd), z + h + .10]); s.c.grid(np.array([[A, A2], [B, B2]]), 'pink', 1, np.array(tint) * 1.08); s.c.grid(np.array([[np.array([ax, Y(ad), z - .22]) * [.0, 1, 1] + [x + (ax - x) * .7, 0, 0], [ax, Y(ad), z]], [np.array([bx, Y(bd), z - .22]) * [.0, 1, 1] + [x + (bx - x) * .7, 0, 0], [bx, Y(bd), z]]]), 'pink', 1, np.array(tint) * .9)
        if top == 'dome': s.lathe((x, Y(d - .05), z + h + .08), [(w * .50, 0), (w * .47, .16 * w), (w * .36, .34 * w), (w * .16, .46 * w), (.03, .52 * w)], cap, np.array(tint) * 1.05, 8); s.lathe((x, Y(d - .05), z + h + .08 + .50 * w), [(.05, 0), (.07, .06), (.015, .16), (.01, .42)], 'plain', (1.25, .92, .35), 5)
    def loft(s, x, y, rings, tex='plain', tint=(1, 1, 1), n=9): # a body from cross-sections one behind the other: (along, half width, low, high)
        a = np.linspace(0, 2 * np.pi, n + 1); q = lambda v: np.sign(v) * np.abs(v) ** .72; P = np.array([[(x + d, y + w * q(np.cos(t)), (z0 + z1) / 2 + (z1 - z0) / 2 * q(np.sin(t))) for d, w, z0, z1 in rings] for t in a]); s.c.grid(P[::-1], tex, 3, tint)
    def scooter(s, x, y, col=(.6, .1, .1), lean=.05): # parked at the kerb
        c = s.c; dark = (.035, .035, .04); y2 = lambda z: y + lean * z
        for a in (0, 1.24): c.rod((x + a, y - .045, .24), (x + a, y + .045, .24), .24, 'plain', dark, 11, 2); c.rod((x + a, y - .05, .24), (x + a, y + .05, .24), .12, 'plain', (.6, .6, .62), 8, 2)
        s.loft(x, y2(.6), [(-.36, .03, .58, .64), (-.33, .09, .52, .68), (-.18, .155, .42, .74), (.05, .185, .34, .75), (.30, .165, .32, .72), (.46, .11, .30, .60), (.50, .03, .32, .50)], 'plain', col); s.loft(x, y2(.8), [(-.24, .04, .75, .79), (-.18, .12, .73, .83), (.20, .135, .72, .82), (.46, .10, .70, .78), (.52, .03, .70, .74)], 'plain', dark); c.box((x + .42, y - .12, .27), (x + .92, y + .12, .33), 'plain', dark, 1)
        s.loft(x, y2(.6), [(.86, .02, .30, .36), (.90, .17, .28, .60), (.98, .19, .34, .86), (1.05, .13, .56, .95), (1.09, .03, .80, .92)], 'plain', col); s.loft(x, y2(1.), [(.96, .03, .96, 1.02), (1.00, .11, .93, 1.07), (1.10, .10, .92, 1.05), (1.16, .03, .95, 1.0)], 'plain', col); c.rod((x + 1.24, y, .24), (x + 1.04, y2(.9), .92), .03, 'plain', (.5, .5, .5), 5, 2); s.loft(x, y, [(1.02, .03, .44, .48), (1.10, .07, .46, .54), (1.26, .075, .48, .56), (1.40, .06, .44, .50), (1.46, .02, .40, .43)], 'plain', col)
        c.rod((x + 1.0, y2(1.) - .30, 1.0), (x + 1.0, y2(1.) + .30, 1.0), .016, 'plain', dark, 5, 2); [(c.rod((x + 1.0, y2(1.) + e * .22, 1.0), (x + .97, y2(1.) + e * .30, 1.16), .008, 'plain', dark, 4, 2), c.box((x + .955, y2(1.) + e * .30 - .045, 1.13), (x + .975, y2(1.) + e * .30 + .045, 1.21), 'plain', (.12, .12, .13), 1)) for e in (-1, 1)]; c.box((x - .375, y2(.6) - .055, .585), (x - .345, y2(.6) + .055, .65), 'plain', (.55, .02, .02), 1); c.box((x - .33, y2(.5) - .10, .36), (x - .315, y2(.5) + .10, .46), 'plain', (.75, .74, .68), 1)
    def person(s, x, y, z, turn=0., top=(.5, .1, .1), low=(.05, .05, .09), sit=True, skirt=False): # a simple figure for the middle distance; turn: where it looks (0 along the road)
        c = s.c; q = lambda a, b, h: (x + a * math.cos(turn) - b * math.sin(turn), y + a * math.sin(turn) + b * math.cos(turn), z + h); skin, hair = (.30, .17, .11), (.02, .017, .016); h = .08 if sit else .84
        s.lathe(q(0, 0, h), [(.02, -.06), (.17, 0), (.155, .22), (.19, .42), (.17, .52), (.06, .58), (.05, .64)], 'plain', top, 8); s.lathe(q(.01, 0, h + .62), [(.02, 0), (.085, .05), (.10, .13), (.02, .16)], 'plain', skin, 8); s.lathe(q(-.02, 0, h + .66), [(.09, 0), (.108, .08), (.115, .14), (.085, .20), (.01, .235)], 'plain', hair, 8)
        for e in (-1, 1):
            c.rod(q(0, e * .20, h + .47), q(.05, e * .25, h + .20), .045, 'plain', top, 5, 2); c.rod(q(.05, e * .25, h + .20), q(.20, e * .17, h + .06), .036, 'plain', skin, 5, 2)
            if sit: c.rod(q(0, e * .09, .10), q(.42, e * .10, .10), .075, 'plain', low, 6, 2); c.rod(q(.42, e * .10, .10), q(.46, e * .10, -.36), .055, 'plain', low, 6, 2)
            elif not skirt: c.rod(q(0, e * .09, .86), q(.02 * e, e * .10, .04), .075, 'plain', low, 6, 2, .05)
        if skirt and not sit: s.lathe(q(0, 0, 0), [(.26, .02), (.22, .3), (.17, .7), (.17, .9)], 'plain', low, 9)
    def stupa(s, x, y, z, k=1., tint=(1, 1, 1)): # a white chorten: steps, bell, ringed spire
        c = s.c; b = lambda w, a, d, tex='white', t=tint: c.box((x - w * k, y - w * k, z + a * k), (x + w * k, y + w * k, z + d * k), tex, t, 1.2, 'z'); b(1.5, -.8, .5); b(1.62, .5, .62); b(1.35, .62, 1.0); b(1.15, 1.0, 1.32, 'plain', (.52, .12, .08)); b(1.25, 1.32, 1.44); [b(1.05 - .16 * i, 1.44 + .2 * i, 1.64 + .2 * i) for i in range(3)]
        s.lathe((x, y, z), [(.60 * k, 2.04 * k), (.66 * k, 2.1 * k), (.80 * k, 2.7 * k), (.76 * k, 2.98 * k), (.45 * k, 3.18 * k), (.2 * k, 3.22 * k)], 'white', tint, 14); b(.24, 3.18, 3.46, 'plain', (.8, .56, .2)); s.lathe((x, y, z), [q for i in range(8) for q in (((.23 - .018 * i) * k, (3.46 + .13 * i) * k), ((.17 - .015 * i) * k, (3.56 + .13 * i) * k))] + [(.30 * k, 4.52 * k), (.26 * k, 4.62 * k), (.03 * k, 4.68 * k), (.02 * k, 4.95 * k), (.09 * k, 5.05 * k), (.01 * k, 5.15 * k)], 'plain', (.72, .42, .14), 9)
    def tetrapod(s, x, y, z, k, tint=(1, 1, 1)): # sea defence: four thick legs
        a = s.r.uniform(0, 2.1); t = .35 + s.r.uniform(-.12, .12); D = [(0, 0, 1)] + [(math.cos(a + i * 2.094) * .94, math.sin(a + i * 2.094) * .94, -.33) for i in range(3)]; o = np.array([x, y, z])
        for d in D: d = np.array(d); d = np.array([d[0], d[1] * math.cos(t) - d[2] * math.sin(t), d[1] * math.sin(t) + d[2] * math.cos(t)]); s.c.rod(o, o + d * k, .40 * k, 'concrete', tint, 6, 9, .25 * k); s.c.rod(o + d * k, o + d * k * 1.03, .25 * k, 'concrete', np.array(tint) * 1.1, 6, 9, .001)
    def cart(s, x, y, goods): # a hand cart with fruit or cloth
        c = s.c; [c.rod((x + a, y + b - .03, .34), (x + a, y + b + .03, .34), .34, 'plain', (.10, .08, .07), 9, 2) for a in (.35, 1.75) for b in (-.55, .55)]; c.box((x, y - .55, .70), (x + 2.1, y + .55, .80), 'gate', (1.3, 1.1, .9), 1.); [s.lathe((x + .35 + i * .47, y + b, .80), [(.24, 0), (.20, .10), (.10, .19), (.01, .24)], 'plain', goods[(i + (b > 0)) % len(goods)], 7) for i in range(4) for b in (-.26, .26)]; [c.rod((x + a, y + b, .8), (x + a, y + b, 2.1), .02, 'plain', (.4, .3, .2), 4, 2) for a in (.06, 2.04) for b in (-.5, .5)]; c.quad((x - .15, y - .75, 2.16), (2.4, 0, 0), (0, 1.5, .0), 'awning', step=1.); c.quad((x - .15, y - .75, 1.98), (2.4, 0, 0), (0, 0, .18), 'awning', step=1.)
