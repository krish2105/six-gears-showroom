"""The sound of "Six gears" (STORY.md): our own music and every click, made from sine waves and noise.   python sound.py OUT.wav [nomusic]
120 beats a minute; every time below is a beat, the same clock that drives the pictures."""
import sys, os, numpy as np, wave
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]; MUSIC = 'nomusic' not in sys.argv
src = open(os.path.join(HERE, '..', 'reel', 'sound.py')).read(); a = src.index('OUT = sys.argv[1]'); b = src.index('# ---- a three-cylinder engine'); exec('import wave\n' + src[a:b].replace('OUT = sys.argv[1]; ', '').replace('SPB = 2 / 3', 'SPB = 1 / 2').replace('N = 42 * R', 'N = 30 * R').replace('default_rng(7)', 'default_rng(33)'))
r = np.random.default_rng(9)
def tick(b, v=1., m=88, pan=0.): both(fx, pop(m, .10), b, .26 * v, pan, .3); fx.add(ends(band(noise(.02), 1800, 9000) * np.exp(-tt(.02) * 320), .0003), b, .30 * v, pan)
def clunk(b, v=1.): both(fx, boom(210, 84, .22, 20, 1.6), b, .55 * v, 0, .25); fx.add(ends(band(noise(.05), 500, 5600) * np.exp(-tt(.05) * 95), .0005), b, .62 * v, .1); fx.add(ends(np.sin(TAU * 1480 * tt(.05)) * np.exp(-tt(.05) * 110), .0004), b, .14 * v, .1)
def rush(b, s=.8, v=.5, lo=300, hi=3600, pan=0., peak=.55): both(fx, sweep(s, lo, hi, .55, peak), b - s * peak / SPB, v, pan, .35)
def relay(b, v=1.): fx.add(ends(band(noise(.03), 1200, 7000) * np.exp(-tt(.03) * 200), .0004), b, .5 * v); fx.add(ends(np.sin(TAU * 210 * tt(.09)) * np.exp(-tt(.09) * 60)), b, .35 * v)

# ---- 0 to 6: six letters land, the car whips round, the gate draws itself
for i in range(6): b0 = (.0 + i * .13) if i < 3 else (1.0 + (i - 3) * .13); both(fx, boom(150 - 6 * i, 52 + 3 * i, .5, 9, 1.7), b0, .52, (-.4, 0, .4)[i % 3], .3)
rush(.9, 1.3, .62, 220, 4200, .1, .6); relay(2.0, 1.); relay(2.14, .7); both(fx, boom(120, 41, 1.2, 3, 1.5), 2.2, .55, 0, .4); rush(2.3, .5, .40, 600, 3000)
rush(4.4, .8, .5, 3000, 260, 0, .5); [tick(4.62 + .09 * i, .55, 76 + 3 * i, -.5 + .17 * i) for i in range(7)]; clunk(5.35, .6); clunk(5.82, 1.25); rush(6.25, .8, .62, 260, 5000, 0, .6)
for t in (14.55, 20.55, 26.55, 34.55, 42.55): clunk(t + .26, .5); clunk(t + .68, 1.1); rush(t + .5, .7, .44, 300, 2800)
clunk(49.62, .5); clunk(50.18, 1.2); rush(50, .7, .44, 300, 2800)

# ---- 1 colour: a drop of paint on each beat, then eight stripes
for k in range(7): both(fx, pop(74 + (0, 3, 7, 10, 12, 15, 19)[k], .16), 6 + k, .34, (-.35, .35)[k % 2], .4); rush(6 + k + .12, .34, .26, 700, 3800, (-.4, .4)[k % 2])
for i in range(8): both(fx, sweep(.22, 900 + 180 * i, 2600 + 240 * i, .5, .5), 12.95 + .035 * (7 - i if i % 2 else i) - .05, .30, -.7 + .2 * i, .2)
[tick(13.62 + .165 * i, .42, 79 + 2 * i, -.7 + .2 * i) for i in range(8)]; both(fx, pop(67, .2), 13.45, .5, 0, .3)

# ---- 2 size: a pen, a scan with a click on every 10 centimetres, two callipers
t_ = tt(.85); pen = band(noise(.85), 1800, 6400) * (.55 + .45 * np.sin(TAU * 11 * t_) ** 2) * np.sin(np.pi * np.clip(t_ / .85, 0, 1)) ** .5; fx.add(ends(pen, .01, .05), 15.05, .13, .2)
for k in range(46): u = k / 45; s_ = .5 - np.sin(np.arcsin(1 - 2 * u) / 3); fx.add(ends(np.sin(TAU * (1500 if k % 10 else 2100) * tt(.018)) * np.exp(-tt(.018) * 260), .0003), 16.62 + s_ * .96, .16 if k % 10 else .30, -.3)
for q, m in ((18.0, 81), (19.0, 86)): tick(q, .9, m, -.2); tick(q + .22, .7, m + 3, .3)

