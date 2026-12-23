"""Photo C looks straight at the nose, so points at the front alone cannot tell distance from zoom. Add the windscreen corners, which photo A sees on both sides of the car, and solve C again."""
import json, numpy as np
from solve import project, SIZE, P as OBS
from lm import least_squares
S = json.load(open('solved.json')); CAM = {k: np.array(v) for k, v in S['cams'].items()}; PT = {k: np.array(v) for k, v in S['points'].items()}
FRONT = ['bonnet_lamp', 'lamp_tip', 'lamp_bottom', 'roundel', 'chrome_low', 'bonnet_inner']
CORNER = {'top': {'A': (1295, 289), 'A*': (2294, 297), 'C': (401.9, 188.5), 'C*': (830, 198)}, 'low': {'A': (1579, 689), 'A*': (2887, 689), 'C': (306, 315), 'C*': (946.5, 319)}}
def res(v, full=False):
    cam = v[:7]; X = v[7:13].reshape(2, 3); out, txt = [], []
    for n in FRONT:
        for k in ('C', 'C*'):
            if k in OBS[n]: e = project(cam, PT[n] * [1, -1 if k[-1] == '*' else 1, 1], SIZE['C'])[0] - OBS[n][k]; out.append(e / 2.); txt.append((n, k, e.round(1)))
    for x, (n, d) in zip(X, CORNER.items()):
        for k, uv in d.items(): e = project(cam if k[0] == 'C' else CAM['A'], x * [1, -1 if k[-1] == '*' else 1, 1], SIZE[k[0]])[0] - uv; out.append(e / (3. if k[0] == 'C' else 8.)); txt.append((n, k, e.round(1)))
    out.append([v[5] / .03]); return (np.concatenate(out), txt) if full else np.concatenate(out)
best = min((least_squares(res, np.r_[CAM['C'] + np.array([d, 0, 0, 0, 0, 0, f]), -1.0, -.54, 1.4, -.35, -.68, 1.04], max_nfev=200) for d, f in ((0, 0), (1., .2), (-.8, -.25), (2., .4))), key=lambda r: r.cost)
print('cost', round(best.cost, 1), 'C was', CAM['C'][:3].round(2), 'now', best.x[:3].round(3), 'yaw/pitch/roll', np.degrees(best.x[3:6]).round(2), 'field of view', round(np.degrees(2 * np.arctan(.5 / np.exp(best.x[6]))), 1)); print('corners', best.x[7:].reshape(2, 3).round(3)); print(*res(best.x, True)[1], sep='\n')
S['cams']['C2'] = list(best.x[:7]); S['points']['screen_top2'], S['points']['screen_low2'] = best.x[7:10].tolist(), best.x[10:13].tolist(); json.dump(S, open('solved.json', 'w'), indent=1)
