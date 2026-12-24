"""The film's sound: a phone alarm, a car waking up, the road, birds, and our own music under it. All made from sine waves and noise.
python sound.py OUT.wav [nomusic]      120 beats a minute, so one beat is half a second (12 pictures)"""
import sys, os, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; MUSIC = 'nomusic' not in sys.argv
src = open(os.path.join(HERE, '..', 'reel', 'sound.py')).read(); a = src.index('OUT = sys.argv[1]'); b = src.index('# ---- a three-cylinder engine'); exec('import wave\n' + src[a:b].replace('OUT = sys.argv[1]; ', '').replace('SPB = 2 / 3', 'SPB = 1 / 2').replace('N = 42 * R', 'N = 30 * R').replace('default_rng(7)', 'default_rng(12)'))
F = lambda f: f / 12.                                                                    # picture number -> beat
def curve(pts): p = np.array(pts, float); return np.interp(np.arange(N) / R, p[:, 0], p[:, 1])

# ---- 5:42. The phone buzzes on a table, twice, and a hand stops it
def buzz(s): t = tt(s); f = 168 + 6 * np.sin(TAU * 7 * t); p = TAU * np.cumsum(f) / R; y = np.tanh(2.2 * np.sin(p)) + .5 * np.sin(2 * p) + .35 * np.sin(5 * p + 1) * (np.sin(TAU * 42 * t) > 0); return ends(band(y, 90, 3800) * (.8 + .2 * np.sin(TAU * 28 * t)), .012, .03)
for t0 in (.10, .46): both(fx, buzz(.26), 0, .0); fx.add(buzz(.27), 0, .20, .12, exact=t0); room.add(buzz(.27), 0, .05, 0, exact=t0)
fx.add(ends(band(noise(.05), 300, 3000) * np.exp(-tt(.05) * 80), .0005), 0, .35, .1, exact=.86)
night = curve([(0, .5), (1, .8), (9.5, .5), (10, .1), (30, .1)]); fx.x[:N] += np.stack([band(noise(30), 60, 420) for _ in (0, 1)], 1) * night[:, None] * .035
crick = np.zeros(N); t = np.arange(N) / R; crick = np.sin(TAU * 4300 * t) * (np.sin(TAU * 31 * t) > .1) * (np.sin(TAU * 1.35 * t) > .35) * curve([(0, .3), (1, 1), (9.4, .7), (10.2, .0), (30, 0)]); fx.x[:N] += np.stack([crick, np.roll(crick, 400)], 1) * .008

# ---- the lamps and the light that runs over the car
def relay(f, v=1.): fx.add(ends(band(noise(.03), 1200, 7000) * np.exp(-tt(.03) * 200), .0004), 0, .5 * v, 0, exact=f / 24); fx.add(ends(np.sin(TAU * 210 * tt(.09)) * np.exp(-tt(.09) * 60)), 0, .35 * v, 0, exact=f / 24)
def swell(f, m, s=1.4, v=.3): y = pad([m, m + 7, m + 12, m + 19], s, 2600, .02, s * .8); fx.add(y, 0, v, exact=f / 24); room.add(y, 0, v * .6, exact=f / 24)
both(fx, sweep(2.2, 160, 1500, .5, .62), F(6), .34, -.2, .5); relay(67, .8); relay(71, 1.); swell(71, 62, 1.6, .55); both(fx, sweep(1.6, 240, 2200, .5, .5), F(94), .36, .4, .4); relay(137, 1.); swell(137, 50, 1.3, .6); both(fx, boom(90, 38, 1.6, 2.6, 1.2), F(137), .42, 0, .4)
for f in (60, 96, 192): both(fx, boom(110, 36.7, 1.8, 2.4, 1.3), F(f), .40, 0, .4)
# the start: a button, the dials' greeting, the starter, and it catches
fx.add(ends(band(noise(.04), 200, 2600) * np.exp(-tt(.04) * 120), .0005), 0, .7, .1, exact=157 / 24); both(fx, bell(86, 1.4), F(163), .14, .1, .6); both(fx, bell(93, 1.4), F(167), .11, .2, .6)
s = .52; t = tt(s); crank = band(noise(s), 180, 2400) * (.35 + .65 * np.abs(np.sin(TAU * 7.2 * t)) ** 2) + .5 * np.sin(TAU * (120 + 60 * np.abs(np.sin(TAU * 7.2 * t))) * t); fx.add(ends(crank, .01, .05), 0, .42, 0, exact=171 / 24)

