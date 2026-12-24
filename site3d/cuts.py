"""python cuts.py [PLACE …]     where a street front may be folded when the road bends: between houses and bays, so every piece of wall stays straight.
Reads build/world-PLACE.npz, writes "folds" into build/world-PLACE.json and ../reel/page/world/PLACE.json: for each side the joints along the road, and how far from the lane the houses begin."""
import numpy as np, json, sys
RADIUS = dict(city=1100, jln=370, pinkcity=50, amer=126, statue=36, marine=259)   # the tightest bend of each road that has houses, metres
for p in sys.argv[1:] or RADIUS:
    Z = np.load(f'build/world-{p}.npz'); J = json.load(open(f'build/world-{p}.json')); L, (r0, r1) = J['L'], J['road']; ok = Z['K'] < 1000; P = Z['V'][Z['F'][ok]]; lo, hi = P.min(1), P.max(1); n = np.cross(P[:, 1] - P[:, 0], P[:, -1] - P[:, 0]); A = np.linalg.norm(n, axis=1); n /= np.maximum(A, 1e-9)[:, None]; y = P[:, :, 1].mean(1); folds = {}
    want = dict(statue=19., pinkcity=12.).get(p) or float(np.clip(np.sqrt(8 * RADIUS[p] * .2), 7, 30)); short, long = want * .55, want * 1.5
    for side, d in (('left', y - r1), ('right', r0 - y)):
        front = (np.abs(n[:, 1]) > .8) & (hi[:, 2] > 2.6) & (A > .1); h, e = np.histogram(d[front], np.arange(.5, 60, .5), weights=A[front]); big = np.flatnonzero(h > max(250, h.max() * .22))
        if not len(big): continue
        at = float(e[big[0]]); near = (d > at - .8) & (d < at + 45); w = np.exp(-(d - at).clip(0) / 14); G = np.arange(0, L, .1); cost = np.zeros(len(G) + 1)
        m = near & (np.abs(n[:, 0]) < .8) & (hi[:, 0] - lo[:, 0] > .06); a, b = np.ceil((lo[m, 0] + .02) / .1).astype(int).clip(0, len(G)), np.ceil((hi[m, 0] - .02) / .1).astype(int).clip(0, len(G)); np.add.at(cost, a, (A * w)[m] / np.maximum(hi - lo, .1)[m, 0]); np.add.at(cost, b, -(A * w)[m] / np.maximum(hi - lo, .1)[m, 0]); cost = np.cumsum(cost)[:-1]   # metres of wall a joint here would cut through
        m = near & (np.abs(n[:, 0]) > .9); post = np.zeros(len(G)); np.add.at(post, np.round(P[m][:, :, 0].mean(1) / .1).astype(int) % len(G), (A * w)[m]); post = np.maximum.reduce([np.roll(post, k) for k in (-1, 0, 1)]); score = cost - np.minimum(post, 40) * .5   # side walls and piers are the natural joints
        N = len(G); s, l = int(short * 10), int(long * 10); start = int(np.argmin(score[:l])); S2 = np.roll(score, -start); best = np.full(N + 1, 1e9); back = np.zeros(N + 1, int); best[0] = 0; pen = lambda k: ((k / 10 - want) / want) ** 2 * 14
        for i in range(s, N + 1): ks = np.arange(s, min(l, i) + 1); t = best[i - ks] + pen(ks); k = int(np.argmin(t)); best[i] = t[k] + S2[i % N]; back[i] = i - ks[k]
        c, i = [], N
        while i > 0: i = back[i]; c.append(round(float(((i + start) % N) / 10), 1))
        c = sorted(c); folds[side] = dict(at=round(at, 2), x=c); print(p.ljust(9), side.ljust(5), 'front', at, 'm from the road,', len(c), 'joints every', round(L / len(c), 1), 'm; wall cut through at a joint, metres:', np.round([cost[int(round(q * 10)) % N] for q in c], 1).tolist()[:14])
    for f in (f'build/world-{p}.json', f'../reel/page/world/{p}.json'): Q = json.load(open(f)); Q['folds'] = folds; json.dump(Q, open(f, 'w'), **(dict(separators=(',', ':')) if 'reel' in f else {}))
