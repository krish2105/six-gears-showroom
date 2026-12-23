"""The four places: their sky, the light in it, and where the lanes are. Blender metres: x forward, y left, z up; the car's lane is y = 0. India keeps left, Dubai keeps right."""
import os
# the page turns its sky by T (drive/places.js skyTurn); the same sky in Blender is turned by pi - T
PH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'renders', 'polyhaven', 'sky')
SKIES = {
    'city': dict(colour=(.020, .021, .030), power=1., lamps=[((5, -7, 8.5), (1., .74, .46), 900, .6), ((-9, -5, 8.5), (1., .74, .46), 500, .6), ((3, 9, 2.4), (1., .86, .66), 220, 1.6)], ground=(.03, .03, .032)),
    'hills': dict(file=os.path.join(PH, 'kloofendal_overcast_puresky.hdr'), turn=3.1416, power=1.0, ground=(.07, .08, .05)),
    'coast': dict(file=os.path.join(PH, 'qwantani_sunset_puresky.hdr'), turn=2.0249, power=1.0, ground=(.20, .15, .10)),
    'dubai': dict(file=os.path.join(PH, 'qwantani_late_afternoon_puresky.hdr'), turn=5.5505, power=1.0, ground=(.34, .28, .20)) }
