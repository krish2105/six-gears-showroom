"""Brightness at matching spots of the rear photo and a render at the same framing.  python tones2.py photo.jpg render.png [more renders]"""
import sys, subprocess, numpy as np
W, H = 1280, 720
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(H, W, 3).astype(float)
spots = dict(roof=(800, 72), roof_side=(660, 150), rear_pillar=(620, 215), lid_top=(200, 215), lid_lip=(220, 243), lid_face=(240, 290), lid_foot=(300, 420), quarter_up=(600, 265), band_r=(650, 284), band_f=(900, 262), above_f=(900, 236), quarter=(680, 370), door_r=(900, 380), door_f=(1080, 350), facet=(930, 462), below_facet=(930, 492), sill=(930, 522), ledge=(300, 472), corner_scoop=(440, 470), bumper=(300, 510), bumper_corner=(560, 480), bumper_low=(560, 545), side_bumper=(620, 580), arch=(800, 390), wing=(1190, 262), ground_far=(1000, 600), ground_near=(900, 690), tyre=(690, 600))
A = load(sys.argv[1]); R = [load(p) for p in sys.argv[2:]]; D = [[] for _ in R]
for k, (x, y) in spots.items():
    f = lambda I: np.median(I[y - 4:y + 5, x - 4:x + 5].reshape(-1, 3), 0); a = f(A); row = [f(r) for r in R]; [d.append(b.mean() - a.mean()) for d, b in zip(D, row)]; print(f'{k:14s} photo {a.astype(int)} ', ' '.join(f'{b.astype(int)} {int(b.mean() - a.mean()):+4d}' for b in row))
print('typical difference', [round(float(np.median(np.abs(d))), 1) for d in D], 'after evening out exposure', [round(float(np.median(np.abs(np.array(d) - np.median(d)))), 1) for d in D])
