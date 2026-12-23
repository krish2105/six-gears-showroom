"""The picture sheet for the mountain road."""
import os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from sheet import *
grey = lambda im, k: Image.blend(im, im.convert('L').convert('RGB'), k); rock = photo('cliff_side', 768); A_ = np.asarray(level(grey(rock, .45), 116, .95, (1.04, 1., .90))).astype(float); M_ = np.asarray(level(grey(photo('mossy_rock', 768), .4), 104, .95, (.94, 1.06, .72))).astype(float); N_ = sum(np.asarray(Image.fromarray(np.random.default_rng(n).random((n, n)).astype(np.float32)).resize((768, 768), Image.BICUBIC)) * k for n, k in ((5, .5), (11, .3), (29, .2))); Q_ = np.clip((N_ + (A_.mean(-1) - 116) / 255 * -.9 - .43) / .22, 0, 1)[..., None]; Q_ = Q_ * Q_ * (3 - 2 * Q_); place('rock', Image.fromarray((A_ * (1 - Q_) + M_ * Q_).clip(0, 255).astype(np.uint8)), 5.) # moss grows softly out of the dark cracks of one rock picture
g = np.asarray(level(photo('aerial_grass_rock', 512), 74, 1.0)).astype(float); m = g.mean(-1, keepdims=True); g = m * np.array([.86, 1.10, .58]) * .7 + g * .3; row(768); place('grass', Image.fromarray(g.clip(0, 255).astype(np.uint8)), 5.)
place('gravel', level(grey(photo('aerial_grass_rock', 512), .85), 92, .9, (1.05, 1., .86)), 4.); place('stone', level(photo('concrete_wall_008', 512), 150, 1.05), 2.); place('plain', Image.new('RGB', (32, 512), (236, 236, 236)))
row(768 + 512); km = Image.new('RGB', (160, 240), (238, 236, 226)); d = ImageDraw.Draw(km); d.rectangle([0, 0, 160, 78], fill=(242, 184, 20)); d.text((80, 40), 'घाट', font=font(46, True), fill=(30, 30, 30), anchor='mm'); d.text((80, 124), 'कि.मी.', font=font(36, True), fill=(20, 20, 20), anchor='mm'); d.text((80, 188), '12', font=font(76), fill=(20, 20, 20), anchor='mm'); place('milestone', km)
def tri(kind):
    im = Image.new('RGB', (256, 256), (246, 246, 240)); d = ImageDraw.Draw(im); d.polygon([(128, 8), (250, 224), (6, 224)], fill=(206, 22, 26)); d.polygon([(128, 50), (214, 204), (42, 204)], fill=(248, 248, 244))
    if kind == 0: d.line([(112, 196), (112, 150), (150, 128), (108, 104), (130, 84)], fill=(16, 16, 16), width=13, joint='curve'); d.polygon([(130, 66), (148, 96), (114, 94)], fill=(16, 16, 16))
    else: d.polygon([(70, 196), (150, 120), (186, 196)], fill=(16, 16, 16)); [d.ellipse([x, y, x + 13, y + 13], fill=(16, 16, 16)) for x, y in ((168, 96), (184, 122), (150, 88))]
    return im
place('bend', tri(0)); place('falling', tri(1)); slow = Image.new('RGB', (420, 200), (242, 184, 20)); d = ImageDraw.Draw(slow); d.rectangle([6, 6, 413, 193], outline=(20, 20, 20), width=6); d.text((210, 66), 'Sound horn', font=font(58), fill=(20, 20, 20), anchor='mm'); d.text((210, 136), 'हॉर्न बजाएँ', font=font(52, True), fill=(20, 20, 20), anchor='mm'); place('horn', slow)
save('hills')
