"""Looks for mistakes in the finished pictures: missing, one-colour, dark or doubled pictures, and jumps in brightness inside a shot.   python check.py [folder] [step]"""
import sys, os, numpy as np; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'frames', sys.argv[1] if len(sys.argv) > 1 else 'full'); st = int(sys.argv[2]) if len(sys.argv) > 2 else 1
CUTS = dict(S1=75, S2=45, S3=45, S4=30, S5=45, S6=60, D1=60, D2=45, M1=45, M2=60, M3=45, M4=60, M5=30, P1=45, H=105, E=105); bad = 0
def small(p): return np.asarray(Image.open(p).convert('RGB').resize((108, 192), Image.BOX), np.float32) / 255
for s, n in CUTS.items():
    P = [os.path.join(D, s, f'{i:04d}.png') for i in range(0, n, st)]; miss = [os.path.basename(p) for p in P if not os.path.exists(p)]
    if miss: print(s, 'MISSING', len(miss), miss[:4]); bad += 1
    P = [p for p in P if os.path.exists(p)]
    if len(P) < 3: continue
    with ThreadPoolExecutor(8) as ex: A = np.stack(list(ex.map(small, P)))
    m = A.mean((1, 2, 3)); d = np.abs(np.diff(A, axis=0)).mean((1, 2, 3)); j = np.diff(m); same = [os.path.basename(P[i + 1]) for i in np.where(d < 1e-5)[0]]; med = np.median(d) + 1e-4; jump = [(os.path.basename(P[i + 1])[:4], round(float(d[i] / med), 1)) for i in np.where((d > 3.2 * med) & (d > .012))[0]]
    print(f'{s:3s} light {m.min():.3f}..{m.max():.3f}  change {np.median(d):.4f} max {d.max():.4f}', 'SAME ' + str(same[:4]) if same else '', 'JUMP ' + str(jump[:5]) if jump else '')
print('missing shots:', bad)
