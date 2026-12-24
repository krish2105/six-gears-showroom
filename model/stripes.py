"""Stripe test straight from the surface maths: striped light on a mirror shows every ripple. python stripes.py OUT.png [side|rear|front|bonnet]"""
import sys, time
import numpy as np


def stripes(X, N, eye, k=26):
    d = X - eye; d /= np.linalg.norm(d, axis=-1, keepdims=True); r = d - 2 * (d * N).sum(-1, keepdims=True) * N; return np.clip(.5 + 6 * np.sin(k * np.arcsin(np.clip(r[..., 2], -1, 1))), 0, 1)


def sheet(ax, X, N, eye, at, k=26):
    eye, at = np.array(eye, float), np.array(at, float); f = at - eye; f /= np.linalg.norm(f); s = np.cross(f, [0, 0, 1.]); s /= np.linalg.norm(s); t = np.cross(s, f); d = X - eye; w = d @ f; gone = np.isnan(w); d = np.where(gone[..., None], 0, d); w = np.where(gone, 1, w); C = stripes(np.where(gone[..., None], 0, X), np.nan_to_num(N), eye, k); ax.pcolormesh(d @ s / w, d @ t / w, np.ma.masked_where(gone, C), cmap='gray', shading='gouraud', vmin=0, vmax=1, rasterized=True)


VIEWS = dict(side=((-1.4, -7.5, 1.35), (-1.35, 0, .72)), door=((-1.4, -5.0, 1.45), (-1.35, 0, .72)), rear=((-7.4, -3.4, 1.5), (-2.9, -.25, .75)), front=((3.6, -5., 1.4), (-.3, -.3, .75)))


def picture(out, parts, view='side', k=26, box=None, size=(20, 9)):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; fig, ax = plt.subplots(figsize=size); ax.set_facecolor((.6, .2, .2))
    for X, N in parts: sheet(ax, X, N, *VIEWS[view], k)
    ax.set_aspect('equal'); ax.axis('off')
    if box: ax.set_xlim(box[0], box[1]); ax.set_ylim(box[2], box[3])
    fig.tight_layout(pad=0); fig.savefig(out, dpi=90); plt.close(fig)


if __name__ == '__main__':
    t = time.time(); from rear import *; K = Skin(); print('fit', round(time.time() - t, 1)); r = np.linspace(.42, RMAX - .3, 900); u = np.r_[np.linspace(-.66, -.02, 260), np.linspace(-.02, .06, 90), np.linspace(.06, .62, 160)]; R, U_ = np.meshgrid(r, u); X, N = K.P(U_, R), K.N(U_, R); print('grid', round(time.time() - t, 1))
    for v in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['side']): picture(sys.argv[1].replace('.png', f'-{v}.png'), [(X, N)], v)
