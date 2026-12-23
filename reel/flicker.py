"""Finds single pictures that do not fit between their neighbours (a lost reflection, a light off). flicker.py SET..."""
import sys, glob, numpy as np; from PIL import Image; from multiprocessing import Pool
def load(f): return np.asarray(Image.open(f).convert('RGB').resize((96, 54) if 'desk' not in f else (54, 96), Image.BOX)).astype(np.float32)
if __name__ == '__main__':
    with Pool(5) as p:
        for s in sys.argv[1:]:
            F = sorted(glob.glob(f'frames/{s}/*.png')); A = np.stack(p.map(load, F, 8)); d = np.abs(A[1:-1] - (A[:-2] + A[2:]) / 2).mean((1, 2, 3)); step = np.abs(A[1:] - A[:-1]).mean((1, 2, 3)); out = []
            for i in range(len(d)):
                near = np.r_[d[max(0, i - 7):max(0, i - 1)], d[i + 2:i + 8]]; m = np.median(near) if len(near) else 1
                if d[i] > 2.2 * m + .9: out.append((int(F[i + 1][-8:-4]), round(float(d[i]), 1), round(float(m), 1), round(float(A[i + 1].mean() - (A[i].mean() + A[i + 2].mean()) / 2), 1)))
            print(s, len(F), 'pictures; odd ones (number, how odd, normal here, brightness change):', out or 'none')
