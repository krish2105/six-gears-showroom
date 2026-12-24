"""The two skies as half-size numbers: a third of the memory. The sun's few brightest points do not fit into these numbers, so their extra light is shared with the points beside them."""
import sys, os, numpy as np, OpenImageIO as oiio
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'renders', 'polyhaven', 'places')
for n in ('goegap_road_8k', 'pink_sunrise_8k'):
    i = oiio.ImageInput.open(os.path.join(P, n + '.hdr')); a = np.asarray(i.read_image(0, 3, 'float')).reshape(i.spec().height, i.spec().width, 3).copy(); i.close(); before = a.sum((0, 1), dtype=np.float64); top = 60000.; r = 0
    while a.max() > top * 1.04:
        y, x = np.where(a.max(-1) > top); y0, y1, x0, x1 = y.min() - 3, y.max() + 4, x.min() - 3, x.max() + 4; w = a[y0:y1, x0:x1]; ex = np.maximum(w - top, 0); w -= ex; s = sum(np.roll(ex, (p, q), (0, 1)) for p in (-1, 0, 1) for q in (-1, 0, 1)) / 9; w += s; r += 1
    print(n, 'rounds', r, 'light kept', a.sum((0, 1), dtype=np.float64) / before); sp = oiio.ImageSpec(a.shape[1], a.shape[0], 3, 'half'); sp.attribute('compression', 'zip'); o = oiio.ImageOutput.create(n + '.exr'); o.open(os.path.join(P, n + '.exr'), sp); o.write_image(a); o.close()
