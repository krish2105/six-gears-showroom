"""The fitting half of fair.py, spread over the processor cores."""
import os, sys, time, numpy as np
os.environ.setdefault('VECLIB_MAXIMUM_THREADS', '1')
from multiprocessing import Pool
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'renders', 'cache'); LONG, ACROSS, RES = [float(v) for v in os.environ.get('FAIR', '.36,.070,4.4').split(',')]; RES = np.radians(RES)
unit = lambda v: v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12); BIG = {}


def block(a):
    g, scale = a; Vq, Nq, Vs, Ns = BIG['q']; c = Vq[g].mean(0); sl = LONG * scale; sa = ACROSS * scale; R = 2.2 * sl + .05; j = np.nonzero(((Vs - c) ** 2).sum(1) < R * R)[0]; out = Nq[g].copy()
    if len(j) < 12: return g, out
    for k in range(0, len(g), 200):
        i = g[k:k + 200]; D = Vs[j][None] - Vq[i][:, None]; n0 = Nq[i]; S = Ns[j]; top = np.clip((np.abs(n0[:, 2:]) - .75) / .2, 0, 1); ax = unit(np.cross(n0, [0., 0., 1.]) * (1 - top) + top * np.array([-1., 0, 0]) * np.sign(-np.cross(n0, [0., 0., 1.])[:, :1] + 1e-9)); e1 = unit(ax - n0 * (ax * n0).sum(-1, keepdims=True)); e2 = np.cross(n0, e1); across = sa * (1 + 1.6 * top)
        u, v = (D * e1[:, None]).sum(-1) / sl, (D * e2[:, None]).sum(-1) / across; h = (D * n0[:, None]).sum(-1) / .10; d2 = u * u + v * v + h * h; near = np.exp(-(D ** 2).sum(-1) / .035 ** 2 / 2); dot = n0 @ S.T; ang = np.arccos(np.clip(dot, -1, 1)); B = np.stack([np.ones_like(u), u, v, u * u], -1); reg = np.eye(4) * [1e-9, 2e-3, 2e-3, 3e-2]; w = near * np.exp(-(ang / np.radians(14)) ** 2) + 1e-9 * (d2 < .2)
        for it in range(4):
            A = np.einsum('mk,mka,mkb->mab', w, B, B) + reg * np.maximum(w.sum(1), 1e-6)[:, None, None] * .02; X = np.linalg.solve(A, np.einsum('mk,mka,kc->mac', w, B, S)); r = np.linalg.norm(np.einsum('mka,mac->mkc', B, X) - S[None], axis=-1); w = np.exp(-d2 / 2 * (4., 2., 1., 1.)[it]) * np.exp(-(r / (RES * (2., 1.5, 1., 1.)[it])) ** 2) * (dot > .5) + 1e-12
        m = unit(X[:, 0]); a_ = np.arccos(np.clip((m * n0).sum(-1), -1, 1)); keep = np.clip((a_ - 1.5 * RES) / (1.2 * RES), 0, 1); keep = keep * keep * (3 - 2 * keep); out[k:k + 200] = unit(m * (1 - keep[:, None]) + n0 * keep[:, None])
    return g, out


def smooth(Vq, Nq, Vs, Ns, scale=1., cell=.07):
    BIG['q'] = (Vq, Nq, Vs, Ns); ij = np.floor(Vq / cell).astype(int); key = (ij[:, 0] + 500) * 10 ** 6 + (ij[:, 1] + 500) * 1000 + ij[:, 2] + 100; o = np.argsort(key); parts = np.split(o, np.nonzero(np.diff(key[o]))[0] + 1); out = Nq.copy()
    import multiprocessing as mp
    with mp.get_context('fork').Pool(8) as p:
        for g, n in p.imap_unordered(block, [(g, scale) for g in parts], chunksize=8): out[g] = n
    return out


if __name__ == '__main__':
    t0 = time.time(); z = np.load(os.path.join(CACHE, 'points.npz')); V, N, G = z['V'].astype(float), z['N'].astype(float), z['G']; right = V[:, 1] <= 1e-6; ok = right & ~G; q = np.floor(V[ok] / .017).astype(int); _, pick = np.unique(q, axis=0, return_index=True); s = np.nonzero(ok)[0][pick]; Vs, Ns = V[s], N[s]; m = Vs[:, 1] > -.60
    full = lambda A, B: (np.concatenate([A, A[m] * [1, -1, 1]]), np.concatenate([B, B[m] * [1, -1, 1]]))
    for sc in (1., .8): Ns = smooth(Vs, Ns, *full(Vs, Ns), sc)
    i = np.nonzero(ok)[0]; new = N.copy(); new[i] = smooth(V[i], N[i], *full(Vs, Ns), .55); c = ok & (np.abs(V[:, 1]) < 1e-5); new[c, 1] = 0; new = unit(new); a = np.degrees(np.arccos(np.clip((new[i] * N[i]).sum(1), -1, 1))); print('directions changed by: middle %.2f deg, 95%% under %.2f deg' % (np.median(a), np.percentile(a, 95)))
    kv = lambda A: np.round(A * 20000).astype(np.int64) @ np.array([1, 200003, 200003 ** 2 // 7]); L = np.nonzero(~right & ~G)[0]; kr = kv(V[i]); o = np.argsort(kr); kl = kv(V[L] * [1, -1, 1]); p = np.clip(np.searchsorted(kr[o], kl), 0, len(o) - 1); hit = kr[o][p] == kl; new[L[hit]] = new[i[o[p[hit]]]] * [1, -1, 1]
    # ---- windscreen and rear window: one simple curve each, the same on both sides
    q = np.load(os.path.join(CACHE, 'glass.npz')); names = sorted({k[:-2] for k in q.files}); extra = {}
    for w in ('Windscreen', 'Rear_Window'):
        g = [n for n in names if n.startswith(w)]; X, Nn = q[w + '_V'], q[w + '_N']; up = Nn[:, 2] > .2; c = X[up].mean(0); f = lambda A: (lambda a, b: np.stack([np.ones_like(a), a, a * a, b * b, a * b * b, b ** 4], -1))((A[:, 0] - c[0]) / .4, A[:, 1] / .6); s1 = Nn[up][:, 0] / Nn[up][:, 2]; s2 = Nn[up][:, 1] / Nn[up][:, 2]; b_ = X[up][:, 1] / .6; k1 = np.linalg.lstsq(f(X[up]), s1, rcond=None)[0]; k2 = np.linalg.lstsq(f(X[up])[:, :4] * b_[:, None], s2, rcond=None)[0]
        for n in g: A, m0 = q[n + '_V'], q[n + '_N']; B = f(A); m = unit(np.stack([B @ k1, (B[:, :4] * (A[:, 1:2] / .6)) @ k2, np.ones(len(A))], -1)); ok_ = (m * m0).sum(1) > (.90 if n == w else .985); extra[n] = np.where(ok_[:, None], m, m0).astype(np.float32)
        print(w, 'changed by %.2f deg' % np.degrees(np.median(np.arccos(np.clip((unit(np.stack([f(X[up]) @ k1, (f(X[up])[:, :4] * b_[:, None]) @ k2, np.ones(up.sum())], -1)) * Nn[up]).sum(1), -1, 1)))))
    cut = np.cumsum(z['size'])[:-1]; np.savez(os.path.join(CACHE, 'fair.npz'), **extra, **{str(n): v.astype(np.float32) for n, v in zip(z['names'], np.split(new, cut))}); print(f'mirrored {hit.sum()} of {len(L)}; FAIR {time.time() - t0:.0f}s')