# ---- the engine: three cylinders, one push every 240 degrees
Tc = lambda f: f / 24
rpm = curve([(0, 0), (Tc(181), 250), (Tc(184), 1750), (Tc(192), 1150), (Tc(214), 900), (Tc(222), 900), (Tc(230), 2600), (Tc(240), 2300), (Tc(262), 3300), (Tc(284), 4300), (Tc(288), 3100), (Tc(322), 4500), (Tc(325), 2900), (Tc(358), 4700), (Tc(361), 3000), (Tc(406), 5100), (Tc(409), 2300), (Tc(443), 2700), (Tc(445), 3500), (Tc(490), 5600), (Tc(493), 3900), (Tc(515), 5000), (Tc(517), 3600), (Tc(534), 4400), (Tc(545), 3000), (Tc(552), 1500), (Tc(562), 900), (30, 860)])
load = curve([(0, 0), (Tc(181), 0), (Tc(183), .5), (Tc(196), .14), (Tc(222), .10), (Tc(230), .5), (Tc(286), .75), (Tc(290), .5), (Tc(323), .75), (Tc(326), .7), (Tc(359), .95), (Tc(363), .7), (Tc(407), 1.), (Tc(410), .28), (Tc(443), .30), (Tc(446), .75), (Tc(491), 1.), (Tc(494), .7), (Tc(515), .9), (Tc(518), .6), (Tc(536), .8), (Tc(548), .15), (Tc(560), .07), (Tc(596), .06), (Tc(600), .0), (30, 0)])
near = curve([(0, 0), (Tc(181), .8), (Tc(238), .75), (Tc(240), .16), (Tc(270), .42), (Tc(284), 1.), (Tc(290), .75), (Tc(322), .14), (Tc(324), .85), (Tc(407), .85), (Tc(409), .42), (Tc(443), .42), (Tc(445), .9), (Tc(515), .8), (Tc(517), .22), (Tc(530), .5), (Tc(539), 1.15), (Tc(543), .8), (Tc(552), .3), (Tc(556), .28), (Tc(596), .22), (Tc(600), 0), (30, 0)])
dop = curve([(0, 1), (Tc(240), 1.05), (Tc(280), 1.05), (Tc(288), .95), (Tc(322), .95), (Tc(324), 1), (Tc(516), 1), (Tc(517), 1.07), (Tc(537), 1.07), (Tc(541), .93), (Tc(552), .96), (Tc(553), 1), (30, 1)])
ph = TAU * np.cumsum(rpm * dop / 60) / R + .02 * np.cumsum(band(noise(30), 0, 14)) / 40; e = sum(a * np.sin(o * ph + q) / (1 + (o * rpm / 60 / (230 + 1700 * load)) ** 2) for o, a, q in ((.5, .16, 0), (1., .20, 1.), (1.5, 1., 0), (2., .14, 2.), (3., .72, .6), (4.5, .42, 1.3), (6., .30, .2), (7.5, .2, 2.2), (9., .16, .9), (12., .10, 1.7)))
puff = np.maximum(0, np.sin(1.5 * ph)) ** 3; e = np.tanh(1.6 * e) + band(noise(30), 300, 3400) * puff * (.05 + .40 * load); e = e * np.maximum(load, 0) ** .6 * near; eng = np.zeros((N + 6 * R, 2)); eng[:N] = np.stack([e, np.roll(e, int(.0007 * R))], 1) * .30; room.x[:N] += eng[:N] * .18

# ---- wind, tyres, and the two times the car goes past us
air = curve([(0, 0), (Tc(239), 0), (Tc(241), .10), (Tc(280), .5), (Tc(287), .8), (Tc(292), .35), (Tc(323), .08), (Tc(325), .75), (Tc(407), .75), (Tc(410), .22), (Tc(443), .22), (Tc(446), .8), (Tc(515), .9), (Tc(518), .12), (Tc(533), .45), (Tc(539), 1.3), (Tc(546), .5), (Tc(552), .10), (30, .05)]); w = np.stack([band(noise(30), 130, 1700) for _ in (0, 1)], 1); fx.x[:N] += w * air[:, None] * .17
tyre = curve([(0, 0), (Tc(323), 0), (Tc(325), .6), (Tc(359), .45), (Tc(515), .45), (Tc(518), .0), (30, 0)]); fx.x[:N] += np.stack([band(noise(30), 60, 340) for _ in (0, 1)], 1) * tyre[:, None] * .30
both(fx, sweep(1.2, 300, 2600, .6, .72), F(264), .60, -.4, .3); both(fx, sweep(1.1, 300, 3200, .6, .70), F(520), .75, .4, .3); both(fx, sweep(.7, 500, 2400, .5, .6), F(500), .28, -.3, .3)

