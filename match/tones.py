"""Compare a render with the photo at the same framing: brightness at matching spots, and how well light and dark areas overlap.
python tones.py photo.jpg render.png"""
import sys, subprocess, numpy as np
W, H = 1280, 720
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', f'scale={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout, np.uint8).reshape(H, W, 3).astype(float)
A, B = load(sys.argv[1]), load(sys.argv[2])
spots = dict(bonnet_mid=(800, 190), bonnet_outer=(400, 170), bonnet_nose=(900, 255), wing_top=(290, 175), wing_mid=(150, 220), wing_front=(300, 300), nose_above=(800, 375), nose_below=(800, 440), corner=(385, 470), corner_low=(385, 600), lip=(700, 668), gloss=(452, 500), beside_fog=(640, 520), tyre=(285, 480), tyre_side=(130, 420), floor_right=(1130, 650), floor_left=(60, 700), rim=(225, 575))
D = []
for k, (x, y) in spots.items(): a, b = [np.median(I[y - 6:y + 7, x - 6:x + 7].reshape(-1, 3), 0) for I in (A, B)]; print(f'{k:13s} photo {a.astype(int)}  render {b.astype(int)}  {int(b.mean() - a.mean()):+d}'); D.append(b.mean() - a.mean())
# white paint against everything dark, over the front of the car only
m = np.zeros((H, W), bool); m[250:690, 350:1200] = 1; m[380:515, 870:1130] = 0; yy, xx = np.mgrid[:H, :W]; m &= yy < np.interp(xx, [350, 500, 700, 950, 1200], [645, 668, 664, 636, 576])
a, b = A.mean(-1) > 105, B.mean(-1) > 105; print('white and dark areas agree on %.1f%% of the front (car only)' % (100 * (a == b)[m].mean()))

print('typical brightness difference: %.0f of 255' % np.median(np.abs(D)))
