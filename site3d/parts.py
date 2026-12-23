"""Which piece of the car moves with what, and how. Shared by the pictures from Blender and the live page.
A group's hinge: a point and an axis (Blender metres), and how far it opens in degrees."""
import numpy as np, re
PIVOTS = dict(
    Bonnet=dict(at=[-.300, 0, .985], axis=[0, 1, 0], open=-47.),
    Boot=dict(at=[-3.075, 0, 1.060], axis=[0, 1, 0], open=74.),
    DoorFR=dict(at=[-.462, -.795, .60], axis=[.030, 0, 1], open=62.), DoorFL=dict(at=[-.462, .795, .60], axis=[.030, 0, 1], open=-62.),
    DoorRR=dict(at=[-1.590, -.795, .60], axis=[.030, 0, 1], open=64.), DoorRL=dict(at=[-1.590, .795, .60], axis=[.030, 0, 1], open=-64.))
TURNS = dict(                                                                                 # parts that turn without opening anything
    Steer=dict(at=[-.985, -.365, .842], axis=[-.905, 0, .425]), Wiper1=dict(at=[-.384, -.520, 1.0486], axis=[.5952, 0, .8036]), Wiper2=dict(at=[-.2768, .030, 1.0398], axis=[.6323, 0, .7748]))
SIMPLE = {'Backing_Bonnet', 'Bay_Floor', 'Radiator', 'Strut', 'Cowl'}                      # stand-ins that go away once the detailed engine bay has arrived
STAND_IN = {'Front_Seat_1', 'Front_Seat_-1', 'Rear_Bench', 'Dashboard', 'Screen', 'Instruments', 'Steering_Wheel', 'Inner_Mirror', 'Mirror_Stem', 'Tunnel', 'Parcel_Shelf', 'High_Brake_Light', 'Lining', 'Door_Inside_Front', 'Door_Inside_Rear', 'Door_Tops', 'Floor'}      # the simple cabin
BONNET = {'Bonnet', 'Bonnet_Inner', 'Bonnet_Pad', 'Bonnet_Pad_Clips', 'Bonnet_Catch', 'Simple_Bonnet'}
BOOT = re.compile(r'Boot_Lid|Face_Tail_\w+_Inner|Boot_Handle|Rear_Plate|Rear_Badge|Tail_\w+_Inner|Tail_Rib|Rear_Letters|Plate_Text_Rear')
OLD = re.compile(r'(Nose_Gloss|Nose_Satin|Nose_Trim|Fog_\w+|Intake_(?!Back)\w+|Tail_(Bar|Red|Grey|Low|Top|Rib|Cup|Fin)\w*|Rear_Valance|Rear_Strip|Rear_Reflector\w*|Wheel_(Face|Blade_Sides|Dish|Bolts))$')   # pieces the December 2026 car does without
FRONT = re.compile(r'Front_Door|Glass_Front|Pillar_Trim_Front|Handle_1|Handle_End_1|Mirror_(?!Case|Inside|Arm|Stem)|Door_Inside_Front|Card_F|Shell_F|Seal_Door_F'); REAR = re.compile(r'Rear_Door|Glass_Rear$|Glass_Rear_Fixed|Pillar_Trim_Rear|Handle_2|Handle_End_2|Door_Inside_Rear|Card_R_|Shell_R|Seal_Door_R')
SPLIT = {'Window_Seal', 'Window_Frame', 'Window_Chrome', 'Window_Chrome_Seat', 'Door_Tops'}     # one strip along the whole side: cut at the middle and rear posts
def post(z): return -1.572 - .2053 * (z - 1.04)                                                # where the front door ends
def tail(z): return -2.488 + .1031 * (z - 1.08)                                                # where the rear door ends


CUTS = [((-1.572, 0, 1.04), (1, 0, .2053)), ((-2.488, 0, 1.08), (1, 0, -.1031))]                # the same two cuts as planes (point, normal): strips are sliced here so the edge is clean


def group(name, C, first=False):
    """The moving part each face belongs to. C: middles of the faces. first: this is the car as it first appears, with its simple cabin."""
    name = name.split('.')[0]
    if first and name in STAND_IN: return np.full(len(C), 'Simple', 'U8')
    side = np.where(C[:, 1] < 0, 'R', 'L')
    if name in SIMPLE: return np.full(len(C), 'Simple2', 'U8')
    if name == 'Backing_Wing': return np.where((C[:, 2] > .70) & (C[:, 0] < .60), 'Simple2', 'Body').astype('U8')
    if name in BONNET: return np.full(len(C), 'Bonnet', 'U8')
    if BOOT.match(name): return np.full(len(C), 'Boot', 'U8')
    if FRONT.match(name): return np.char.add('DoorF', side)
    if REAR.match(name): return np.char.add('DoorR', side)
    if name in SPLIT: f, r = C[:, 0] > post(C[:, 2]), C[:, 0] > tail(C[:, 2]); return np.where(f, np.char.add('DoorF', side), np.where(r, np.char.add('DoorR', side), 'Body'))
    if name.startswith('Wheel_') and not name.startswith('Wheel_Bolt') and C[:, 0].min() > -1.4 and C[:, 0].max() < -.7: return np.full(len(C), 'Steer', 'U8')
    if name.startswith('Wiper_'): return np.full(len(C), 'Wiper' + name[6], 'U8')
    if name.startswith('Prop_'): return np.full(len(C), 'Prop', 'U8')
    return np.full(len(C), 'Body', 'U8')


def slice_(T, N, co, no):
    """Cut triangles (n x 3 x 3) with their directions along a plane, so nothing straddles it."""
    d = ((T - np.asarray(co, float)) * np.asarray(no, float)).sum(-1); s = d > 0; whole = s.all(1) | (~s).all(1); A, B = [T[whole]], [N[whole]]; t, n, e = T[~whole], N[~whole], d[~whole]; one = s[~whole].sum(1) == 1; lone = np.where(one, s[~whole].argmax(1), (~s[~whole]).argmax(1)); i = np.arange(len(t)); a, b, c = lone, (lone + 1) % 3, (lone + 2) % 3
    f, g = (e[i, a] / (e[i, a] - e[i, b]))[:, None], (e[i, a] / (e[i, a] - e[i, c]))[:, None]
    for X, out in ((t, A), (n, B)): p, q, r = X[i, a], X[i, b], X[i, c]; u, v = p + (q - p) * f, p + (r - p) * g; out += [np.stack([p, u, v], 1), np.stack([u, q, r], 1), np.stack([u, r, v], 1)]
    return np.concatenate(A), np.concatenate(B)
