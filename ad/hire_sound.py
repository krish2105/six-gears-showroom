"""The sound of "This is not an ad" (ad/hire/STORY.md): the car, the phone, taps on the page, and our own music. All made from sine waves and noise.
python hire_sound.py OUT.wav [nomusic]      120 beats a minute: one beat is 15 pictures.  P(picture) gives beats, T(picture) gives seconds"""
import sys, os, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; MUSIC = 'nomusic' not in sys.argv
src = open(os.path.join(HERE, '..', 'reel', 'sound.py')).read(); a = src.index('OUT = sys.argv[1]'); b = src.index('# ---- a three-cylinder engine'); exec('import wave\n' + src[a:b].replace('OUT = sys.argv[1]; ', '').replace('SPB = 2 / 3', 'SPB = 1 / 2').replace('N = 42 * R', 'N = 30 * R').replace('default_rng(7)', 'default_rng(21)'))
P, T = lambda p: p / 15., lambda p: p / 30.
def curve(pts): p = np.array(pts, float); return np.interp(np.arange(N) / R, p[:, 0] / 30., p[:, 1])

# ---- the engine: three cylinders, one push every 240 degrees
rpm = curve([(0, 3300), (44, 4700), (46, 3400), (89, 4900), (91, 4300), (119, 5200), (121, 2300), (150, 1100), (200, 850), (358, 900), (361, 2100), (419, 2700), (480, 900), (584, 1500), (586, 3200), (599, 5000), (601, 1400), (607, 5200), (614, 3000), (629, 1500), (631, 3600), (659, 5900), (662, 2600), (690, 1000), (900, 850)])
load = curve([(0, .85), (44, 1.), (46, .75), (89, 1.), (91, .8), (119, .8), (121, .1), (150, .06), (358, .1), (362, .30), (419, .34), (422, .1), (584, .1), (586, 1.), (599, 1.), (601, .4), (606, 1.), (611, .15), (629, .1), (631, .9), (659, 1.), (662, .12), (900, .06)])
near = curve([(0, .95), (44, 1.), (46, .9), (89, 1.), (91, .18), (104, .45), (111, 1.2), (115, .85), (119, .5), (121, .32), (160, .12), (180, 0), (358, 0), (362, .42), (418, .46), (421, 0), (584, 0), (586, .95), (599, .95), (600, .8), (614, .6), (616, 0), (629, 0), (631, .9), (658, 1.05), (662, .30), (700, .22), (755, .16), (766, 0), (900, 0)])
dop = curve([(0, 1), (90, 1), (91, 1.07), (108, 1.07), (114, .93), (119, .93), (121, 1), (900, 1)])
ph = TAU * np.cumsum(rpm * dop / 60) / R + .02 * np.cumsum(band(noise(30), 0, 14)) / 40; e = sum(a * np.sin(o * ph + q) / (1 + (o * rpm / 60 / (230 + 1700 * load)) ** 2) for o, a, q in ((.5, .16, 0), (1., .20, 1.), (1.5, 1., 0), (2., .14, 2.), (3., .72, .6), (4.5, .42, 1.3), (6., .30, .2), (7.5, .2, 2.2), (9., .16, .9), (12., .10, 1.7)))
puff = np.maximum(0, np.sin(1.5 * ph)) ** 3; e = np.tanh(1.6 * e) + band(noise(30), 300, 3400) * puff * (.05 + .40 * load); e = e * np.maximum(load, 0) ** .6 * near; eng = np.zeros((N + 6 * R, 2)); eng[:N] = np.stack([e, np.roll(e, int(.0007 * R))], 1) * .30; room.x[:N] += eng[:N] * .16

# ---- wind and tyres
air = curve([(0, .7), (89, .8), (91, .10), (105, .4), (111, 1.35), (117, .55), (121, .16), (126, .06), (190, .04), (195, 0), (359, 0), (361, .22), (419, .26), (421, 0), (584, 0), (586, .8), (599, .8), (600, 0), (629, 0), (631, .8), (659, 1.), (662, .12), (764, .06), (766, 0), (900, 0)]); fx.x[:N] += np.stack([band(noise(30), 130, 1700) for _ in (0, 1)], 1) * air[:, None] * .16
tyre = curve([(0, .5), (89, .5), (91, .1), (111, .7), (117, .3), (121, 0), (359, 0), (361, .3), (419, .3), (421, 0), (584, 0), (586, .6), (599, .6), (601, 0), (629, 0), (631, .6), (659, .6), (661, 0), (900, 0)]); fx.x[:N] += np.stack([band(noise(30), 60, 340) for _ in (0, 1)], 1) * tyre[:, None] * .28
both(fx, sweep(1.1, 300, 3200, .6, .62), P(111) - 1.36, .75, .3, .3)

