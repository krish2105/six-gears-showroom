"""Smooths the grain in the blurred edges of the cut-out car, where Blender's own cleaner does not reach (it leaves the see-through part alone).   python clean.py SHOT
Sharp edges stay as they are: only places where nearly everything around is half see-through are touched."""
import sys, os, glob, numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
def blur(x, r):
    n = int(2.5 * r + .5); k = np.exp(-.5 * (np.arange(-n, n + 1) / r) ** 2).astype(np.float32); k /= k.sum()
    for ax in (0, 1): p = np.pad(x, [(n, n) if d == ax else (0, 0) for d in range(3)], 'edge'); m = x.shape[ax]; x = sum(w * (p[i:i + m] if ax == 0 else p[:, i:i + m]) for i, w in enumerate(k))
    return x
def one(f):
    out = f.replace('/frames/', '/frames/clean/')
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(f): return 0
    x = np.asarray(Image.open(f).convert('RGBA')).astype(np.float32) / 255; a = x[..., 3:]; p = np.concatenate([x[..., :3] * a, a], -1)
    half = ((a > .02) & (a < .98)).astype(np.float32); near = blur(half, 3.); w = np.clip((near - .55) / .3, 0, 1); q = p + (blur(p, 2.6) - p) * blur(w, 1.5); A = q[..., 3:]; y = np.concatenate([q[..., :3] / np.maximum(A, 1e-4), A], -1)
    os.makedirs(os.path.dirname(out), exist_ok=True); Image.fromarray((np.clip(y, 0, 1) * 255 + .5).astype('uint8')).save(out + '.tmp', 'PNG', compress_level=2); os.replace(out + '.tmp', out); return 1
if __name__ == '__main__':
    for shot in sys.argv[1:]:
        fs = sorted(glob.glob(f'{HERE}/frames/{shot}/*.png'))
        with ProcessPoolExecutor(5) as ex: print(shot, len(fs), 'pictures,', sum(ex.map(one, fs)), 'new')
