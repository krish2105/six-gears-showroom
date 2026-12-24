"""python pictures.py PLACE …     road light and picture sheet of a place, and its trees, as small pictures for the page. Light is stored as its square root, 1 = TOP"""
import sys, os, json, glob, numpy as np; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); B = os.path.join(H, '..', 'build'); O = os.path.join(H, '..', '..', 'reel', 'page', 'world'); os.makedirs(O, exist_ok=True); TOP = 6.; enc = lambda L, top: (np.sqrt(np.clip(L / top, 0, 1)) * 255 + .5).astype(np.uint8)
def sprite(t, to): # one plant from eight sides
    d = np.load(t); a = d['a'].astype(np.float32); al = a[..., 3:]; c = np.where(al > .02, a[..., :3] / np.maximum(al, .02), 0); top = float(np.percentile(c[al[..., 0] > .5], 99.6))
    for _ in range(6): # colour runs a little past the edge, so no dark rim shows
        hole = al[..., 0] < .02 if _ == 0 else c.sum(-1) == 0; s = np.zeros_like(c); w = np.zeros(c.shape[:2] + (1,), np.float32)
        for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): q = np.roll(c, (dy, dx), (0, 1)); k = (q.sum(-1, keepdims=True) > 0).astype(np.float32); s += q * k; w += k
        c = np.where(hole[..., None] & (w > 0), s / np.maximum(w, 1), c)
    Image.fromarray(np.dstack([enc(c, top), (np.clip(al, 0, 1) * 255).astype(np.uint8)])).resize((1536, 768), Image.LANCZOS).save(to, quality=66, method=6, exact=True, alpha_quality=70); return dict(size=float(d['size']), tall=float(d['tall']), top=round(top, 4))
if sys.argv[1] == '--rings': # python pictures.py --rings NAME …     far land
    for n in sys.argv[2:]: d = np.load(f'{B}/ring-{n}.npz'); a = d['a']; al = np.clip(a[..., 3:], 0, 1); c = np.where(al > .01, a[..., :3] / np.maximum(al, .01), 0); lum = c.max(-1)[al[..., 0] > .05]; top = float(np.percentile(lum, 99.9)); Image.fromarray(np.dstack([enc(c, top), (al * 255).round().astype(np.uint8)])).save(f'{O}/{n}-ring.webp', quality=78, method=6, exact=True, alpha_quality=90); json.dump(dict(top=round(top, 3), low=float(d['low']), high=float(d['high'])), open(f'{O}/{n}-ring.json', 'w')); print(n, top, os.path.getsize(f'{O}/{n}-ring.webp') // 1000, 'kB')
    sys.exit()
if sys.argv[1] == '--plants': # python pictures.py --plants SET …     plants several roads share, lit by one sky
    for kind in sys.argv[2:]:
        info = {}
        for t in sorted(glob.glob(f'{B}/trees/{kind}-*.npz')): n = os.path.basename(t)[:-4].split('-')[1]; info[n] = dict(file=f'plant-{kind}-{n}', **sprite(t, f'{O}/plant-{kind}-{n}.webp'))
        for old, n in dict(day=[('dubai', 'date'), ('dubai', 'bush')], dusk=[('coast', 'coconut'), ('coast', 'small'), ('coast', 'bush')]).get(kind, []): info[n] = dict(file=f'{old}-{n}', **json.load(open(f'{O}/{old}.json'))['trees'][n])
        json.dump(info, open(f'{O}/plants-{kind}.json', 'w'), separators=(',', ':')); print(kind, {n: round(os.path.getsize(f"{O}/{q['file']}.webp") / 1e3) for n, q in info.items()}, 'kB')
    sys.exit()
for place in sys.argv[1:]:
    Z = np.load(f'{B}/world-{place}.npz'); R = Z['R'][::-1]; Image.fromarray(enc(R, TOP)).save(f'{O}/{place}-road.webp', quality=92, method=6); f = f'{B}/sheet-{place}.png'; sh = json.load(open(f'{B}/world-{place}.json')).get('sheet'); sh and Image.open(f'{B}/sheet-{sh}.png').save(f'{O}/{sh}-sheet.webp', quality=80, method=6, exact=True, alpha_quality=90)
    if os.path.exists(f): im = Image.open(f); w = im.getbbox() and np.asarray(im); im.save(f'{O}/{place}-sheet.webp', quality=82, method=6, exact=True, alpha_quality=90)
    info = {}
    for t in sorted(glob.glob(f'{B}/trees/{place}-*.npz')):
        d = np.load(t); a = d['a'].astype(np.float32); n = os.path.basename(t)[:-4].split('-')[1]; al = a[..., 3:]; c = np.where(al > .02, a[..., :3] / np.maximum(al, .02), 0); top = float(np.percentile(c[al[..., 0] > .5], 99.6)); 
        for _ in range(6): # colour runs a little past the edge, so no dark rim shows
            hole = al[..., 0] < .02 if _ == 0 else c.sum(-1) == 0; s = np.zeros_like(c); w = np.zeros(c.shape[:2] + (1,), np.float32)
            for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): q = np.roll(c, (dy, dx), (0, 1)); k = (q.sum(-1, keepdims=True) > 0).astype(np.float32); s += q * k; w += k
            c = np.where(hole[..., None] & (w > 0), s / np.maximum(w, 1), c)
        Image.fromarray(np.dstack([enc(c, top), (np.clip(al, 0, 1) * 255).astype(np.uint8)])).save(f'{O}/{place}-{n}.webp', quality=80 if a.shape[0] < 1200 else 58, method=6, exact=True, alpha_quality=88 if a.shape[0] < 1200 else 70); info[n] = dict(size=float(d['size']), tall=float(d['tall']), top=round(top, 4))
    j = f'{O}/{place}.json'; J = json.load(open(j)); J['trees'] = info; json.dump(J, open(j, 'w'), separators=(',', ':')); print(place, {os.path.basename(q): round(os.path.getsize(q) / 1e3) for q in glob.glob(f'{O}/{place}*')}, 'kB', info)
