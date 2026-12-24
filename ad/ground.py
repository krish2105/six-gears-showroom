"""Lays the photo's road and field flat, seen from straight above, so the car can drive over real ground for as long as it likes.
ground-road.png: 6 m along the road, 4.4 m to each side. ground-field.png: 28 m along, out to 45 m each side (squeezed towards the edges)."""
import numpy as np, os, sys; HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, '..', 'renders', 'polyhaven', 'places'); H, TURN = 1.6, np.radians(11.5)
NAME = sys.argv[1] if len(sys.argv) > 1 else 'goegap_road_8k'; f = open(os.path.join(P, NAME + '.hdr'), 'rb')
while f.readline().strip(): pass
h, w = [int(x) for x in f.readline().split()[1::2]]; b = f.read(); raw = np.empty((h, w, 4), np.uint8); i = 0
for y in range(h):
    i += 4
    for c in range(4):
        x = 0
        while x < w:
            n = b[i]
            if n > 128: raw[y, x:x + n - 128, c] = b[i + 1]; x += n - 128; i += 2
            else: raw[y, x:x + n, c] = np.frombuffer(b, np.uint8, n, i + 1); x += n; i += n + 1
img = (raw[..., :3] * np.ldexp(1., raw[..., 3].astype(int) - 136)[..., None]).astype(np.float32)
def light(img): el = (.5 - (np.arange(h // 2) + .5) / h) * np.pi; return (img[:h // 2] * (np.sin(el) * np.cos(el))[:, None, None]).sum((0, 1)) * (2 * np.pi / w) * (np.pi / h)
if NAME != 'goegap_road_8k': E = light(img); print(NAME, E); np.save(os.path.join(P, NAME + '-light.npy'), E); sys.exit()
def look(X, Y):
    az = np.arctan2(Y, X) + TURN; el = np.arctan2(-H, np.hypot(X, Y)); u = (.5 - az / (2 * np.pi)) % 1 * w - .5; v = (.5 - el / np.pi) * h - .5; a, c = np.floor(u).astype(int), np.floor(v).astype(int); fu, fv = (u - a)[..., None], (v - c)[..., None]; g = lambda p, q: img[np.clip(q, 0, h - 1), p % w]
    return (g(a, c) * (1 - fu) + g(a + 1, c) * fu) * (1 - fv) + (g(a, c + 1) * (1 - fu) + g(a + 1, c + 1) * fu) * fv
def even(a, s, keep=.0):                                                    # takes out slow brightness changes along the road, which would show as stripes once repeated
    from PIL import Image
    q = a.mean(-1); k = np.exp(-.5 * (np.arange(-3 * s, 3 * s + 1) / s) ** 2); k /= k.sum(); m = np.stack([np.convolve(np.pad(r, 3 * s, 'reflect'), k, 'valid') for r in q]); return a * (q.mean(1, keepdims=True) / np.maximum(m, 1e-4))[..., None]
def save(a, name): np.save(os.path.join(P, name + '.npy'), a.astype(np.float32)); from PIL import Image; Image.fromarray((np.clip(a / np.percentile(a, 99), 0, 1) ** (1 / 2.2) * 255).astype(np.uint8)).save(os.path.join(P, name + '-look.png')); print(name, a.shape, a.mean((0, 1)))
x, y = np.meshgrid((np.arange(1500) + .5) / 1500 * 6 + .9, 4.4 - (np.arange(1760) + .5) / 1760 * 8.8); save(even(look(x, y), 90), 'ground-road')
s = 1 - (np.arange(1600) + .5) / 1600 * 2; K = np.log1p(45 / 2.); x, y = np.meshgrid((np.arange(2800) + .5) / 2800 * 28 - 14, np.sign(s) * np.expm1(np.abs(s) * K) * 2); save(even(look(x, y), 160), 'ground-field')
E = light(img); print('light on the ground', E); np.save(os.path.join(P, 'ground-light.npy'), E)

