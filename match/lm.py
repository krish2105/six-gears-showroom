"""A small Levenberg-Marquardt solver with a soft-L1 loss, so nothing extra has to be installed."""
import numpy as np


class Result:
    def __init__(self, x, cost): self.x, self.cost = x, cost


def cost_of(r): return float(np.sum(np.sqrt(1 + r * r) - 1))


def least_squares(fn, x, max_nfev=200, **_):
    x = np.array(x, float); lam = 1e-2; r = fn(x); c = cost_of(r)
    for _ in range(max_nfev):
        h = 1e-6 * np.maximum(1, np.abs(x)); J = np.empty((len(r), len(x)))
        for i in range(len(x)):
            y = x.copy(); y[i] += h[i]; J[:, i] = (fn(y) - r) / h[i]
        w = 1 / np.sqrt(1 + r * r); A = J.T @ (w[:, None] * J); g = J.T @ (w * r); D = np.diag(np.maximum(np.diag(A), 1e-9)); done = False
        for _ in range(12):
            step = np.linalg.solve(A + lam * D, -g); rn = fn(x + step); cn = cost_of(rn)
            if np.isfinite(cn) and cn < c:
                done = c - cn < 1e-9 * (1 + c); x, r, c = x + step, rn, cn; lam = max(lam * .3, 1e-9); break
            lam *= 4
        else: break
        if done: break
    return Result(x, c)
