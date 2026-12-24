"""places.py NAME SOURCE [EXPOSURE]   turns a 4096-wide HDR photograph (Poly Haven, CC0) into what the page loads:
hdri/NAME.webp 4096 wide (the picture, bright parts folded in with x/(1+x); saved finely, or a calm sky turns into blocks), hdri/NAME-e.hdr 256 wide (the light), and where the sun is."""
import sys, os, json, numpy as np; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, '..', 'reel', 'page', 'hdri'); SRC = os.path.join(H, '..', 'renders', 'polyhaven', 'places')
def read(p):
    b = open(p, 'rb').read(); i = b.index(b'\n\n') + 2; j = b.index(b'\n', i); h, w = [int(v) for v in b[i:j].split()[1::2]]; d = np.frombuffer(b, np.uint8, offset=j + 1); A = np.empty((h, w, 4), np.uint8); k = 0; D = d.tobytes()
    for y in range(h):
        k += 4
        for c in range(4):
            x = 0; row = bytearray()
            while x < w:
                n = D[k]; k += 1
                if n > 128: row += D[k:k + 1] * (n - 128); x += n - 128; k += 1
                else: row += D[k:k + n]; x += n; k += n
            A[y, :, c] = np.frombuffer(row, np.uint8)
    return np.ldexp(A[..., :3].astype(np.float32) + .5, A[..., 3:].astype(np.int32) - 136) * (A[..., 3:] > 0)
def write(p, L):
    m = L.max(-1); f, e = np.frexp(np.maximum(m, 1e-9)); s = f * 256. / np.maximum(m, 1e-9); R = np.concatenate([np.clip(L * s[..., None], 0, 255), (e + 128)[..., None]], -1).astype(np.uint8); R[m < 1e-8] = 0; open(p, 'wb').write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n' % L.shape[:2] + R.tobytes())
def half(L): return (L[::2, ::2] + L[1::2, ::2] + L[::2, 1::2] + L[1::2, 1::2]) / 4
name, src = sys.argv[1:3]; ex = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; Q = int(os.environ.get('Q', 95)); L = read(os.path.join(SRC, src + '.hdr')); h, w = L.shape[:2]; lat = np.cos((np.arange(h) + .5) / h * np.pi - np.pi / 2)[:, None]
lum = L @ np.array([.2126, .7152, .0722], np.float32); mean = float((lum * lat).sum() / (lat.sum() * w)); L = L * ex * .5 / mean; lum *= ex * .5 / mean                                       # every place about equally bright on average
q = half(half(half(L))); ql = q @ np.array([.2126, .7152, .0722]); y, x = np.unravel_index(ql[:int(q.shape[0] * .55)].argmax(), ql[:int(q.shape[0] * .55)].shape); az, el = (x + .5) / q.shape[1], .5 - (y + .5) / q.shape[0]; peak = float(lum.max())
v = L / (1 + L); img = (np.clip(v, 0, 1) ** (1 / 2.2) * 255 + np.random.default_rng(1).uniform(0, 1, v.shape)).clip(0, 255).astype(np.uint8); im = Image.fromarray(img); im.save(f'{OUT}/{name}.webp', quality=Q, method=6)
e = L
while e.shape[0] > 128: e = half(e)
write(f'{OUT}/{name}-e.hdr', np.minimum(e, 400)); print(name, 'sun at u %.3f up %.1f deg' % (az, el * 180), 'peak %.0f' % peak, 'kB', [round(os.path.getsize(f'{OUT}/{name}{s}') / 1e3) for s in ('.webp', '-e.hdr')])
