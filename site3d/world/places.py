"""The four places: their sky, the light in it, and where the lanes are. Blender metres: x forward, y left, z up; the car's lane is y = 0. India keeps left, Dubai keeps right."""
import os
# the page turns its sky by T (drive/places.js skyTurn); the same sky in Blender is turned by -T
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'renders', 'polyhaven', 'sky')
SKIES = {
    'city': dict(colour=(.020, .021, .030), power=1., lamps=[((5, -7, 8.5), (1., .74, .46), 900, .6), ((-9, -5, 8.5), (1., .74, .46), 500, .6), ((3, 9, 2.4), (1., .86, .66), 220, 1.6)], ground=(.03, .03, .032)),
    'hills': dict(file=os.path.join(PH, 'kloofendal_overcast_puresky.hdr'), turn=0., power=1.0, ground=(.07, .08, .05)),
    'coast': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=-1.117, power=1.0, ground=(.20, .15, .10)),
    # sets of plants shared by the Indian roads: a low golden sun, sunset, a high clear sun, and street lamps at night
    'day': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=5.5505, power=1.0, ground=(.26, .20, .15)),
    'dusk': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=2.0249, power=1.0, ground=(.20, .15, .10)),
    'noon': dict(file=os.path.join(PH, 'kloofendal_43d_clear_puresky.hdr'), turn=3.1416, power=1.0, ground=(.28, .25, .21)),
    'night': dict(colour=(.040, .046, .075), power=1., lamps=[((5, -7, 8.), (1., .80, .55), 900, .7), ((-7, 6, 8.), (1., .80, .55), 700, .7), ((2, 7, 3.), (1., .86, .66), 160, 1.6)], ground=(.05, .05, .05)),
    # each road turns its sky so the sun stands where it shows the sights best (turn = -skyTurn in drive/places.js); the sun comes from the direction .63 + turn, clockwise from straight ahead
    'jln': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=1.81, power=1.0),
    'pinkcity': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=2.02, power=1.0),
    'amer': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=2.12, power=1.0, ground=(.20, .15, .10)),
    'statue': dict(colour=(.085, .105, .175), power=1., ground=(.04, .04, .04)),
    'ladakh': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=-3.07, power=1.0),
    'kartavya': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=2.02, power=1.0),
    'rann': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=-.40, power=1.0, ground=(.55, .42, .34)),
    'marine': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=-1.60, power=.55, ground=(.10, .08, .07)),
    'dubai': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=2.4089, power=1.0, ground=(.34, .28, .20)) }
