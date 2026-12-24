"""What every picture sheet needs: placing pictures, reading surfaces, letters. Alpha below 1 = glows."""
import numpy as np, json, os, sys; from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); PH = os.path.join(H, '..', '..', 'renders', 'polyhaven', 'tex'); O = os.path.join(H, '..', 'build'); S = SH = 2048; rng = np.random.default_rng(3); sheet = Image.new('RGBA', (S, S), (20, 20, 22, 255)); J = {}; cur = [0, 0, 0]
def place(name, im, size=None, glow=0.):
    w, h = im.size
    if cur[0] + w > S: cur[:] = [0, cur[1] + cur[2], 0]
    x, y = cur[0], cur[1]; assert y + h <= SH, name; a = im.convert('RGBA'); g = im.getchannel('A') if im.mode == 'RGBA' else Image.new('L', im.size, int(255 * (1 - glow))); a.putalpha(g); sheet.paste(a, (x, y)); J[name] = dict(box=[x / S, y / SH, (x + w) / S, (y + h) / SH], **({'size': size} if size else {})); cur[0] += w; cur[2] = max(cur[2], h)
def shape(w, h): # another shape than the usual square; call first
    global sheet, S, SH; S, SH = w, h; sheet = Image.new('RGBA', (w, h), (20, 20, 22, 255)); J.clear(); cur[:] = [0, 0, 0]
def photo(n, s): return Image.open(os.path.join(PH, n + '_Diffuse.jpg')).convert('RGB').resize((s, s), Image.LANCZOS)
def level(im, mean, contrast=1., tone=(1, 1, 1)): a = np.asarray(im).astype(float); g = a.mean((0, 1)); a = ((a - g) * contrast + mean) * np.array(tone); return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def font(size, hindi=False, bold=True):
    for f, i in ([('/System/Library/Fonts/Kohinoor.ttc', 1), ('/System/Library/Fonts/Kohinoor.ttc', 0)] if hindi else [('/System/Library/Fonts/Avenir Next Condensed.ttc', 0), ('/System/Library/Fonts/HelveticaNeue.ttc', 1)]):
        try: return ImageFont.truetype(f, size, index=i)
        except Exception: pass
    raise SystemExit('no font')
def row(y): cur[:] = [0, y, 0]
def save(name): os.makedirs(O, exist_ok=True); sheet.save(os.path.join(O, f'sheet-{name}.png')); json.dump(J, open(os.path.join(O, f'sheet-{name}.json'), 'w')); print('sheet', name, 'used down to', cur, len(J), 'pictures')
