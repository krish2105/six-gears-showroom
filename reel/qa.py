"""Looks at every picture of a set: blank ones, missing ones, and sudden jumps from one to the next.   qa.py set count [allowed jumps...]"""
import sys, os, numpy as np; from multiprocessing.pool import ThreadPool; from PIL import Image
s, n = sys.argv[1], int(sys.argv[2]); P = [f'frames/{s}/{i:04d}' for i in range(n)]; f = lambda p: next((p + e for e in ('.png', '.jpg') if os.path.exists(p + e)), None)
def rd(p): p = f(p); return None if not p else np.asarray(Image.open(p).convert('RGB').resize((96, 54), Image.BILINEAR), float)
A = ThreadPool(6).map(rd, P); miss = [i for i, a in enumerate(A) if a is None]; print(s, 'missing', len(miss), miss[:5]); blank = [i for i, a in enumerate(A) if a is not None and a.std() < 3]; print('blank', blank[:8])
d = [(np.abs(A[i] - A[i - 1]).mean() if A[i] is not None and A[i - 1] is not None else 0) for i in range(1, n)]; m = np.array(d); med = np.array([np.median(m[max(0, i - 6):i + 7]) for i in range(len(m))]); print('jumps', [(i + 1, round(float(m[i]), 1), round(float(med[i]), 1)) for i in range(len(m)) if m[i] > 3 * med[i] + 2][:14])
