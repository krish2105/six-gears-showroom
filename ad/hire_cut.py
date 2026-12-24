"""Puts "This is not an ad" together (the story is in ad/hire/STORY.md): shots of the film, the live website filmed on a phone, and the new shots of hire.py.
python hire_cut.py OUT.mp4 SOUND.wav [folder of the film] [size in percent]      python hire_cut.py OUT.png PICTURE      PART=120-195 makes only that piece"""
import sys, os, subprocess, numpy as np; from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cut, hand; from cut import HERE, OUT, WAV, SRC, K, W, H, RATE, Words, ease, grade, TOP
NEW, WEB = os.path.join(HERE, 'frames', os.environ.get('NEW', 'hire')), os.path.join(HERE, '..', 'reel', 'frames', 'reel'); N = 900
# start, number of pictures, kind, name, first picture of it
PLAN = [(0, 45, 'film', 'M2', 8), (45, 45, 'film', 'M4', 6), (90, 30, 'film', 'P1', 14), (120, 75, 'dive', 'w_turn', 0), (195, 60, 'tall', 'w_turn', 75), (255, 45, 'gears', 'w_gears', 0), (300, 30, 'web', 'w_doors', 0), (330, 30, 'web', 'cabin', 16), (360, 60, 'web', 'w_drive', 6),
    (420, 15, 'web', 'pink', 12), (435, 15, 'web', 'snow', 12), (450, 15, 'web', 'salt', 10), (465, 15, 'web', 'sea', 12), (480, 90, 'make', '', 0), (570, 15, 'film', 'S2', 24), (585, 15, 'film', 'M1', 14), (600, 15, 'film', 'S5', 14), (615, 15, 'web', 'end', 62), (630, 30, 'film', 'M5', 0), (660, 105, 'film', 'H', 0), (765, 135, 'end', 'E', 0)]
S = Words; big = lambda t, y, s=124, w=600: (t, s, w, y, -.02); NOTE = 'Unofficial fan project. Not linked to Volkswagen.'
TITLES = [S(-9, 43, [big('This is not', 400), big('an ad.', 536)], 6, 4, 0, 1., .7), S(46, 90, [big('It is my', 400), big('job application.', 536)], 5, 4, 14, 1., .7), S(-9, 117, [(NOTE, 34, 520, 1478, .004)], 6, 5, 0, .80, .7),
    S(123, 172, [big('Dear Volkswagen India,', 268, 86)], 7, 9, 12, 1., .8), S(197, 253, [big('I built the Virtus', 264, 106), big('its own showroom.', 384, 106)], 5, 5, 12, 1., .9), S(257, 299, [big('Scroll to change gear.', 262, 90)], 5, 4, 12, 1., .6),
    S(301, 329, [big('Open the doors.', 262, 112)], 4, 3, 12, 1., 1.), S(331, 359, [big('Sit inside.', 262, 124)], 4, 3, 12, 1., 1.), S(362, 419, [big('A test drive before', 404, 96), big('the test drive.', 512, 96)], 5, 4, 12, 1., 1.),
    S(420, 479, [('13 roads, in the browser', 50, 560, 234, .0)], 4, 3, 0, 1., 1.1), S(419, 435, [big('Jaipur', 382, 176)], 2, 1, 16, 1., 1.), S(434, 450, [big('Ladakh', 382, 176)], 2, 1, 16, 1., 1.), S(449, 465, [big('Rann of Kutch', 376, 132)], 2, 1, 16, 1., 1.), S(464, 480, [big('Mumbai', 382, 176)], 2, 1, 16, 1., 1.),
    S(484, 524, [big('No shoot.', 390), big('No real car.', 526)], 5, 5, 12), S(530, 568, [big('Every part', 390), big('is built in 3D.', 526)], 5, 4, 12),
    S(569, 585, [big('3D.', 392, 230, 640)], 2, 1, 16, 1., .8), S(584, 600, [big('Film.', 392, 230, 640)], 2, 1, 16, 1., .9), S(599, 615, [big('Sound.', 392, 230, 640)], 2, 1, 16, 1., .8), S(614, 630, [big('Website.', 392, 220, 640)], 2, 1, 16, 1., .9),
    S(668, 761, [big('Volkswagen India,', 352, 112), big('let’s build', 486, 124), big('the next one.', 620, 124)], 9, 6, 14, 1., .9),
    S(774, 884, [('KRISHNA MATHUR', 96, 640, 336, .07), ('3D, film and web', 50, 480, 440, .0), ('six-gears-showroom.vercel.app', 54, 620, 520, -.005)], 8, 10), S(786, 884, [('Send me a message.', 62, 620, 1206, -.005)], 8, 10, 10), S(774, 884, [(NOTE, 37, 500, 1290, .004)], 8, 10, 0, .86)]


