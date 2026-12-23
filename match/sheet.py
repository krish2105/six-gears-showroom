"""Real photo beside the model: python sheet.py folder-with-photo-crops"""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
T, R = sys.argv[1], 'renders/'; F = lambda s: ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', s)
real = lambda k: Image.open(glob.glob(os.path.join(T, f'*-{k}.jpg'))[0]).convert('RGB').resize((1280, 720), Image.LANCZOS); mine = lambda n: Image.open(R + n).convert('RGB').resize((1280, 720), Image.LANCZOS)
CREDIT = 'Photo: Dairokkan9, Wikimedia Commons, CC BY-SA 4.0, cropped. This comparison is shared under the same licence. Unofficial fan project, not made or approved by Volkswagen.'
def sheet(rows, out):
    g, top, foot = 16, 76, 58; W = 1280 * 2 + g * 3; H = top + len(rows) * (720 + g) + foot; im = Image.new('RGB', (W, H), (18, 19, 21)); d = ImageDraw.Draw(im)
    for i, t in enumerate(('Real car (photo)', 'My Blender model')): d.text((g + i * (1280 + g) + 4, 20), t, font=F(36), fill=(240, 240, 240))
    for j, (a, b) in enumerate(rows): im.paste(real(a), (g, top + j * (720 + g))); im.paste(mine(b), (g * 2 + 1280, top + j * (720 + g)))
    d.text((g + 4, H - foot + 8), CREDIT, font=F(24), fill=(170, 172, 176)); im.save(out, quality=93)
sheet([('1ulelp', 'final_front.png')], R + 'compare-front.jpg'); sheet([('k7kzms', 'final_lamp.png'), ('7ut049', 'final_fog.png'), ('521f4w', 'final_side.png')], R + 'compare-details.jpg')