# ---- morning: birds, a warm breeze, metal ticking as it cools
def bird(m, n, v, pan, at, seed):
    r = np.random.default_rng(seed); x = 0.
    for i in range(n): s = r.uniform(.05, .11); t = tt(s); f = hz(m + r.uniform(-1, 3)) * (1 + r.uniform(-.12, .2) * (t / s) + .03 * np.sin(TAU * 60 * t)); y = np.sin(TAU * np.cumsum(f) / R) * np.sin(np.pi * t / s) ** 1.5; fx.add(y, 0, v, pan, exact=at + x); room.add(y, 0, v * .8, pan, exact=at + x); x += s + r.uniform(.03, .10)
for i, (at, m, n, v, p) in enumerate(((23.5, 100, 4, .030, -.6), (24.3, 104, 6, .024, .5), (25.2, 98, 3, .030, -.3), (25.9, 103, 5, .022, .7), (26.7, 100, 4, .020, -.6), (27.6, 104, 5, .014, .4))): bird(m, n, v, p, at, 40 + i)
for i, x in enumerate((25.35, 25.75, 26.35)): fx.add(ends(np.sin(TAU * 3100 * tt(.05)) * np.exp(-tt(.05) * 130), .0004), 0, .05, .2, exact=x)
relay(706, .8)

# ---- the music: almost nothing in the dark, a pulse when it starts, everything at first sun, then one chord
if MUSIC:
    D, G, A, B = [50, 57, 62, 66, 69], [43, 55, 59, 62, 67], [45, 57, 61, 64, 69], [47, 54, 59, 62, 66]
    pads.add(pad([38, 50, 57], 7.8, 420, 2.5, 1.0, .4), F(24), .75); [both(keys, felt(m, 3.4), F(f), v, p, .8) for f, m, v, p in ((24, 74, .20, -.2), (60, 69, .20, .2), (96, 66, .22, -.1), (132, 64, .20, .2), (144, 62, .18, 0), (192, 69, .22, -.2), (216, 74, .22, .2))]
    for b in np.arange(16, 27, .5): bass.add(tone(hz(38 if b < 24 else 43), .30, 6, 5, .8, 900), b, .10 + .24 * (b - 16) / 11)
    pads.add(pad([43, 55, 62, 69], 3.6, 700, .8, .4, 3.), F(240), .7); both(fx, sweep(1.9, 200, 6500, .5, .97, 1.8), F(279), .50, 0, .4); [drum.add(CL, 25 + i * .25, .04 + .04 * i) for i in range(8)]
    both(fx, boom(170, 36.7, 2.8, 1.5, 1.9), 27, .85, 0, .5)
    for bar, (c, r) in enumerate(((D, 38), (A, 45 - 12), (B, 47 - 12), (G, 43 - 12), (D, 38))):               # 19 beats of drive: pictures 324 to 552
        b = 27 + 4 * bar; n = 4 if bar < 4 else 3
        pads.add(pad([m + 12 for m in c[1:]], n / 2 + .35, 3000, .03, .35), b, .85); [beatkick(b + x, 1.) for x in range(n)]; [drum.add(CL, b + x, .40) for x in (1, 3) if x < n]; [drum.add(HH, b + .25 * h, (.10, .16, .30, .16)[h % 4], .2) for h in range(4 * n)]; [drum.add(HO, b + x + .5, .16, -.2) for x in range(n)]
        [bass.add(tone(hz(r + (12 if h % 4 == 3 else 0)), .26, 8, 4, .7, 1600), b + .5 * h, .50) for h in range(2 * n)]; [both(keys, mallet(c[1 + (h * 3) % 4] + 12 + (12 if h % 8 == 6 else 0), .8), b + .5 * h, .22, -.5 + (h % 5) * .25, .5) for h in range(2 * n)]
        both(keys, bell(c[4] + 12, 2.4), b, .22, .2, .7)
    both(fx, sweep(1.3, 300, 5200, .5, .96, 1.6), F(518), .42, 0, .4); both(fx, boom(150, 36.7, 3.2, 1.3, 1.6), 46, .75, 0, .6)
    pads.add(pad([50, 57, 62, 66, 69, 76], 6.6, 1700, .15, 3.2), 46, .95); bass.add(tone(hz(38), 4.5, 6, .5, .5, 900), 46, .5); [both(keys, felt(m, 3.6), F(f), .30, p, .8) for f, m, p in ((564, 78, -.2), (576, 81, .1), (600, 86, .3), (636, 74, -.2), (648, 78, 0), (660, 81, .2), (684, 86, .3))]; both(keys, bell(90, 3), F(636), .14, .3, .8)

b = src.index('# ---- one room, the kick makes space'); exec(src[b:].replace("fade[-f:] =", "fade[-f:] =").replace('sys.argv[2]) if len(sys.argv) > 2 else 1.', "os.environ.get('GAIN', 1.))").replace('int(1.1 * R)', 'int(.45 * R)'))