def load(p): return Image.open(p).convert('RGB')


def arr(a, w=W, h=H): return np.asarray(a if a.size == (w, h) else a.resize((w, h), Image.LANCZOS if a.width > w else Image.BICUBIC), np.float32) / 255
def last(d, i, ext):                                                                                              # the picture, or the last one there is
    while i >= 0 and not os.path.exists(p := os.path.join(d, f'{i:04d}.{ext}')): i -= 1
    return p if i >= 0 else None


SKY = (1 - np.clip((np.arange(H) / H - .10) / .30, 0, 1))[:, None, None] ** 1.1
def film(name, i): p = last(os.path.join(SRC, name), i, 'png'); return arr(load(p))
def zoom(a, k, cy=.5):
    """Closer by k around the middle; a is a picture of floats."""
    if abs(k - 1) < 1e-4: return a
    b = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); w, h = W / k, H / k; x, y = (W - w) / 2, (H - h) * cy; return np.asarray(b.resize((W, H), Image.BICUBIC, (x, y, x + w, y + h)), np.float32) / 255


def lens(a, r):
    """Out of focus like a real lens: every point becomes a small disc, and bright points stay bright."""
    r = r * K / 2
    if r < .6: return a
    s = np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)).resize((W // 2, H // 2), Image.BOX), np.float32) / 255; L = s ** 2.2; L = L / np.maximum(1.06 - L, .06); p = int(r) + 2; L = np.pad(L, ((p, p), (p, p), (0, 0)), 'edge'); h, w = L.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; yy, xx = np.minimum(yy, h - yy), np.minimum(xx, w - xx); D = np.clip(r + .5 - np.sqrt(yy * yy + xx * xx), 0, 1); D /= D.sum()
    B = np.fft.irfft2(np.fft.rfft2(L, axes=(0, 1)) * np.fft.rfft2(D)[..., None], s=(h, w), axes=(0, 1))[p:-p, p:-p]; B = np.maximum(B, 0); B = (1.06 * B / (1 + B)) ** (1 / 2.2); b = np.asarray(Image.fromarray((np.clip(B, 0, 1) * 255 + .5).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255; m = min(1., (r - .6) / 1.5); return a * (1 - m) + b * m


def solve(Q, w, h):
    """The numbers that lay a flat picture of w x h on the four points Q."""
    M, v = [], []
    for (x, y), (u, t) in zip(Q, ((0, 0), (w, 0), (w, h), (0, h))): M += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -t * x, -t * y]]; v += [u, t]
    return np.linalg.solve(np.array(M, float), np.array(v, float))


def on_phone(bg, layer, path, i, page, glass):
    """The phone over the background, and the page on its screen: laid there several times while it moves, like an open shutter."""
    p = Image.open(layer).convert('RGBA') if layer else Image.new('RGBA', (W, H)); p = p if p.size == (W, H) else p.resize((W, H), Image.LANCZOS); p = np.asarray(p, np.float32) / 255; al = p[..., 3:]; o = bg * (1 - al) + p[..., :3] * al
    Q0, _ = hand.corners(path, i / 30.); wide = float(np.linalg.norm(Q0[1] - Q0[0])) * K; w = int(min(page.width, max(240, wide * 1.25))); h = round(w * page.height / page.width); s = page.resize((w, h), Image.LANCZOS) if w < page.width else page; rd = round(hand.ROUND / hand.SCREEN[0] * w); m = Image.new('L', (w, h)); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), rd, 255); s = Image.merge('RGBA', (*s.split(), m)); T = np.array([-.245, .245]) / 30.; acc = np.zeros((H, W, 4), np.float32); n = 0
    A, B = hand.corners(path, i / 30. + T[0])[0], hand.corners(path, i / 30. + T[-1])[0]; far = float(np.linalg.norm(A - B, axis=1).max()) * K; many = int(np.clip(np.ceil(far / 1.5), 1, 44)); T = (np.arange(many) + .5) / many * (T[1] - T[0]) + T[0]
    for d in T:
        Q, seen = hand.corners(path, i / 30. + d); n += 1
        if seen: a = np.asarray(s.transform((W, H), Image.PERSPECTIVE, solve(Q * K, w, h), Image.BICUBIC), np.float32) / 255; a[..., :3] *= a[..., 3:]; acc += a
    acc /= n; m = acc[..., 3:]; r = o * glass; return o * (1 - m) + acc[..., :3] + np.clip(r, 0, 1) * m * (1 - np.clip(acc[..., :3], 0, 1))


