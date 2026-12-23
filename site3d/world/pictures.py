"""python pictures.py PLACE …     road light and picture sheet of a place, and its trees, as small pictures for the page. Light is stored as its square root, 1 = TOP"""
import sys, os, json, glob, numpy as np; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'build'); O = os.path.join(H, '..', '..', 'reel', 'page', 'world'); os.makedirs(O, exist_ok=True); TOP = 6.; enc = lambda L, top: (np.sqrt(np.clip(L / top, 0, 1)) * 255 + .5).astype(np.uint8)
for place in sys.argv[1:]:
    Z = np.load(f'{B}/world-{place}.npz'); R = Z['R'][::-1]; Image.fromarray(enc(R, TOP)).save(f'{O}/{place}-road.webp', quality=92, method=6); f = f'{B}/sheet-{place}.png'
    if os.path.exists(f): im = Image.open(f); w = im.getbbox() and np.asarray(im); im.save(f'{O}/{place}-sheet.webp', quality=82, method=6, exact=True, alpha_quality=90)
    info = {}
    for t in sorted(glob.glob(f'{B}/trees/{place}-*.npz')):
        d = np.load(t); a = d['a'].astype(np.float32); n = os.path.basename(t)[:-4].split('-')[1]; al = a[..., 3:]; c = np.where(al > .02, a[..., :3] / np.maximum(al, .02), 0); top = float(np.percentile(c[al[..., 0] > .5], 99.6)); 
        for _ in range(6): # colour runs a little past the edge, so no dark rim shows
            hole = al[..., 0] < .02 if _ == 0 else c.sum(-1) == 0; s = np.zeros_like(c); w = np.zeros(c.shape[:2] + (1,), np.float32)
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): q = np.roll(c, (dy, dx), (0, 1)); k = (q.sum(-1, keepdims=True) > 0).astype(np.float32); s += q * k; w += k
            c = np.where(hole[..., None] & (w > 0), s / np.maximum(w, 1), c)
        Image.fromarray(np.dstack([enc(c, top), (np.clip(al, 0, 1) * 255).astype(np.uint8)])).save(f'{O}/{place}-{n}.webp', quality=80, method=6, exact=True, alpha_quality=88); info[n] = dict(size=float(d['size']), tall=float(d['tall']), top=round(top, 4))
    j = f'{O}/{place}.json'; J = json.load(open(j)); J['trees'] = info; json.dump(J, open(j, 'w'), separators=(',', ':')); print(place, {os.path.basename(q): round(os.path.getsize(q) / 1e3) for q in glob.glob(f'{O}/{place}*')}, 'kB', info)
