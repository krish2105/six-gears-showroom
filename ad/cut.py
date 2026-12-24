"""Puts the film together: colour, a little lens and grain, the words, the sound.
python cut.py OUT.mp4 SOUND.wav [folder] [size in percent]      Missing pictures take the last one before them, so a rough cut works too."""
import sys, os, subprocess, numpy as np; from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); OUT, WAV = sys.argv[1:3]; SRC = os.path.join(HERE, 'frames', sys.argv[3] if len(sys.argv) > 3 else 'full'); K = float(sys.argv[4]) / 100 if len(sys.argv) > 4 else 1.; W, H = round(1080 * K / 2) * 2, round(1920 * K / 2) * 2; RATE = os.environ.get('RATE', '')
CUTS = dict(S1=(0, 75), S2=(75, 45), S3=(120, 45), S4=(165, 30), S5=(195, 45), S6=(240, 60), D1=(300, 60), D2=(360, 45), M1=(405, 45), M2=(450, 60), M3=(510, 45), M4=(555, 60), M5=(615, 30), P1=(645, 45), H=(690, 105), E=(795, 105)); N = 900
ease = lambda a, b, x: (lambda u: u * u * (3 - 2 * u))(np.clip((x - a) / (b - a), 0, 1))
def font(size, w=500): t = ImageFont.truetype(os.path.join(HERE, '..', 'reel', 'page', 'fonts', 'hanken.woff2'), round(size * K)); t.set_variation_by_axes([w]); return t


class Words:
    """One group of words as a soft-edged mask. Lines: (text, size, weight, y of the middle, letter gap)."""
    def __init__(s, start, end, lines, fin=8, out=7, rise=10, alpha=1., shade=0.):
        s.a, s.b, s.fin, s.out, s.rise, s.alpha = start, end, fin, out, rise, alpha; m = Image.new('L', (W, H)); d = ImageDraw.Draw(m)
        for t, size, w, y, gap in lines:
            f = font(size, w); g = gap * size * K; wide = sum(f.getlength(c) for c in t) + g * (len(t) - 1); assert wide < W * .93, (t, wide / W); x = (W - wide) / 2
            for i, c in enumerate(t): d.text((x + f.getlength(t[:i + 1]) - f.getlength(c) + g * i, y * K), c, 255, f, 'lm')
        s.m = np.asarray(m, np.float32) / 255; s.sh = np.asarray(m.filter(ImageFilter.GaussianBlur(26 * K)), np.float32) / 255 * shade
    def on(s, img, f):
        v = float(ease(s.a, s.a + s.fin, f) * (1 - ease(s.b - s.out, s.b, f))) * s.alpha
        if v <= 0: return img
        up = round((1 - float(ease(s.a, s.a + s.fin * 1.6, f))) * s.rise * K); m, sh = (np.roll(q, up, 0) for q in (s.m, s.sh)); return img * (1 - (sh * v * .55)[..., None]) * (1 - (m * v)[..., None]) + np.array([1., .985, .96]) * (m * v)[..., None]


TITLES = [Words(32, 72, [('5:42 AM', 168, 480, 560, -.02)], 7, 6), Words(125, 162, [('The city is asleep.', 88, 500, 440, -.012)]), Words(250, 295, [('The road is not.', 88, 500, 470, -.012)]),
    Words(715, 790, [('Some alarms', 120, 600, 430, -.02), ('are worth it.', 120, 600, 564, -.02)], 10, 8, 14, 1., .9),
    Words(812, 880, [('TOPLINE', 126, 640, 390, .17), ('Drive it yourself', 46, 450, 500, .0), ('six-gears-showroom.vercel.app', 52, 600, 566, -.005)], 10, 10), Words(807, 882, [('Made by Krishna Mathur', 52, 620, 1204, .0), ('Unofficial fan film. Not linked to Volkswagen.', 37, 500, 1276, .004)], 10, 10, 0, .86)]

