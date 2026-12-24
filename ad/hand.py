"""How the phone moves in "This is not an ad", as plain numbers, so Blender draws the phone and the cut lays the live page on its screen at full sharpness.
The phone is seen by its own camera: x to the right, y up, z towards the viewer; t in seconds."""
import numpy as np
W, H, F = 1080, 1920, 3200.                                                    # the picture, and the lens in pixels (60 mm)
BODY = (.0735, .1590, .0080); SCREEN = (.0687, .0687 * 2532 / 1170); ROUND = .0098; UP = .0009   # metres
FULL = SCREEN[0] * F / W + UP                                                  # at this distance the screen is exactly as wide as the picture


def ease(a, b, t): k = np.clip((np.asarray(t, float) - a) / (b - a), 0, 1); return k * k * k * (k * (6 * k - 15) + 10)
def out(a, b, t, p=3.2): return 1 - (1 - np.clip((np.asarray(t, float) - a) / (b - a), 0, 1)) ** p


def dive(t):
    r, d = out(-.10, 1.15, t), ease(1.18, 2.46, t); far = .455 - .022 * np.clip(t, 0, 1.4); z = np.exp(np.log(far) * (1 - d) + np.log(FULL) * d)
    y = (-.34 * (1 - r) - .0125) * (1 - d); x = .035 * (1 - r) * (1 - d)
    return np.array([x, y, -z]), np.array([(.55 * (1 - r) - .05) * (1 - d), (-1.75 * (1 - r) - .17 + .05 * t) * (1 - d), (.20 * (1 - r) - .012) * (1 - d)])


def gears(t):
    k = np.asarray(t, float) / 1.5; r = out(-.35, .55, t); return np.array([.020 * (1 - r), -.0125, -.430 + .030 * k]), np.array([-.07 + .03 * k, .52 * (1 - r) + .24 - .20 * k, -.02 + .02 * k])


def turn(e):
    (a, b, c), cs, sn = e, np.cos, np.sin; X = np.array([[1, 0, 0], [0, cs(a), -sn(a)], [0, sn(a), cs(a)]]); Y = np.array([[cs(b), 0, sn(b)], [0, 1, 0], [-sn(b), 0, cs(b)]]); Z = np.array([[cs(c), -sn(c), 0], [sn(c), cs(c), 0], [0, 0, 1]]); return Z @ Y @ X


def corners(path, t):
    """Where the four corners of the screen are in the picture (left top, right top, right bottom, left bottom), and whether we see its front."""
    p, e = path(t); R = turn(e); a, b = SCREEN[0] / 2, SCREEN[1] / 2; V = np.array([(-a, b, UP), (a, b, UP), (a, -b, UP), (-a, -b, UP)]) @ R.T + p; n = R @ np.array([0, 0, 1.]); return np.stack([W / 2 - F * V[:, 0] / V[:, 2], H / 2 + F * V[:, 1] / V[:, 2]], -1), float(n @ -(p + R @ np.array([0, 0, UP]))) > 0