# ---- 3 engine: the same crank as in the picture, a push whenever a letter fires
def turns(b): t = np.maximum(0, b - 20.4); return np.where(t < 4.4, .62 * t + .05 * t * t, 3.696 + 1.06 * (t - 4.4) + .42 * np.maximum(0, t - 4.4) ** 2)
bb = np.linspace(20.8, 27.0, 60000); tu = turns(bb)
for i in range(3):
    v = np.floor(tu - i / 3); at = bb[1:][np.diff(v) > 0]
    for q in at: g = .9 * min(1., (27.05 - q) * 2.2); both(fx, boom(170 + 14 * i, 58 + 5 * i, .26, 15, 2.2), q, .46 * g, (-.45, 0, .45)[i], .2); fx.add(ends(band(noise(.10), 240, 2600) * np.exp(-tt(.10) * 42), .0006), q, .40 * g, (-.45, 0, .45)[i])
for b0, m in ((23.05, 74), (25.05, 78)): [tick(b0 + .06 * i * (1 + .05 * i), .32, m + i, .2) for i in range(12)]; both(fx, bell(m + 12, 1.1), b0 + .92, .12, .1, .6)

# ---- 4 parts: apart, five labels, and everything runs back
both(fx, boom(180, 36, 1.7, 2.3, 1.9), 28.0, .85, 0, .5); rush(28.1, .9, .6, 260, 5200, 0, .35)
for k in range(46): fx.add(ends(np.sin(TAU * r.uniform(1800, 5600) * tt(.04)) * np.exp(-tt(.04) * 120), .0003), 28.02 + 1.7 * r.uniform() ** 1.7, .085, r.uniform(-.9, .9))
for i, q in enumerate((28.6, 29., 29.4, 29.8, 30.2)): tick(q, .8, (81, 84, 86, 89, 93)[i], (.4, .5, -.5, .5, -.2)[i])
both(fx, sweep(1.25, 260, 6400, .5, .95, 1.6), 34.2 - 2.4, .55, 0, .4); clunk(34.2, 1.5); both(fx, boom(160, 41, .9, 4.5, 1.8), 34.2, .8, 0, .35)

# ---- 5 roads: a rush between two names, tyres under it
for k, q in enumerate((36.45, 37.75, 39.05, 40.35, 41.65)): rush(q - .1, .75, .62, 220, 3200, (-.4, .4)[k % 2], .5); both(fx, boom(130, 49, .5, 8, 1.6), q + .22, .42, 0, .3)
# ---- 6 website: a finger, the car jumps out of the glass, and back in
rush(43.5, .7, .40, 300, 2200); tick(43.62, .7, 90, .3); rush(45.75, .8, .62, 240, 5200, 0, .5); both(fx, boom(170, 45, .9, 4.5, 1.8), 45.85, .62, 0, .35); rush(47.25, .6, .5, 4200, 300, 0, .5); both(fx, pop(93, .14), 47.32, .4, 0, .4); tick(47.95, .6, 86, .3); tick(49.6, .6, 86, -.3)
# ---- R: the beep of a car that backs up
for k in range(5): t = tt(.24); y = (np.sin(TAU * 1050 * t) + .25 * np.sin(TAU * 2100 * t)) * np.minimum(1, t / .004) * np.minimum(1, (.24 - t) / .02); both(fx, y, 50.5 + .5 * k, .085 + .012 * k, .1, .25)
both(fx, sweep(1.2, 160, 2400, .5, .95, 1.5), 53 - 2.3, .5, 0, .3); both(fx, boom(170, 36, 2.6, 1.6, 1.9), 53.05, .95, 0, .5)
# ---- the name: the ball hops in, and at the end it rolls over us, back to the start
for i, q in enumerate((53.72, 54.05, 54.38)): both(fx, pop((69, 73, 76)[i], .16), q, .36 - .06 * i, .3, .4)
both(fx, sweep(.75, 180, 5200, .5, .96, 1.5), 58.5, .5, 0, .3)

