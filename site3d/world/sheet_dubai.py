"""The picture sheet for the wide road in Dubai. On the tower walls the second channel says where the glass is. All towers and road names are invented."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from sheet import *
r3 = np.random.default_rng(21); grey = lambda im, k: Image.blend(im, im.convert('L').convert('RGB'), k); N = 480
def facade(k): # 16 m by 16 m: four floors
    a = np.zeros((N, N, 4)); fl = N // 4; frame, glass, w, band, fin = [((168, 176, 182), (34, 66, 84), 40, 26, 0), ((150, 128, 100), (66, 50, 36), 60, 40, 1), ((232, 228, 218), (40, 50, 58), 120, 34, 2), ((214, 220, 226), (22, 40, 66), 30, 16, 3), ((206, 180, 142), (42, 50, 56), 80, 52, 4), ((186, 196, 204), (56, 84, 96), 48, 22, 5)][k]
    a[..., :3] = frame; a[..., 3] = 255
    for j in range(4):
        for i in range(N // w):
            t = r3.uniform(.72, 1.25); x0, x1, y0, y1 = i * w + 2, (i + 1) * w - 2, j * fl + band, (j + 1) * fl - 3
            if k == 2: x0, x1 = i * w + 10, (i + 1) * w - 10
            if k == 4: x0, x1, y0 = i * w + 20, (i + 1) * w - 20, j * fl + 38
            a[y0:y1, x0:x1, :3] = np.array(glass) * t; a[y0:y1, x0:x1, 3] = 255 * (.10 + .12 * r3.random())
            if r3.random() < .22: h = int((y1 - y0) * r3.uniform(.25, .7)); a[y0:y0 + h, x0:x1, :3] = np.array((170, 172, 168)) * r3.uniform(.55, .9); a[y0:y0 + h, x0:x1, 3] = 130
            if k == 2: a[y1 - 34:y1 - 4, x0 - 8:x1 + 8, :3] = (188, 204, 206); a[y1 - 34:y1 - 4, x0 - 8:x1 + 8, 3] = 110; a[y1 - 38:y1 - 33, x0 - 8:x1 + 8] = (236, 236, 232, 255); a[y0:y0 + 14, x0:x1, :3] *= .45
        if fin in (0, 3, 5): a[j * fl:j * fl + band, :, :3] = np.array(glass) * 1.5 + 14; a[j * fl:j * fl + band, :, 3] = 90
        if fin == 1: a[j * fl:j * fl + 12, :, :3] = (206, 186, 150); a[j * fl + 12:j * fl + 26, :, :3] *= .45
        a[j * fl:j * fl + 3, :, :3] *= .55
    if fin == 3: [a.__setitem__((slice(None), slice(x, x + 7)), (236, 238, 240, 255)) for x in range(0, N, 60)]
    if fin == 5: yy, xx = np.mgrid[0:N, 0:N]; d = np.minimum(np.abs((xx + yy) % N - N / 2), np.abs((xx - yy) % N - N / 2)) < 7; a[d] = (232, 236, 238, 255)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), 'RGBA')
for k in range(4): place(f'facade{k}', facade(k), 16.)
row(N); [place(f'facade{k}', facade(k), 16.) for k in (4, 5)]; place('sand', level(photo('coast_sand_01', 480), 176, .6, (1.05, 1., .88)), 5.); g = np.asarray(level(photo('aerial_grass_rock', 480), 92, .8)).astype(float); m = g.mean(-1, keepdims=True); place('lawn', Image.fromarray((m * np.array([.72, 1.05, .42])).clip(0, 255).astype(np.uint8)), 5.)
row(2 * N); place('concrete', level(grey(photo('concrete_wall_008', 384), .6), 176, .7, (1.02, 1., .96)), 4.); place('paving', level(grey(photo('concrete_pavement', 384), .5), 150, .8, (1.05, 1., .93)), 3.); place('tar', level(photo('asphalt_02', 384), 74, .8), 4.); place('plain', Image.new('RGB', (32, 384), (236, 236, 236)))
arab = ImageFont.truetype('/System/Library/Fonts/GeezaPro.ttc', 60, index=1)
def sign(exit_, a, b, c0=(18, 74, 156)):
    im = Image.new('RGB', (640, 384), c0); d = ImageDraw.Draw(im); d.rounded_rectangle([8, 8, 631, 375], 18, outline=(244, 246, 248), width=7); d.text((40, 86), a, font=font(76), fill=(250, 250, 250), anchor='lm'); d.text((600, 200), b, font=arab, fill=(250, 250, 250), anchor='rm'); d.rounded_rectangle([36, 262, 236, 346], 10, fill=(246, 206, 40)); d.text((136, 304), exit_, font=font(54), fill=(20, 20, 24), anchor='mm'); d.polygon([(540, 344), (590, 294), (560, 294), (560, 246), (520, 246), (520, 294), (490, 294)], fill=(250, 250, 250)); return im
row(2 * N + 384); place('sign0', sign('Exit 47', 'Palm Gate', 'بوابة النخيل')); place('sign1', sign('Exit 48', 'Coast Road', 'طريق الساحل', (16, 104, 62))); lim = Image.new('RGB', (200, 200), (240, 240, 238)); d = ImageDraw.Draw(lim); d.ellipse([10, 10, 190, 190], fill=(250, 250, 250), outline=(208, 20, 26), width=24); d.text((100, 102), '100', font=font(82), fill=(16, 16, 18), anchor='mm'); place('limit', lim); fl = np.zeros((128, 256, 3)); fl[:] = (40, 78, 30)
for _ in range(900): x, y = r3.integers(0, 252), r3.integers(0, 124); fl[y:y + 4, x:x + 4] = [(226, 60, 110), (240, 150, 40), (236, 226, 226), (190, 40, 130), (60, 104, 40)][int(r3.integers(0, 5))]
place('flowers', Image.fromarray(fl.astype(np.uint8)), 2.)
save('dubai')
