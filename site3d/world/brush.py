"""Brushes for the picture sheets of the Indian roads: grain, scalloped arches, lattice, flowers, leaves, glass fronts, road signs."""
from sheet import *; import math
r = np.random.default_rng(21); PINK, WHITE_, CREAM = (200, 137, 118), (246, 232, 216), (240, 226, 196); K = 2
lerp = lambda a, b, t: tuple(int(p + (q - p) * t) for p, q in zip(a, b)); new = lambda w, h, c, a=255: Image.new('RGBA', (w * K, h * K), (*c, a)); fin = lambda im: im.resize((im.width // K, im.height // K), Image.LANCZOS)
clear = lambda w, h, c: new(w, h, c, 0)
def grain(im, much=.10, soft=3): # nothing is one flat colour
    a = np.asarray(im).astype(float); h, w = a.shape[:2]; n = sum(np.asarray(Image.fromarray((r.random((max(2, h // q), max(2, w // q))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)).astype(float) / 255 - .5 for q in (soft, soft * 7, soft * 40)); a[..., :3] *= (1 + much * n)[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def arch(cx, foot, w, spring, rise, foils=4, n=160): # a scalloped Rajput arch: outline from the left foot over the point to the right foot
    t = np.linspace(0, np.pi, n); sc = 1 - .085 * (1 - np.abs(np.cos((t - np.pi / 2) * (2 * foils - 3)))); x = -np.cos(t) * w / 2 * sc; y = np.sin(t) ** .92 * rise * (.86 * sc + .14 * np.exp(-((t - np.pi / 2) / .16) ** 2)); return [(cx - w / 2 * .915, foot), (cx - w / 2 * .915, spring)] + [(cx + a, spring - b) for a, b in zip(x, y)] + [(cx + w / 2 * .915, spring), (cx + w / 2 * .915, foot)]
def lattice(d, box, step, col, wide=3, kind=0): # stone lattice
    x0, y0, x1, y1 = box
    for i in range(-int((y1 - y0) / step) - 1, int((x1 - x0) / step) + 2): d.line([x0 + i * step, y0, x0 + i * step + (y1 - y0), y1], fill=col, width=wide); d.line([x0 + i * step + (y1 - y0), y0, x0 + i * step, y1], fill=col, width=wide)
    if kind: [d.line([x0 + i * step, y0, x0 + i * step, y1], fill=col, width=wide) for i in range(int((x1 - x0) / step) + 1)]
def clip(im, pts, inner): m = Image.new('L', im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); im.paste(inner, (0, 0), m)
def flower(d, x, y, s, c): [d.ellipse([x + math.cos(a) * s * .62 - s * .36, y + math.sin(a) * s * .62 - s * .36, x + math.cos(a) * s * .62 + s * .36, y + math.sin(a) * s * .62 + s * .36], fill=c) for a in np.arange(6) * math.pi / 3]; d.ellipse([x - s * .26, y - s * .26, x + s * .26, y + s * .26], fill=lerp(c, PINK, .8))
def border(d, box, c, w): d.rectangle(box, outline=c, width=w)
def tone(n, s, col, contrast=.6, keep=.25): a = np.asarray(photo(n, s)).astype(float); g = a.mean(-1, keepdims=True); m = g.mean(); a = (g + (a - g) * keep - m) * contrast; return Image.fromarray((np.array(col) + a * np.array(col) / max(col) * 1.0).clip(0, 255).astype(np.uint8))
def office(w, h, glass, frame, cols, rows, lit=0.): # one repeat of a glass front; alpha shows how much sky it mirrors
    im = new(w, h, frame); d = ImageDraw.Draw(im); cw, ch = w * K / cols, h * K / rows
    for i in range(cols):
        for j in range(rows): t = r.random(); a = 40 if t > lit else 255; d.rectangle([i * cw + 4, j * ch + ch * .16, (i + 1) * cw - 4, (j + 1) * ch - 4], fill=(*lerp(glass, (0, 0, 0), r.random() * .35), a))
    return fin(im)
G = [(96, 138, 44), (74, 118, 36), (122, 158, 60), (60, 100, 34)]; wob = [r.random() * 6 for _ in range(4)]; top_ = lambda x: .10 + .05 * math.sin(x * 25.13 + wob[0]) + .04 * math.sin(x * 62.8 + wob[1])
def leaves(w, h, n, cols, full, flowers=None, f=.0): # many small leaves over a dark core; full(x, y) 0..1
    im = clear(w, h, (36, 56, 20)); d = ImageDraw.Draw(im); W, H_ = w * K, h * K
    for i in range(n):
        x, y = r.random() * W, r.random() * H_
        if r.random() > full(x / W, y / H_): continue
        t = i / n; c = lerp((22, 38, 14), cols[int(r.integers(0, len(cols)))], .25 + .75 * t); c = flowers[int(r.integers(0, len(flowers)))] if flowers and t > .5 and r.random() < f else c; a = r.random() * 6.28; l = r.uniform(9, 17); q = l * .42; d.polygon([(x + math.cos(a) * l, y + math.sin(a) * l), (x - math.sin(a) * q, y + math.cos(a) * q), (x - math.cos(a) * l, y - math.sin(a) * l), (x + math.sin(a) * q, y - math.cos(a) * q)], fill=(*c, 255))
    return fin(im)
def board(w, h, col, L, rim=(240, 240, 236)): # L: (text, hindi?, size, x, y, anchor)
    im = new(w, h, col); d = ImageDraw.Draw(im); d.rounded_rectangle([8, 8, w * K - 9, h * K - 9], 22, outline=rim, width=8); [d.text((x * K, y * K), t, font=font(s * K, hi), fill=(248, 248, 244), anchor=a) for t, hi, s, x, y, a in L]; return im, d
def arrow(d, x, y, s, way=0): q = {0: [(0, -1), (.6, -.2), (.22, -.2), (.22, 1), (-.22, 1), (-.22, -.2), (-.6, -.2)], 1: [(1, 0), (.2, .6), (.2, .22), (-1, .22), (-1, -.22), (.2, -.22), (.2, -.6)], -1: [(-1, 0), (-.2, .6), (-.2, .22), (1, .22), (1, -.22), (-.2, -.22), (-.2, -.6)]}[way]; d.polygon([(x * K + a * s * K, y * K + b * s * K) for a, b in q], fill=(248, 248, 244))
BLUE, GREEN_ = (16, 66, 134), (12, 92, 56)
def put(n, w, h, col, L, ar=(), **k): im, d = board(w, h, col, L, **k); [arrow(d, *a) for a in ar]; place(n, fin(grain(im, .04, 5)))
def ad(col, big, small, ink=(255, 255, 255)): im = new(384, 160, col); d = ImageDraw.Draw(im); d.text((384, 130), big, font=font(110, True), fill=ink, anchor='mm'); d.text((384, 246), small, font=font(56), fill=ink, anchor='mm'); return fin(grain(im, .05, 5))
