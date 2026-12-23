"""Lines of sight from the photo, seen from above: where the nose must touch them."""
import json, numpy as np
from solve import rot, SIZE
S = json.load(open('solved.json')); CAM = {k: np.array(v) for k, v in S['cams'].items()}
def ray(k, uv):
    c = CAM[k]; f = np.exp(c[6]) * SIZE[k][0]; uv = np.atleast_2d(np.asarray(uv, float))
    d = np.stack([(uv[:, 0] - SIZE[k][0] / 2) / f, -(uv[:, 1] - SIZE[k][1] / 2) / f, np.ones(len(uv))], -1) @ rot(c[3:6])
    return c[:3], d / np.linalg.norm(d, axis=1, keepdims=True)
if __name__ == '__main__':
    for name, uv in dict(crease_far=(3770, 1278), low_far=(3773, 1357), mask_far=(3737, 1495), lip_far=(3773, 1703), lamp_far=(3680, 1160), bonnet_far=(3640, 1035)).items():
        o, d = ray('A', uv); d = d[0]
        print(name, 'mirrored line of sight at y=-.4..-.8:', [tuple(np.round((o + d * (y - o[1]) / d[1])[[0, 2]], 3)) for y in (.4, .5, .6, .7, .8)])
    for name, uv, x in (('lip_low centre', (3214.7, 1826), .915), ('lip_top centre', (3200, 1838), .92), ('mask top', (3086, 1513), .925), ('chrome strip', (3205, 1783), .92), ('lip corner', (2350, 1917), None)):
        o, d = ray('A', uv); d = d[0]
        if x: print(name, np.round(o + d * (x - o[0]) / d[0], 3))
