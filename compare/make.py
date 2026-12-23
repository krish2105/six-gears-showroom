"""Real photo beside our render, with the credit the photo's licence asks for.  make.py photo render out title"""
import sys; from PIL import Image, ImageDraw, ImageFont
a, b, out, t = sys.argv[1:]; W, H = 1280, 720; F = lambda s, w: (lambda f: (f.set_variation_by_axes([{'Weight': w, 'Width': 100}.get(x['name'].decode() if isinstance(x['name'], bytes) else x['name'], x['default']) for x in f.get_variation_axes()]), f)[1])(ImageFont.truetype('reel/fonts/anybody.ttf', s))
im = Image.new('RGB', (W, 2 * H + 250), (14, 16, 20)); d = ImageDraw.Draw(im)
for i, (p, s) in enumerate(((a, 'Real car (photo)'), (b, 'Our model, made in Blender'))): y = 60 + i * (H + 60); d.text((28, y - 46), s, (245, 247, 250), F(30, 700)); im.paste(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS), (0, y))
y = 2 * H + 134; d.text((28, y), t, (195, 204, 214), F(21, 500), spacing=8); im.save(out, quality=92)