# ---- the phone: it flies in, its glass rings once, and we fall into it
def tick(p, v=1., m=88, pan=0.): both(fx, pop(m, .10), P(p), .26 * v, pan, .3); fx.add(ends(band(noise(.02), 1800, 9000) * np.exp(-tt(.02) * 320), .0003), P(p), .30 * v, pan)
def thunk(p, v=1.): both(fx, boom(150, 58, .5, 11, 1.7), P(p), .50 * v, 0, .3); fx.add(ends(band(noise(.09), 200, 2600) * np.exp(-tt(.09) * 55), .0006), P(p), .55 * v)
def relay(p, v=1.): fx.add(ends(band(noise(.03), 1200, 7000) * np.exp(-tt(.03) * 200), .0004), P(p), .5 * v); fx.add(ends(np.sin(TAU * 210 * tt(.09)) * np.exp(-tt(.09) * 60)), P(p), .35 * v)
both(fx, sweep(1.0, 240, 2600, .5, .45), P(121), .40, -.3, .4); both(fx, bell(93, 1.6), P(136), .10, .1, .7); both(fx, sweep(1.35, 160, 5200, .5, .93, 1.7), P(195) - 2.62, .62, 0, .4); both(fx, boom(170, 41, 1.6, 2.6, 1.7), P(195), .70, 0, .4)
for k, p in enumerate((195, 210, 225, 240)): tick(p, 1., (86, 90, 93, 98)[k], (-.4, .3, -.1, -.35)[k])
for k, p in enumerate((255, 270, 285)):                                                                             # a scroll, and the lever goes home
    both(fx, sweep(.34, 500, 2400, .6, .55), P(p), .26, -.2 + .2 * k, .3); fx.add(ends(band(noise(.05), 500, 5200) * np.exp(-tt(.05) * 90), .0005), P(p + 7), .45, .1); both(fx, boom(210, 92, .20, 22, 1.4), P(p + 7), .34, .1, .2)
tick(302, 1., 90, .3); thunk(304, .6); both(fx, sweep(.8, 180, 900, .5, .4), P(304), .30, -.3, .3); thunk(330, 1.); both(fx, sweep(.6, 500, 160, .5, .3), P(330), .22, .2, .3)
tick(366, .9, 88, -.2); tick(402, .9, 86, -.45)
for p in list(range(368, 398, 10)) + list(range(404, 420, 10)): fx.add(ends(np.sin(TAU * 1250 * tt(.02)) * np.exp(-tt(.02) * 260), .0003), P(p), .20, -.1); fx.add(ends(np.sin(TAU * 960 * tt(.02)) * np.exp(-tt(.02) * 260), .0003), P(p + 5), .16, -.1)                                                # the indicator
for k, p in enumerate((420, 435, 450, 465)): both(fx, sweep(.42, 500 + 200 * k, 3000, .6, .35), P(p) - .16, .40, (-.5, .5)[k % 2], .3)

# ---- wires, clay, paint: small sparks while the lines are drawn, a long wipe, then the lamps
r = np.random.default_rng(5)
for k in range(34): p = 480 + 24 * r.uniform() ** .8; fx.add(ends(np.sin(TAU * r.uniform(2600, 7200) * tt(.03)) * np.exp(-tt(.03) * 170), .0003), P(p), .055, r.uniform(-.8, .8))
both(fx, boom(120, 36.7, 1.8, 2.2, 1.3), P(480), .55, 0, .4); both(fx, sweep(.95, 260, 3600, .4, .55), P(499), .50, .4, .4); both(fx, sweep(1.0, 260, 4600, .4, .55), P(529), .58, .4, .4); relay(555, 1.); relay(557.5, .7); both(fx, boom(100, 38, 1.0, 3.4, 1.4), P(555), .40, 0, .4)
for p in (570, 585, 600, 615): both(fx, boom(180, 41, .7, 6.5, 1.9), P(p), .72, 0, .3)
both(fx, bell(86, .9), P(600), .12, .1, .6); tick(615, .9, 93, .2); tick(622, .7, 98, .3); both(fx, sweep(1.05, 260, 5600, .5, .95, 1.5), P(628.5), .46, 0, .4); both(fx, boom(160, 36.7, 3.2, 1.4, 1.7), P(660), .85, 0, .5)

# ---- morning, and the light goes out
def bird(m, n, v, pan, at, seed):
    r = np.random.default_rng(seed); x = 0.
    for i in range(n): s = r.uniform(.05, .11); t = tt(s); f = hz(m + r.uniform(-1, 3)) * (1 + r.uniform(-.12, .2) * (t / s) + .03 * np.sin(TAU * 60 * t)); y = np.sin(TAU * np.cumsum(f) / R) * np.sin(np.pi * t / s) ** 1.5; fx.add(y, 0, v, pan, exact=at + x); room.add(y, 0, v * .8, pan, exact=at + x); x += s + r.uniform(.03, .10)
for i, (p, m, n, v, q) in enumerate(((128, 100, 4, .020, -.6), (150, 104, 5, .016, .6), (684, 100, 4, .028, -.6), (706, 104, 6, .022, .5), (736, 98, 3, .026, -.3))): bird(m, n, v, q, T(p), 60 + i)
both(fx, boom(90, 36.7, 2.4, 1.8, 1.2), P(765), .45, 0, .5); relay(880, .9)

