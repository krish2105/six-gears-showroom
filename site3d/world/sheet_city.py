"""The picture sheet for the city: walls, shutters, windows, signs, shop insides. Everything drawn here; the shops are invented."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from sheet import *
# repeating surfaces, 4 m wide
wall = np.asarray(level(photo('damaged_plaster', 512), 176, .55)).astype(float); streak = np.asarray(Image.fromarray((rng.random((8, 512)) * 255).astype(np.uint8)).resize((512, 512), Image.BICUBIC)).astype(float) / 255; wall *= (1 - .30 * np.clip(streak - .45, 0, 1) * 2)[..., None] * np.linspace(1.03, .93, 512)[:, None, None]; place('wall', Image.fromarray(wall.clip(0, 255).astype(np.uint8)), 4.)
place('concrete', level(photo('concrete_wall_008', 512), 132, .9), 4.); place('paving', level(photo('concrete_pavement', 512), 104, .9), 3.)
place('plain', Image.new('RGB', (32, 512), (236, 236, 236)))
def shutter(): a = np.zeros((256, 256, 3)); a[:] = np.where((np.arange(256) % 10)[:, None, None] < 7, 150, 96); a *= (.86 + .2 * np.asarray(Image.fromarray((rng.random((9, 9)) * 255).astype(np.uint8)).resize((256, 256), Image.BICUBIC)) / 255)[..., None]; return Image.fromarray(a.clip(0, 255).astype(np.uint8))
place('shutter', shutter())
row(512)
W_, H_ = 160, 200
def window(k):
    lit = k >= 4; im = Image.new('RGBA', (W_, H_), (14, 17, 22, 255)); d = ImageDraw.Draw(im)
    if lit:
        c = [(255, 206, 140), (255, 226, 176), (214, 232, 255), (255, 190, 116)][k - 4]; g = np.zeros((H_, W_, 4)); y = np.linspace(0, 1, H_)[:, None]; g[..., :3] = np.array(c) * (.62 + .38 * (1 - y))[..., None]; g[..., 3] = 255 * .38; im = Image.fromarray(g.astype(np.uint8), 'RGBA'); d = ImageDraw.Draw(im)
        for x0, x1 in ((0, 44 + 9 * k % 30), (W_ - 30 - 7 * k % 40, W_)): cc = [(176, 92, 60), (120, 140, 92), (90, 110, 150), (190, 150, 90)][k - 4]; [d.rectangle([x, 0, x + 5, H_], fill=(*[int(v * (.75 + .25 * ((x // 6) % 2))) for v in cc], 150)) for x in range(x0, x1, 6)]
    else:
        for i in range(H_): v = 18 + int(26 * (1 - i / H_)); d.line([0, i, W_, i], fill=(v, v + 4, v + 11, 255))
    fr = (96, 78, 60, 255) if k % 2 else (170, 172, 172, 255); d.rectangle([0, 0, W_ - 1, H_ - 1], outline=fr, width=8); d.line([W_ // 2, 0, W_ // 2, H_], fill=fr, width=7)
    for x in range(14, W_, 15): d.line([x, 6, x, H_ - 6], fill=(34, 34, 36, 255), width=2)
    for y in range(30, H_, 42): d.line([6, y, W_ - 6, y], fill=(34, 34, 36, 255), width=3)
    return im
for k in range(8): place(f'window{k}', window(k))
door = Image.new('RGB', (100, 200), (70, 44, 28)); d = ImageDraw.Draw(door); [d.rectangle([14, y, 86, y + 78], outline=(44, 26, 16), width=5) for y in (14, 106)]; place('door', door)
ac = Image.new('RGB', (128, 92), (196, 196, 190)); d = ImageDraw.Draw(ac); d.ellipse([10, 8, 86, 84], fill=(38, 38, 40)); [d.ellipse([10 + i, 8 + i, 86 - i, 84 - i], outline=(120, 120, 120)) for i in range(4, 38, 6)]; [d.line([98, y, 118, y], fill=(120, 120, 120), width=3) for y in range(14, 82, 9)]; place('ac', ac)
row(512 + 200)
SIGNS = [('Annapurna Sweets', 'मिठाई', (190, 22, 24), (255, 236, 120)), ('Lucky Mobile Repair', 'मोबाइल', (12, 70, 170), (255, 255, 255)), ('Shree Medical Store', 'मेडिकल', (244, 246, 244), (10, 130, 60)), ('Chai Point No. 9', 'चाय', (240, 170, 20), (60, 20, 6)), ('New Bharat Tailors', 'दर्ज़ी', (30, 30, 34), (255, 206, 90)), ('Kirana & General', 'किराना', (16, 110, 60), (255, 250, 210)), ('Student Book Depot', 'किताबें', (250, 214, 40), (150, 16, 20)), ('Monsoon Umbrellas', 'छाता', (120, 30, 110), (255, 255, 255)), ('Raja Electricals', 'बिजली', (230, 90, 16), (255, 255, 255)), ('Hotel Seven Hills', 'होटल', (24, 28, 60), (255, 120, 150)), ('Fresh Juice Corner', 'जूस', (250, 246, 236), (226, 80, 20)), ('Night Bakery', 'बेकरी', (110, 16, 30), (255, 224, 190))]
for i, (e, h, bg, fg) in enumerate(SIGNS):
    im = Image.new('RGBA', (512, 100), (*bg, 0)); d = ImageDraw.Draw(im); f = font(54); g = font(40, True); w = d.textlength(e, f); wh = d.textlength(h, g); k = min(1, 470 / (w + wh + 26)); f, g = font(int(54 * k)), font(int(42 * k), True); w, wh = d.textlength(e, f), d.textlength(h, g); x = (512 - w - wh - 24) / 2; d.text((x, 50), e, font=f, fill=(*fg, 0), anchor='lm'); d.text((x + w + 24, 52), h, font=g, fill=(*fg, 0), anchor='lm'); d.rectangle([0, 0, 511, 99], outline=(*[int(v * .5) for v in bg], 0), width=5); a = np.asarray(im).copy(); lum = .55 + .45 * np.exp(-((np.arange(100) - 50) / 46.) ** 2); a[..., :3] = (a[..., :3] * lum[:, None, None]).astype(np.uint8); a[..., 3] = 90; place(f'sign{i}', Image.fromarray(a, 'RGBA'))
row(512 + 200 + 300)
def shop(k):
    im = Image.new('RGB', (340, 240), [(250, 232, 196), (232, 240, 250), (255, 222, 176), (244, 244, 236), (255, 214, 160), (226, 246, 236)][k]); d = ImageDraw.Draw(im); pal = [[(206, 60, 40), (240, 180, 40), (250, 240, 220), (150, 70, 30)], [(30, 60, 120), (20, 20, 26), (200, 210, 220), (210, 40, 60)], [(220, 110, 30), (250, 210, 120), (160, 60, 20), (90, 40, 20)], [(30, 130, 80), (240, 240, 250), (60, 120, 200), (220, 60, 60)], [(150, 30, 50), (40, 60, 110), (220, 190, 140), (70, 100, 60)], [(250, 160, 30), (120, 180, 50), (220, 40, 40), (250, 230, 90)]][k]
    for y in range(26, 160, 33):
        d.rectangle([8, y + 27, 332, y + 31], fill=(120, 96, 70)); x = 12
        while x < 322: w = int(rng.integers(7, 22)); h = int(rng.integers(13, 27)); d.rectangle([x, y + 27 - h, x + w, y + 27], fill=tuple(int(v * rng.uniform(.6, 1.05)) if v * 1.05 < 255 else v for v in pal[int(rng.integers(0, 4))])); x += w + int(rng.integers(1, 5))
    d.rectangle([0, 172, 340, 240], fill=(112, 82, 58)); d.rectangle([0, 168, 340, 178], fill=(196, 176, 150)); d.rectangle([20, 186, 150, 232], fill=(210, 224, 226)); [d.rectangle([26 + i * 20, 194, 42 + i * 20, 226], fill=pal[i % 4]) for i in range(6)]
    x = int(rng.integers(190, 260)); d.ellipse([x, 98, x + 30, 132], fill=(66, 42, 30)); d.rounded_rectangle([x - 14, 128, x + 44, 184], 14, fill=pal[(k + 1) % 4]); im = im.filter(ImageFilter.GaussianBlur(.7)); a = np.asarray(im).astype(float); yy = np.linspace(0, 1, 240)[:, None, None]; a *= .62 + .5 * np.exp(-(yy / .5) ** 2); a = np.dstack([a.clip(0, 255), np.full((240, 340), 118)]); return Image.fromarray(a.astype(np.uint8), 'RGBA')
for k in range(6): place(f'shop{k}', shop(k))
row(512 + 200 + 300 + 240)
def advert(k):
    im = Image.new('RGB', (680, 340)); a = np.zeros((340, 680, 3)); y = np.linspace(0, 1, 340)[:, None]; x = np.linspace(0, 1, 680)[None]; c0, c1 = [((255, 120, 60), (90, 20, 90)), ((20, 90, 150), (150, 230, 230)), ((250, 210, 70), (220, 60, 60))][k]; g = np.clip(y * .7 + x * .3, 0, 1)[..., None]; im = Image.fromarray((np.array(c0) * (1 - g) + np.array(c1) * g).astype(np.uint8)); d = ImageDraw.Draw(im)
    t, sub = [('Chalo, long drive', 'The rain is better from the road'), ('Slow down, look up', 'A message from the monsoon'), ('Mangoes are back', 'Night market, every Friday')][k]; d.ellipse([530, 20, 640, 130] if k == 1 else [500, 70, 640, 210], fill=(255, 240, 200) if k != 1 else (240, 250, 255)); [d.polygon([(420 + i * 60, 340), (500 + i * 60, 210 + 20 * (i % 2)), (590 + i * 60, 340)], fill=tuple(int(v * .4) for v in c1)) for i in range(5)]; d.text((36, 70), t, font=font(62), fill=(255, 255, 255)); d.text((38, 150), sub, font=font(32), fill=(255, 255, 255)); return Image.merge('RGBA', (*im.split(), Image.new('L', im.size, 120)))
for k in range(3): place(f'advert{k}', advert(k))
row(512 + 200 + 300 + 240 + 340)
for n, c in dict(lampglow=(255, 226, 180), tube=(232, 244, 255), red=(255, 40, 24), green=(40, 230, 110), bulb=(255, 190, 90)).items(): place(n, Image.new('RGBA', (32, 32), (*c, 0)))
kerb = Image.new('RGB', (128, 32), (226, 178, 30)); ImageDraw.Draw(kerb).rectangle([64, 0, 128, 32], fill=(26, 26, 28)); place('kerb', kerb); no = Image.new('RGB', (128, 128), (232, 232, 226)); d = ImageDraw.Draw(no); d.text((64, 64), '147', font=font(64), fill=(20, 40, 120), anchor='mm'); place('number', no)
board = Image.new('RGB', (512, 160), (14, 92, 52)); d = ImageDraw.Draw(board); d.rounded_rectangle([6, 6, 505, 153], 12, outline=(240, 240, 236), width=5); d.text((40, 48), 'Station Road', font=font(48), fill=(246, 246, 240), anchor='lm'); d.text((40, 108), 'स्टेशन रोड', font=font(42, True), fill=(246, 246, 240), anchor='lm'); d.polygon([(440, 40), (470, 80), (452, 80), (452, 124), (428, 124), (428, 80), (410, 80)], fill=(246, 246, 240)); place('board', board)
auto = Image.new('RGB', (64, 64), (24, 120, 60)); place('autogreen', auto); place('autoyellow', Image.new('RGB', (64, 64), (236, 178, 20)))
# heaped boxes in front of the shops, seen from above: round fruit in rows, darker between, a wooden rim; and the slatted side of the box
R_ = np.random.default_rng(11)
def heap(base, r, jitter):
    n = 128; im = Image.new('RGB', (n * 2, n * 2), tuple(int(v * .16) for v in base)); d = ImageDraw.Draw(im); row_ = 0; y = 8
    while y < n * 2 + r:
        x = -r + (r if row_ % 2 else 0)
        while x < n * 2 + r:
            k = R_.uniform(.70, 1.06); q = [int(np.clip(v * k + R_.uniform(-jitter, jitter), 0, 255)) for v in base]; cx, cy = x + R_.uniform(-3, 3), y + R_.uniform(-3, 3)
            for i in range(6): t = i / 6; rr = r * (1 - .84 * t); d.ellipse([cx - rr - 2.6 * t * r / 9, cy - rr - 3.6 * t * r / 9, cx + rr - 2.6 * t * r / 9, cy + rr - 3.6 * t * r / 9], fill=tuple(int(np.clip(v * (.46 + .62 * t ** .7), 0, 255)) for v in q))
            d.ellipse([cx - r * .46, cy - r * .56, cx - r * .22, cy - r * .32], fill=tuple(min(255, int(v * .5 + 128)) for v in q)); x += 2 * r
        y += r * 1.72; row_ += 1
    d.rectangle([0, 0, n * 2 - 1, n * 2 - 1], outline=(108, 78, 48), width=13); return im.resize((n, n), Image.LANCZOS)
for i, (col, r, j) in enumerate([((206, 44, 26), 21, 8), ((112, 158, 44), 17, 12), ((238, 158, 34), 25, 12)]): place(f'fruit{i}', heap(col, r, j))
crate = Image.new('RGB', (128, 96), (30, 20, 13)); d = ImageDraw.Draw(crate); [d.rectangle([0, y, 127, y + 22], fill=tuple(int(v * k) for v in (150, 108, 66))) for y, k in ((3, 1.), (36, .86), (69, .94))]; [d.rectangle([x, 0, x + 10, 95], fill=(126, 88, 52)) for x in (0, 117)]; place('crate', crate)
save('city')
