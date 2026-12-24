"""The lane round the mountain bend, measured on the photo: near edge and middle line as pixels of a 2048 x 1024 view, turned into metres."""
import numpy as np
H = 1.6
def ground(px): px = np.array(px, float); az = -(px[:, 0] / 2048 - .5) * 2 * np.pi; el = (px[:, 1] - 512) / 1024 * np.pi; d = H / np.tan(el); return np.stack([d * np.cos(az), d * np.sin(az)], -1)
def pixel(p): p = np.asarray(p, float); az = np.arctan2(p[:, 1], p[:, 0]); el = np.arctan2(H, np.hypot(p[:, 0], p[:, 1])); return np.stack([(.5 - az / 2 / np.pi) * 2048, 512 + el / np.pi * 1024], -1)
MID = ground([(1052, 524), (1040, 532), (1000, 546), (950, 567), (900, 585), (800, 612), (700, 628), (600, 632), (500, 624), (400, 603), (300, 570), (250, 545), (230, 531)])      # the double white line
def smooth(P, n=600):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s = np.linspace(0, d[-1], n); w = np.linspace(-3, 3, 61); k = np.exp(-w * w / 2); k /= k.sum(); Q = np.stack([np.interp(s, d, P[:, i]) for i in range(2)], -1)
    ext = np.concatenate([2 * Q[0] - Q[30:0:-1], Q, 2 * Q[-1] - Q[-2:-32:-1]]); return np.stack([np.convolve(ext[:, i], k, 'valid') for i in range(2)], -1)
def lane(off=1.75):
    """Middle of the near lane, from the far road by the sea round to the left; off: metres from the white line towards us."""
    P = smooth(MID); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; return smooth(P + off * np.stack([-T[:, 1], T[:, 0]], -1)), T
if __name__ == '__main__':
    import sys; from PIL import Image, ImageDraw
    im = Image.open(sys.argv[1]).convert('RGB'); d = ImageDraw.Draw(im); L, T = lane()
    for P, c in ((smooth(MID), 'yellow'), (L, 'lime'), (lane(.9)[0], 'cyan'), (lane(2.6)[0], 'cyan')): q = pixel(P); [d.line([tuple(q[i]), tuple(q[i + 1])], fill=c, width=2) for i in range(len(q) - 1) if abs(q[i][0] - q[i + 1][0]) < 300]
    im.crop((60, 440, 1160, 1000)).save(sys.argv[2]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]; print('length', s[-1]); [print(round(s[i], 1), L[i].round(2), round(float(np.degrees(np.arctan2(*T[i][::-1]))), 1)) for i in range(0, 600, 50)]