# ---- the music: it drives from the first picture, holds its breath for the phone, plays with the page, opens at the end
if MUSIC:
    D, G, A, B = [50, 57, 62, 66, 69], [43, 55, 59, 62, 67], [45, 57, 61, 64, 69], [47, 54, 59, 62, 66]
    def bar(c, r, b, n, full=1.):                                                                                    # one chord for n beats
        pads.add(pad([m + 12 for m in c[1:]], n / 2 + .35, 1500 + 1500 * full, .03, .35), b, .55 + .30 * full); [beatkick(b + x, .72 + .28 * full) for x in range(n)]; [drum.add(CL, b + x, .22 + .18 * full) for x in range(n) if (b + x) % 2 == 1]; [drum.add(HH, b + .25 * h, (.09, .14, .27, .14)[h % 4], .2) for h in range(4 * n)]; full > .6 and [drum.add(HO, b + x + .5, .15, -.2) for x in range(n)]
        [bass.add(tone(hz(r + (12 if h % 4 == 3 else 0)), .26, 8, 4, .7, 1100 + 500 * full), b + .5 * h, .36 + .14 * full) for h in range(2 * n)]; [both(keys, mallet(c[1 + (h * 3) % 4] + 12 + (12 if h % 8 == 6 else 0), .8), b + .5 * h, .22, -.5 + (h % 5) * .25, .5) for h in range(2 * n)]
    both(fx, boom(170, 36.7, 2.4, 1.6, 1.9), 0, .80, 0, .5); bar(D, 38, 0, 4); bar(B, 35, 4, 4); both(keys, bell(81, 2.2), 0, .20, .2, .7)
    pads.add(pad([43, 55, 62, 69], 2.9, 800, .25, .25, 3.), 8, .85); bass.add(tone(hz(31), 2.2, 6, .8, .6, 700), 8, .42); [both(keys, felt(m, 2.6), P(p), .27, q, .8) for p, m, q in ((120, 74, -.2), (135, 81, .2), (150, 78, 0), (165, 81, .2))]; [drum.add(CL, 12 + i * .25, .06 + .06 * i) for i in range(4)]
    for c, r_, b_, n, f in ((D, 38, 13, 4, .55), (G, 31, 17, 3, .55), (A, 33, 20, 4, .7), (B, 35, 24, 4, .85), (G, 31, 28, 4, 1.)): bar(c, r_, b_, n, f)
    pads.add(pad([38, 50, 57, 62], 3.3, 600, .1, .3, 2.6), 32, .95); [bass.add(tone(hz(38), .30, 6, 5, .8, 700), 32 + .5 * h, .20 + .02 * h) for h in range(12)]; [both(keys, mallet(m, .7), 32 + .25 * h, .13, -.6 + (h % 7) * .2, .7) for h, m in enumerate([74, 81, 86, 78] * 6)]; [beatkick(34 + x, .5) for x in range(4)]; both(keys, bell(86, 2.4), 37, .22, .2, .7)
    for k, (c, r_) in enumerate(((D, 38), (A, 33), (B, 35), (G, 31))): b_ = 38 + k; beatkick(b_, 1.); drum.add(CL, b_, .34); pads.add(pad([m + 12 for m in c[1:]], .40, 4200, .008, .12), b_, 1.0); bass.add(tone(hz(r_), .36, 9, 3, .6, 1800), b_, .55); both(keys, bell(c[4] + 12, 1.2), b_, .16, .2, .6)
    pads.add(pad([45, 57, 64, 69, 73], 1.05, 1600, .02, .06, 5.), 42, .9); [drum.add(CL, 42 + .25 * i, .10 + .045 * i) for i in range(8)]; [beatkick(42 + x, .9) for x in range(2)]; [bass.add(tone(hz(33), .22, 8, 5, .7, 1600), 42 + .25 * h, .34) for h in range(8)]
    pads.add(pad([50, 57, 62, 66, 69, 76], 4.4, 1900, .06, 1.2), 44, 1.); bass.add(tone(hz(38), 3.6, 6, .5, .5, 900), 44, .5); [both(keys, felt(m, 3.4), P(p), .30, q, .8) for p, m, q in ((660, 78, -.2), (675, 81, .1), (690, 86, .3), (720, 78, -.2), (735, 81, .1), (750, 88, .3))]
    pads.add(pad([43, 55, 62, 66, 69, 74], 5.4, 1100, .5, 2.6), 51, .85); bass.add(tone(hz(43 - 12), 3.6, 6, .5, .5, 700), 51, .42); [both(keys, felt(m, 3.6), P(p), .26, q, .9) for p, m, q in ((765, 74, -.2), (780, 81, .1), (795, 86, .3), (825, 78, -.2), (840, 81, .0), (855, 86, .3))]; both(keys, bell(93, 3), P(870), .12, .3, .8)

b = src.index('# ---- one room, the kick makes space'); exec(src[b:].replace('sys.argv[2]) if len(sys.argv) > 2 else 1.', "os.environ.get('GAIN', 1.))").replace('int(1.1 * R)', 'int(.35 * R)'))