# colour: cool shadows, warm lights, a touch deeper; the same recipe over every shot so they belong together
yy, xx = np.mgrid[0:H, 0:W]; VIG = 1 - .30 * np.clip(((xx / W - .5) / .78) ** 2 + ((yy / H - .5) / .74) ** 2, 0, 1)[..., None] ** 1.4
LOOK = dict(S=(1.10, 1.06, 0.), E=(1.10, 1.06, 0.), D=(1.12, 1.05, .0), M=(1.06, 1.06, .012), P=(1.06, 1.06, .012), H=(1.05, 1.06, .012))
rng = np.random.default_rng(3); GR = [rng.normal(0, 1, (H, W)).astype(np.float32) for _ in range(7)]
def grade(a, key, f):
    gain, sat, lift = LOOK[key]; a = a * gain; L = (a @ np.array([.2126, .7152, .0722], np.float32))[..., None]; a = L + (a - L) * sat; t = np.clip(L, 0, 1); a = a + (np.array([-.012, .002, .016]) * (1 - t) ** 3 * np.minimum(1, t * 14) + np.array([.022, .006, -.020]) * t ** 1.5) + lift * (1 - t) ** 4 * np.array([.8, .9, 1.2]); a = a * VIG
    a = np.where(a > .82, .82 + .18 * np.tanh((a - .82) / .18), a); return a + (GR[f % 7] * .0070 * (.35 + .65 * np.sqrt(np.clip(4 * t[..., 0] * (1 - t[..., 0]), 0, 1))))[..., None]


TOP = (1 - np.clip(np.arange(H) / H / .42, 0, 1)) ** 1.2                                                  # a filter on the lens that holds back the bright sky


def picture(f):
    name = next(k for k, (s, n) in CUTS.items() if s <= f < s + n); i = f - CUTS[name][0]
    while i >= 0 and not os.path.exists(p := os.path.join(SRC, name, f'{i:04d}.png')): i -= 1
    if i < 0: return name, np.zeros((H, W, 3), np.float32) + .1                                                  # not rendered yet: grey
    a = Image.open(p).convert('RGB'); return name, np.asarray(a if a.size == (W, H) else a.resize((W, H), Image.BICUBIC), np.float32) / 255


def frame(f):
    name, a = picture(f); a = grade(a, name[0], f)
    if name in ('H', 'M4', 'P1'): a = a * (1 - (.42 if name == 'H' else .22) * TOP[:, None, None] * np.array([1.05, 1., .90]))
    if f < 10: a = a * float(ease(-1, 10, f))
    if 405 <= f < 408: a = a + (1 - a) * (.20, .12, .05)[f - 405] * np.array([1, .93, .82])                 # the sun hits the lens
    if f > 875: a = a * float(1 - ease(879, 895, f))
    for w in TITLES: a = w.on(a, f)
    return (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)


if __name__ == '__main__':
    if OUT.endswith('.png'): Image.fromarray(frame(int(WAV))).save(OUT); sys.exit()
    from concurrent.futures import ThreadPoolExecutor
    q = ['-crf', os.environ.get('CRF', '15')] if not RATE else ['-b:v', RATE, '-maxrate', str(int(RATE[:-1]) * 2) + 'k', '-bufsize', str(int(RATE[:-1]) * 3) + 'k']
    A, B = [int(v) for v in os.environ.get('PART', f'0-{N}').split('-')]                                       # PART=555-690 makes only that piece
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', str(A / 30), '-i', WAV, '-c:v', 'libx264', '-preset', 'slow', *q, '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-level', '4.2', '-g', '30', '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', '-t', str((B - A) / 30), OUT], stdin=subprocess.PIPE)
    with ThreadPoolExecutor(6) as ex:
        for i in range(A, B, 30): [p.stdin.write(b.tobytes()) for b in ex.map(frame, range(i, min(B, i + 30)))]
    p.stdin.close(); sys.exit(p.wait())
