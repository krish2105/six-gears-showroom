"""What sits behind the gaps: dark backing, wheel-arch liner, and just enough windscreen and pillar for the top of the picture."""
from kit import *
import body as K
from body import B, H, SMAX, PT, C3


def build(M):
    kw = dict(P=B.P, N=B.N); 
    for n, l, c in (('Wing', K.wing_loop, None), ('Bumper', K.bumper_loop, SMAX)): add(f'Backing_{n}', panel(loops=[l], gap=-.010, step=.022, hem=0, off=-.0165, centre=c, **kw), M['dark'])
    f = K.bonnet_xy; add('Backing_Bonnet', panel(lambda y, x: H.P(x, y, -.020), lambda y, x: H.N(x, y), [np.stack([f[:, 1], f[:, 0]], -1)], gap=-.012, step=.03, centre=0., hem=0), M['dark'])
    a = np.linspace(math.radians(-14), math.radians(194), 60); r = .404; path = lambda y, q=1.: np.stack([np.cos(a) * r * q, np.full(60, y), .308 + np.sin(a) * r * q], -1); rows = [path(-.806, 1.005), path(-.79, 1.01), path(-.74, 1.015), path(-.68, 1.015), path(-.60, 1.0), path(-.55, .96), path(-.52, .85), path(-.50, .4), path(-.50, .02)]
    LINER = Mesh(np.concatenate(rows), [(j * 60 + i, j * 60 + i + 1, (j + 1) * 60 + i + 1, (j + 1) * 60 + i) for j in range(8) for i in range(59)]); add('Arch_Liner', join([both(LINER), both(Mesh(LINER.P * [1.02, 1, 1.02] + [-2.651, .012, -.006], LINER.F))]), M['liner'], 50)
    add('Underbody', [box((1.1, 1.20, .02), [-.10, 0, .245], np.eye(3), .004), box((1.72, 1.56, .02), [-1.34, 0, .225], np.eye(3), .004), box((1.0, 1.02, .02), [-2.65, 0, .30], np.eye(3), .004), box((.42, 1.36, .02), [-3.30, 0, .33], np.eye(3), .004)], M['liner']); add('Floor', box((1.95, 1.50, .02), [-1.40, 0, .33], np.eye(3), .004), M['dark']); add('Bay_Floor', box((1.0, 1.0, .02), [.2, 0, .60], np.eye(3), .004), M['dark'])
    add('Strut', both(place(Mesh(*(lambda q: (np.stack([q.P[:, 0], q.P[:, 1], q.P[:, 2]], -1), q.F))(revolve([(.030, -.16), (.030, .20), (.012, .20)], 24))), [0, -.60, .50], np.array([[1., 0, 0], [0, 0, -1], [0, 1, 0]]))), M['cast'], 40)
    yy = np.linspace(-.66, .66, 40); c = np.stack([-.335 + .115 * np.abs(yy / .70) ** 2.2 - .055, yy, 1.018 - .03 * (yy / .66) ** 2], -1); add('Cowl', bar(c, np.tile([.2, 0, 1.], (40, 1)), .14, .012, .004), M['satin'])