def make(i, f):
    """Wires, clay, paint: each one wipes along the car from its nose, with a line of light at the border."""
    pic = lambda n: arr(load(p)) if (p := last(os.path.join(NEW, n), i, 'png')) else np.zeros((H, W, 3), np.float32) + .1; at = lambda a, b: 3.3 - 7.4 * float(ease(a, b, i))
    soft = float(ease(20, 28, i) if i < 45 else ease(50, 57, i)); one, two, x0 = ('WIRE', None, 0) if i < 21 else ('WIRE', 'CLAY', at(20, 42)) if i < 42 else ('CLAY', None, 0) if i < 51 else ('CLAY', 'PAINT', at(50, 73)) if i < 73 else ('PAINT', None, 0); a = grade(pic(one), 'S', f)
    if two is None or not last(os.path.join(NEW, 'WHERE'), i, 'png'): return a
    q = Image.open(last(os.path.join(NEW, 'WHERE'), i, 'png')); x = np.asarray(q, np.float32) / 65535 * 10 - 5
    if x.shape != (H, W): x = np.asarray(Image.fromarray(x).resize((W, H), Image.BILINEAR))
    b = grade(pic(two), 'S', f); m = np.clip((x - x0) / .03 + .5, 0, 1)[..., None] * soft;                                                             # the open floor in front changes gently, not at once
    g = np.hypot(*np.gradient(x)); calm = np.clip(1.8 - g * K / .14, 0, 1) * (np.abs(x) < 4.95); low = 1. - .55 * (np.arange(H) / H > .60)[:, None]
    li = (np.exp(-((x - x0) / np.maximum(.022, .9 * g)) ** 2) * 1.0 + .22 * np.exp(-np.abs(x - x0) / .16)) * calm * low * soft; li = np.asarray(Image.fromarray((np.clip(li, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7 * K)), np.float32) / 255 * .9 + li * .8; o = a * (1 - m) + b * m; return 1 - (1 - np.clip(o, 0, 1)) * (1 - np.clip(li[..., None] * np.array([1., .86, .68]), 0, 1))


def frame(f):
    s, n, kind, name, i0 = next(p for p in PLAN if p[0] <= f < p[0] + p[1]); j = f - s; i = i0 + j; hit = 1 + .045 * (1 - float(ease(-2, 9, j)))
    if kind == 'film':
        a = grade(film(name, i), name[0], f)
        if name in ('H', 'M4', 'P1'): a = a * (1 - (.42 if name == 'H' else .22) * TOP[:, None, None] * np.array([1.05, 1., .90]))
        if n == 15: a = zoom(a, hit)
    elif kind == 'web': a = arr(load(last(os.path.join(WEB, name), i, 'jpg'))); a = zoom(a, hit) if n == 15 or name == 'cabin' else a
    elif kind == 'tall': a = load(last(os.path.join(WEB, name), i, 'jpg')); h = round(W * a.height / a.width); y = (h - H) // 2; a = arr(a.resize((W, h), Image.LANCZOS).crop((0, y, W, y + H)))
    elif kind == 'dive':
        d = float(hand.ease(1.18, 2.46, i / 30.)); a = grade(film('H', i), 'H', f); a = a * (1 - .42 * TOP[:, None, None] * np.array([1.05, 1., .90])); a = zoom(lens(a, 26 * float(ease(1, 24, i)) + 10 * d), 1 + .16 * d, .55)
        a = on_phone(a, last(os.path.join(NEW, 'DIVE'), i, 'png'), hand.dive, i, load(last(os.path.join(WEB, name), i, 'jpg')), .42 * (1 - d))
    elif kind == 'gears': a = grade(film('S6', 10 + i), 'S', f); a = lens(a, 30); a = on_phone(zoom(a, 1.05), last(os.path.join(NEW, 'GEARS'), i, 'png'), hand.gears, i, load(last(os.path.join(WEB, name), i, 'jpg')), .5)
    elif kind == 'make': a = make(i, f)
    else: q = float(np.interp(i, [0, 112, 134], [0, 84, 104])); k = q - int(q); a = film('E', int(q)); a = grade(a if k < .01 else a * (1 - k) + film('E', int(q) + 1) * k, 'E', f)          # the film's last shot, held a second longer: it hardly moves, so two neighbours mix without a trace
    dark = {'w_turn': .50, 'pink': .34, 'snow': .34, 'salt': .40, 'sea': .40, 'w_drive': .30, 'w_doors': .30, 'cabin': .45}.get(name, 0.) if kind in ('tall', 'web') else 0.
    if dark: a = a * (1 - dark * SKY * (float(ease(0, 12, j)) if kind == 'tall' else 1.))                                      # a little shade behind white words
    if f < 3: a = a + (1 - a) * (.10, .05, .02)[f] * np.array([1, .93, .82])
    if s == f - j and s in (195, 420, 435, 450, 465, 585, 660) and j < 3: a = a + (1 - a) * (.10, .05, .02)[j]                       # a blink of light on the strong cuts
    if f > 882: a = a * float(1 - ease(884, 897, f))
    for w in TITLES: a = w.on(a, f)
    return (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)


if __name__ == '__main__':
    assert [p[0] for p in PLAN] + [N] == [0] + [p[0] + p[1] for p in PLAN]
    if OUT.endswith('.png'): Image.fromarray(frame(int(WAV))).save(OUT); sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    if WAV == 'sheet':                                                                                             # a contact sheet:  hire_cut.py OUT.jpg sheet, every PART=from-to-step
        A, B, st = [int(v) for v in os.environ.get('PART', '0-900-15').split('-')]; w = 216; h = 384
        with ThreadPoolExecutor(6) as ex: P = list(ex.map(lambda f: Image.fromarray(frame(f)).resize((w, h), Image.LANCZOS), range(A, B, st)))
        c = Image.new('RGB', (10 * (w + 4), -(-len(P) // 10) * (h + 4))); [c.paste(p, (k % 10 * (w + 4), k // 10 * (h + 4))) for k, p in enumerate(P)]; c.save(OUT, quality=90); sys.exit()
    q = ['-crf', os.environ.get('CRF', '15')] if not RATE else ['-b:v', RATE, '-maxrate', str(int(RATE[:-1]) * 2) + 'k', '-bufsize', str(int(RATE[:-1]) * 3) + 'k']; A, B = [int(v) for v in os.environ.get('PART', f'0-{N}').split('-')]
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(A / 30), '-i', WAV, '-c:v', 'libx264', '-preset', 'slow', *q, '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.2', '-g', '30', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str((B - A) / 30), OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(6) as ex:
        for i in range(A, B, 30): [p.stdin.write(b.tobytes()) for b in ex.map(frame, range(i, min(B, i + 30)))]
    p.stdin.close(); sys.exit(p.wait())
