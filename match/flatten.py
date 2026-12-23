"""CSS transform that shows a flat part of the car as if seen from straight in front."""
import json, sys, numpy as np
from rays import CAM, SIZE
from solve import rot
def matrix(origin, right, up, scale, cx, cy, k='A'):
    c = CAM[k]; f = np.exp(c[6]) * SIZE[k][0]; K = np.array([[f, 0, SIZE[k][0] / 2], [0, -f, SIZE[k][1] / 2], [0, 0, 1]]); R = rot(c[3:6])
    Hp = K @ R @ np.stack([right, up, np.array(origin) - c[:3]], 1)
    H = np.array([[scale, 0, cx], [0, -scale, cy], [0, 0, 1.]]) @ np.linalg.inv(Hp); H /= H[2, 2]
    return 'matrix3d(' + ','.join(f'{v:.10g}' for v in [H[0, 0], H[1, 0], 0, H[2, 0], H[0, 1], H[1, 1], 0, H[2, 1], 0, 0, 1, 0, H[0, 2], H[1, 2], 0, H[2, 2]]) + ')'
if __name__ == '__main__':
    P = json.load(open('solved.json'))['points']; a = np.radians(float(sys.argv[1]) if len(sys.argv) > 1 else 12.8)
    print(json.dumps(dict(rear=matrix(P['hub_r'], np.array([1., 0, 0]), np.array([0, 0, 1.]), 1800, 450, 450), front=matrix(P['hub_f'], np.array([np.cos(a), -np.sin(a), 0]), np.array([0, 0, 1.]), 1800, 450, 450))))
