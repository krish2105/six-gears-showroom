"""The car's outline from above as one line of points, in metres, x to the right and y down, nose up.  python motion/outline.py"""
import json, os, numpy as np; from PIL import Image; from matplotlib import contour as _; import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H = os.path.dirname(os.path.abspath(__file__)); a = np.asarray(Image.open(os.path.join(H, 'frames/TOP/0000.png')))[..., 3] / 255.; h, w = a.shape; m = h / 5.12; c = plt.contour(a, [.93]).allsegs[0]; p = max(c, key=len); p = (p - [w / 2, h / 2]) / m
s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(p, axis=0).T))]); u = np.linspace(0, s[-1], 900); q = np.stack([np.interp(u, s, p[:, i]) for i in (0, 1)], 1)
for _i in range(2): q = (np.roll(q, 1, 0) + q * 2 + np.roll(q, -1, 0)) / 4
i = np.argmin(q[:, 1] + 1e-3 * abs(q[:, 0])); q = np.roll(q, -i, 0); q = q if q[20, 0] > 0 else q[::-1]; json.dump(dict(line=q.round(4).tolist(), box=[*q.min(0).round(3).tolist(), *q.max(0).round(3).tolist()], m=m), open(os.path.join(H, 'src/outline.json'), 'w'), separators=(',', ':')); print(q.min(0), q.max(0), len(q))
