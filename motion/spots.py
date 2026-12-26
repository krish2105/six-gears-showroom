"""Where each group of parts is in the picture, for the labels, and the outline of the car from above.  blender -b --factory-startup -P motion/spots.py    writes src/spots.json"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.argv = ['x', '--', '']
import car as K; from car import *
from bpy_extras.object_utils import world_to_camera_view as see
HERE = os.path.dirname(os.path.abspath(__file__)); K.light = lambda *a, **k: None; n = CUTS['PARTS']; PARTS(n); linear(); sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = SIZE['PARTS']; sh = bpy.data.objects['Virtus_Shape']; root = bpy.data.objects['Virtus']
PICK = dict(Body=('Body_Side', (-1.6, .35, 1.47)), Seats=(None, (-1.45, -.38, 1.75)), Engine=('Engine_Cover', (.10, 0, .84)), Doors=('Front_Door', None), Wheels=('Steer_FR', None), Bumper=('Bumper', (.90, -.30, .52)))
car = bpy.data.collections['Car']; out = {k: [] for k in PICK}
def find(p): return next(o for o in car.objects if o.name.split('.')[0] == p and (p != 'Front_Door' or np.mean([v.co.y for v in list(o.data.vertices)[:200]]) > 0))
H = {k: find(v[0]) if v[0] else None for k, v in PICK.items()}; H['Wheels'] = find('Steer_FL')
rest = {k: np.array(o.location) if o else None for k, o in H.items()}; seat = next(o for o in car.objects if o.name.startswith('Seat')); s0 = np.array(seat.location)
sc.frame_set(0); base = {k: np.array(o.location) if o else None for k, o in H.items()}; s0 = np.array(seat.location)
for f in range(n):
    sc.frame_set(f); M = root.matrix_world @ sh.matrix_basis
    for k, (p, at) in PICK.items():
        if k == 'Seats': q = np.array((-1.45, .38, 1.03)) + np.array(seat.location) - s0
        elif k == 'Wheels': q = np.array(H[k].location)
        elif k == 'Doors': q = np.array((-1.0, .86, .72)) + np.array(H[k].location) - base[k]
        else: q = np.array(at) + np.array(H[k].location) - base[k]
        v = see(sc, sc.camera, M @ Vector(q.tolist())); out[k].append([round(v.x, 4), round(1 - v.y, 4)])
json.dump(out, open(os.path.join(HERE, 'src', 'spots.json'), 'w'), separators=(',', ':')); print('SPOTS', {k: (v[0], v[60]) for k, v in out.items()})