# ---- music: a drive in D, thin where you must read, full where it moves
if MUSIC:
    D, G, A, B = [50, 57, 62, 66, 69], [43, 55, 59, 62, 67], [45, 57, 61, 64, 69], [47, 54, 59, 62, 66]; ROOT = {id(D): 38, id(G): 31, id(A): 33, id(B): 35}
    def bar(c, b, n, full=1., drums=True, mel=True):
        r0 = ROOT[id(c)]; pads.add(pad([m + 12 for m in c[1:]], n / 2 + .3, 1300 + 1700 * full, .02, .3), b, .50 + .35 * full)
        if drums: [beatkick(b + x, .70 + .30 * full) for x in range(int(np.ceil(n)))]; [drum.add(CL, b + x, .24 + .20 * full) for x in range(int(n)) if round(b + x) % 2 == 1]; [drum.add(HH, b + .25 * h, (.08, .13, .26, .13)[h % 4], .2) for h in range(int(4 * n))]; full > .7 and [drum.add(HO, b + x + .5, .15, -.2) for x in range(int(n))]
        [bass.add(tone(hz(r0 + (12 if h % 4 == 3 else 7 if h % 8 == 6 else 0)), .24, 8, 4, .7, 1000 + 700 * full), b + .5 * h, .36 + .16 * full) for h in range(int(2 * n))]
        if mel: [both(keys, mallet(c[1 + (h * 3) % 4] + 12 + (12 if h % 8 in (3, 6) else 0), .7), b + .25 * h, .17 if h % 2 else .24, -.5 + (h % 5) * .25, .5) for h in range(int(4 * n)) if h % 4 != 1]
    both(fx, boom(170, 36.7, 2.2, 1.7, 1.9), 0, .85, 0, .5); bar(D, 0, 2, 1., mel=False); bar(D, 2, 2, 1.); both(keys, bell(81, 2.), 2, .18, .2, .7)
    pads.add(pad([43, 55, 62, 69], 1.05, 700, .05, .2, 5.), 4, .9); [drum.add(CL, 5 + .25 * i, .10 + .06 * i) for i in range(4)]
    bar(D, 6, 2); bar(B, 8, 2); bar(G, 10, 2); bar(A, 12, 1); bar(A, 13, 2, 1.)
    [both(keys, bell(m, 1.), 6 + k, .10, .1, .5) for k, m in enumerate((74, 78, 81, 83, 86, 88, 90))]
    pads.add(pad([43, 55, 62, 66, 69], 3.2, 900, .1, .3, 2.), 15, .85); [bass.add(tone(hz(31), .28, 6, 5, .8, 700), 15 + .5 * h, .26) for h in range(6)]; [beatkick(15 + x, .55) for x in range(6)]; [drum.add(HH, 15.5 + x, .16, .2) for x in range(6)]; bar(A, 18, 3, .6, drums=False)
    bar(B, 21, 2, .55, mel=False); bar(G, 23, 2, .75, mel=False); bar(A, 25, 2, .9, mel=False); [drum.add(CL, 26 + .25 * i, .12 + .06 * i) for i in range(4)]
    pads.add(pad([38, 50, 57, 62], .55, 500, .02, .1, 2.), 27, .9); pads.add(pad([50, 57, 62, 66, 69, 76], 3.0, 2300, .01, .6), 28, 1.); bass.add(tone(hz(38), 2.6, 6, .6, .5, 800), 28, .5); [both(keys, mallet(m, .8), 28 + .25 * h, .17, -.6 + (h % 7) * .2, .7) for h, m in enumerate([74, 81, 86, 78, 83, 90, 78, 85] * 3) if h < 19]; [beatkick(29 + x, .5) for x in range(4)]; [drum.add(HH, 29 + .5 * h, .13, .2) for h in range(8)]
    for q, c in enumerate((D, B, G, A)): bar(c, 35 + 2 * q, 2, 1.)
    bar(D, 43, 2, .85); bar(G, 45, 2, 1.); bar(B, 47, 2, 1.); bar(A, 49, 1, 1.)
    [beatkick(50 + x, .8) for x in range(3)]; [bass.add(tone(hz(33), .22, 8, 5, .7, 1500), 50 + .5 * h, .42) for h in range(6)]; [drum.add(CL, 52 + .25 * i, .12 + .07 * i) for i in range(4)]
    pads.add(pad([50, 57, 62, 66, 69, 76], 3.7, 2000, .02, 1.4), 53, 1.); bass.add(tone(hz(38), 3., 6, .5, .5, 900), 53, .5); [both(keys, felt(m, 2.8), q, .28, p_, .8) for q, m, p_ in ((53, 78, -.2), (54, 81, .1), (55, 86, .3), (56, 81, -.2), (57, 78, .1), (58, 74, .3))]; [beatkick(53 + 2 * x, .45) for x in range(3)]

eng = np.zeros_like(fx.x); b = src.index('# ---- one room, the kick makes space'); exec(src[b:].replace('sys.argv[2]) if len(sys.argv) > 2 else 1.', "os.environ.get('GAIN', 1.))").replace('int(1.1 * R)', 'int(.05 * R)'))
