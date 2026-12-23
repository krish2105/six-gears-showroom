"""The reel's music, engine and air, made from sine waves and noise. 90 beats a minute, so one gear lasts two beats."""
import sys, numpy as np, wave
OUT = sys.argv[1]; R = 48000; SPB = 2 / 3; N = 42 * R; rng = np.random.default_rng(7); TAU = 2 * np.pi
hz = lambda m: 440 * 2 ** ((m - 69) / 12); tt = lambda s: np.arange(int(s * R)) / R
def band(x, lo=0, hi=1e9, k=2):
    F = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / R); g = 1 / np.sqrt(1 + (f / hi) ** (2 * k)); g = g * (1 / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * k)) if lo else 1); return np.fft.irfft(F * (g if x.ndim == 1 else g[:, None]), len(x), axis=0)
noise = lambda s: rng.standard_normal(int(s * R))
def ends(x, a=.002, r=.01): n, m = max(1, int(a * R)), max(1, int(r * R)); x = x.copy(); x[:n] *= np.linspace(0, 1, n) if x.ndim == 1 else np.linspace(0, 1, n)[:, None]; x[-m:] *= np.linspace(1, 0, m) if x.ndim == 1 else np.linspace(1, 0, m)[:, None]; return x
class Bus:
    def __init__(s): s.x = np.zeros((N + 6 * R, 2))
    def add(s, y, b, g=1., pan=0., exact=None):
        i = int(round((b * SPB if exact is None else exact) * R)); y = np.asarray(y)
        if y.ndim == 1: a = (pan + 1) * np.pi / 4; y = np.stack([y * np.cos(a), y * np.sin(a)], 1) * 1.2
        if i < 0: y = y[-i:]; i = 0
        n = min(len(y), len(s.x) - i); s.x[i:i + n] += y[:n] * g
drum, bass, keys, pads, fx, room = Bus(), Bus(), Bus(), Bus(), Bus(), Bus()
def both(bus, y, b, g=1., pan=0., wet=.25): bus.add(y, b, g, pan); room.add(y, b, g * wet, pan * .6)

# ---- instruments
def tone(f, s, bright=6., d=3., dn=1.2, top=9000, odd=False, det=0.):               # a string of harmonics; the high ones fade first
    t = tt(s); y = np.zeros(len(t))
    for n in range(1, int(min(48, top / f)) + 1, 2 if odd else 1): y += np.sin(TAU * f * n * (1 + det) * t + n * .7) / n / np.sqrt(1 + (n / bright) ** 4) * np.exp(-t * (d + n * dn))
    return ends(y)
def mallet(m, s=1.1, v=1., hard=1.): t = tt(s); f = hz(m); return ends((np.sin(TAU * f * t + 1.6 * hard * np.exp(-t * 26) * np.sin(TAU * f * 4 * t)) * np.exp(-t * 5.5) + .22 * np.sin(TAU * f * 3.98 * t) * np.exp(-t * 16)) * v, .001)
def bell(m, s=2.6, v=1.): t = tt(s); f = hz(m); return ends((np.sin(TAU * f * t + 1.1 * np.exp(-t * 3) * np.sin(TAU * f * 3.5 * t)) * np.exp(-t * 2.1) + .3 * np.sin(TAU * f * 2 * t) * np.exp(-t * 3)) * v)
def felt(m, s=3., v=1.): t = tt(s); f = hz(m); return ends(sum(np.sin(TAU * f * n * np.sqrt(1 + .0004 * n * n) * t) * a * np.exp(-t * (1.3 + .9 * n)) for n, a in enumerate([1, .42, .2, .09, .05, .02], 1)) * v + band(noise(s), 200, 900) * np.exp(-t * 60) * .12 * v, .004)
def pad(ms, s, cut=1400, a=.5, r=.8, open_=0.):
    t = tt(s); out = np.zeros((len(t), 2))
    for m in ms:
        for c in (0, 1):
            for det in (-.0032, .0021, .0047):
                f = hz(m) * (1 + det * (1 if c else -1)); ph = rng.uniform(0, TAU)
                for n in range(1, int(min(26, 7000 / f)) + 1): lim = cut * (1 + open_ * t / s * 4); out[:, c] += np.sin(TAU * f * n * t + ph * n) / n / np.sqrt(1 + (n * f / lim) ** 4)
    e = np.minimum(1, t / a) * np.minimum(1, (s - t) / r); return out * (e ** 1.3)[:, None] / len(ms) / 3
def kick(top=165, end=47, s=.42, d=9.): t = tt(s); f = end + (top - end) * np.exp(-t * 38); return ends(np.tanh(1.7 * np.sin(TAU * np.cumsum(f) / R)) * np.exp(-t * d) + band(noise(s), 1500, 9000) * np.exp(-t * 300) * .9, .0006, .04)
def boom(top=120, end=33, s=2., d=2.3, dirt=1.6): t = tt(s); f = end + (top - end) * np.exp(-t * 16); return ends(np.tanh(dirt * np.sin(TAU * np.cumsum(f) / R)) * np.exp(-t * d) + band(noise(s), 60, 700) * np.exp(-t * 11) * .7, .001, .1)
def clap(s=.32): t = tt(s); e = sum(np.where(t >= o, np.exp(-(t - o) * k), 0) for o, k in ((0, 260), (.011, 260), (.022, 21))); return ends(band(noise(s), 850, 7500) * e, .0005)
def hat(d=70., s=.16): return ends(band(noise(s), 7500, 15000) * np.exp(-tt(s) * d), .0005)
def shaker(s=.12): t = tt(s); return ends(band(noise(s), 4200, 11000) * np.sin(np.pi * np.minimum(1, t / s)) ** 2)
def rim(): t = tt(.09); return ends((np.sin(TAU * 1750 * t) + .6 * np.sin(TAU * 2630 * t)) * np.exp(-t * 90) + band(noise(.09), 2500, 9000) * np.exp(-t * 200) * .5, .0004)
def sweep(s, f0, f1, width=.35, peak=.6, curve=1.):                                  # air: noise whose colour moves with the object
    t = tt(s); u = t / s; f = f0 * (f1 / f0) ** (u ** curve); lo = band(noise(s), 0, max(60, width * min(f0, f1) + 120)); q = band(noise(s), 0, max(60, width * min(f0, f1) + 120)); ph = TAU * np.cumsum(f) / R; e = np.where(u < peak, (u / peak) ** 2.2, ((1 - u) / (1 - peak)) ** 1.6); y = (lo * np.cos(ph) + q * np.sin(ph)) * e; return ends(y / (np.abs(y).max() + 1e-9))
def boing(m, s=.55, bend=5., rate=9.): t = tt(s); f = hz(m + bend * np.exp(-t * 7) * np.cos(TAU * rate * t)); return ends(np.sin(TAU * np.cumsum(f) / R + .7 * np.sin(TAU * 2 * np.cumsum(f) / R)) * np.exp(-t * 7), .002)
def glide(m0, m1, s, shape=1.): t = tt(s); f = hz(m0 + (m1 - m0) * (t / s) ** shape); p = TAU * np.cumsum(f) / R; return ends((np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * np.minimum(1, t / .03))
def pop(m, s=.12): t = tt(s); f = hz(m) * (1 + 1.4 * (1 - np.exp(-t * 40))); return ends(np.sin(TAU * np.cumsum(f) / R) * np.exp(-t * 32), .001)
def flap(v=1.): s = .13; t = tt(s); return ends(band(noise(s), 250, 1900) * np.sin(np.pi * t / s) ** 1.5 * v)
K, CL, HH, HO, SH, RM = kick(), clap(), hat(), hat(16, .4), shaker(), rim(); hits = []
def beatkick(b, g=1.): drum.add(K, b, .85 * g); hits.append((b, g))

# ---- a three-cylinder engine: one push every 240 degrees of the crank, brighter when it pulls
def curve(pts): p = np.array(pts, float); return np.interp(np.arange(N) / R, p[:, 0], p[:, 1])
g0 = [q for k in range(6) for q in ((k * 4 / 3, 3900 - 150 * k), (k * 4 / 3 + .80, 1150), (k * 4 / 3 + 1.32, 950))]
rpm = curve(g0 + [(8.4, 1500), (14, 1750), (21.9, 1900), (22.3, 2600), (23.5, 5600), (23.95, 6000), (24.12, 3700), (25.8, 4300), (26.6, 4100), (29.9, 1050), (31, 900), (42, 850)])
load = curve([q for k in range(6) for q in ((k * 4 / 3, .55), (k * 4 / 3 + .35, .30), (k * 4 / 3 + .80, .05), (k * 4 / 3 + 1.32, .05))] + [(8.4, .10), (21.9, .13), (22.3, .75), (23.95, 1.), (24.03, .25), (24.2, .72), (26.4, .55), (27, .20), (29.9, .07), (31.6, .06), (32.5, 0), (42, 0)])
ph = TAU * np.cumsum(rpm / 60) / R + .02 * np.cumsum(band(noise(42), 0, 14)) / 40; e_ = sum(a * np.sin(o * ph + q) / (1 + (o * rpm / 60 / (230 + 1500 * load)) ** 2) for o, a, q in ((.5, .16, 0), (1., .20, 1.), (1.5, 1., 0), (2., .14, 2.), (3., .72, .6), (4.5, .52, 1.4), (6., .36, .2), (7.5, .26, 2.2), (9., .18, .9), (12., .10, .3)))
puff = np.maximum(0, np.sin(1.5 * ph)) ** 3; e_ = np.tanh(1.5 * e_) + band(noise(42), 300, 3200) * puff * (.05 + .35 * load); eng = np.stack([e_, np.roll(e_, int(.0007 * R))], 1) * (load ** .75)[:, None] * .40; eng = np.concatenate([eng, np.zeros((len(fx.x) - N, 2))])
air = curve([(0, 0), (8, .0), (9, .05), (21.9, .07), (24, .8), (26.5, .75), (30, .06), (32, .03), (33, .02), (42, .0)]); w_ = np.stack([band(noise(42), 140, 1500) for _ in (0, 1)], 1); fx.x[:N] += w_ * air[:, None] * .20; sea = curve([(0, 0), (24, 0), (25, .5), (31.4, .6), (32.6, 0), (42, 0)]) * (.6 + .4 * np.sin(TAU * np.arange(N) / R / 5.2)); fx.x[:N] += np.stack([band(noise(42), 350, 2600) for _ in (0, 1)], 1) * sea[:, None] * .055

# ---- 0 to 8 s: six gears. Air as the car slides in, a chirp as it stops, the lever, a stab
ROOT = [38, 38, 34, 34, 36, 41]; CH = [[62, 65, 69, 72, 76], [62, 65, 69, 74, 77], [58, 62, 65, 69, 74], [58, 62, 67, 70, 74], [60, 64, 67, 71, 74], [57, 60, 65, 69, 72]]
def lever(b, v=1.): both(fx, RM, b, .5 * v, .1, .2); both(fx, band(noise(.05), 300, 2600) * np.exp(-tt(.05) * 90), b + .07, .55 * v, -.1, .2)
def low(m, b, s, g=.5): bass.add(tone(hz(m), s, 7, .9, .6, 1500), b, g)
for k in range(6):
    b = 2 * k; lever(b); both(fx, sweep(.95, 380, 3000, .5, .30, .7), b, .55, -.35); fx.add(ends(np.sin(TAU * np.cumsum(1050 + 260 * np.sin(TAU * 31 * tt(.20)) - 900 * tt(.20)) / R) * np.exp(-tt(.20) * 13), .01), b + .98, .035, .25)
    beatkick(b); beatkick(b + 1.25, .7); drum.add(CL, b + 1, .42); low(ROOT[k], b, .78); low(ROOT[k] + (12 if k % 2 else 0), b + 1.25, .42, .42); [drum.add(HH, b + h * .25, .20 if h % 2 else .32, .2) for h in range(8)]
    pads.add(pad(CH[k], 1.33, 1500, .03, .35), b, .55); [both(keys, mallet(m + 12, .7), b + .0 + i * .25, .13, -.4 + .2 * i, .5) for i, m in enumerate(CH[k])]
# ---- 8 to 24 s: the tunnel. Low pulse, one light ring after another, one answer per chapter
for bar, (r, c) in enumerate(((38, CH[0]), (34, CH[2]), (41, CH[5]), (36, CH[4]), (38, CH[1]), (34, CH[3]))):
    b = 12 + 4 * bar; pads.add(pad([m - 12 for m in c[:4]], 2.75, 620 + 130 * bar, .35, .6, .5), b, .8); beatkick(b, .62); beatkick(b + 2.5, .4); drum.add(CL, b + 2, .15 + .02 * bar); drum.add(RM, b + 3.25, .2, .4)
    for h in range(16): low(r + (0 if h % 4 else 0) + (12 if h % 8 == 6 else 0), b + h * .25, .17, .15 - .05 * (h % 2)); drum.add(SH, b + h * .25, .10 + .06 * (h % 4 == 2), -.3)
for f in (4, 78, 136, 200, 262, 320, 374, 430): b = 12 + f / 20; both(keys, bell(74 if f % 4 else 77, 2.2), b, .26, -.3, .6); both(keys, bell(81, 2.), b + .25, .15, .4, .7); both(fx, sweep(.55, 500, 2600, .4, .7), b - .7, .22, .2)
for i in range(34): both(fx, sweep(.22, 700, 260, .4, .4), 12.3 + i * .70, .10, -.5 if i % 2 else .5, .1)
pads.add(pad([50, 57, 62, 69], 2.6, 500, 1.2, .05, 3.), 32.0, .7); both(fx, sweep(2.3, 220, 5200, .5, .96, 1.7), 32.5, .55); [drum.add(CL, 34 + i * .25, .06 + .04 * i) for i in range(8)]
# ---- 24 to 32 s: out by the sea. Everything opens, then the car slows and so does the music
both(fx, boom(170, 36.7, 2.6, 1.6, 1.9), 36, .95, 0, .5)
for bar, (r, c) in enumerate(((38, CH[0]), (34, CH[2]), (36, CH[4]))):
    b = 36 + 4 * bar; q = 1 if bar < 2 else .55; pads.add(pad(c + [c[0] + 12], 2.9, 2600 - 500 * bar, .05, .7), b, .95); [beatkick(b + x, q * v) for x, v in ((0, 1.), (1.5, .7), (2.5, .85))]; [drum.add(CL, b + x, .46 * q) for x in (1, 3)]; [drum.add(HH, b + h * .25, (.18 if h % 2 else .30) * q, .25) for h in range(16 if bar < 2 else 8)]; [low(r + o, b + x, s, .55 * q) for x, s, o in ((0, .9, 0), (1.5, .55, 0), (2.5, .5, 12), (3.25, .4, 7))]
    [both(keys, mallet(c[(3 * i) % 5] + 12, .9), b + i * .5, .20 * q, -.5 + .14 * i, .6) for i in range(8 if bar < 2 else 5)]
both(keys, bell(74, 3), 45.6, .3, -.2, .7); both(keys, bell(81, 3), 45.9, .22, .2, .7); lever(46.6, .7)
# ---- 32 to 42 s: the showroom. Lights hum on, a click, a glide, and home
both(fx, sweep(1.1, 260, 1800, .5, .8), 47, .3); [both(fx, pop(60 + 3 * i, .1), 48.2 + i * .3, .16, -.5 + i * .2, .6) for i in range(6)]
for b, c, s in ((48, CH[2], 2.8), (52, CH[4], 2.8), (56, CH[0], 2.8), (60, [50, 57, 62, 66, 69, 76], 2.4)): pads.add(pad(c, s, 1500, .25, 1.1), b, .85); low({48: 34, 52: 36, 56: 38, 60: 38}[b], b, 2.2, .45)
[both(keys, felt(m + 12, 2.4), 49 + i * .75, .20, -.4 + .1 * i, .5) for i, m in enumerate((65, 69, 74, 72, 67, 71, 74, 76))]; [(beatkick(b, .5), drum.add(SH, b + .5, .16, .3)) for b in range(50, 60)]
both(fx, pop(79, .09), 55, .75, .3, .3); both(fx, RM, 55, .4, .3, .2); both(fx, sweep(1.35, 240, 2200, .5, .5), 55.4, .42); [both(fx, pop(84 + i % 3, .06), 57.8 + i * .15, .13, .5, .3) for i in range(9)]
both(fx, boom(150, 36.7, 1.9, 2.2, 1.6), 60, .6, 0, .5); [both(keys, bell(m, 2.6), 60 + i * .12, .24, -.3 + i * .2, .7) for i, m in enumerate((74, 78, 81, 88))]

# ---- one room, the kick makes space, and a level that suits a phone and a cinema
duck = np.ones(len(bass.x))
for b, g in hits: i = int(b * SPB * R); n = int(.3 * R); e = 1 - .62 * g * np.exp(-tt(.3) * 11); duck[i:i + n] = np.minimum(duck[i:i + n], e[:len(duck[i:i + n])])
t = tt(2.6); ir = np.stack([band(noise(2.6), 220, 6500) for _ in (0, 1)], 1) * (np.exp(-t * 3.1) * np.minimum(1, t / .012))[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); n = 1 << 22; wet = np.fft.irfft(np.fft.rfft(room.x, n, axis=0) * np.fft.rfft(ir, n, axis=0), n, axis=0)[:len(room.x)]
mix = drum.x * 1. + bass.x * duck[:, None] * .62 + keys.x * (.35 + .65 * duck)[:, None] * 1.05 + pads.x * (.25 + .75 * duck)[:, None] * .5 + fx.x * .82 + wet * .62 + eng
for name, bus in (('drums', drum.x), ('bass', bass.x), ('keys', keys.x), ('pads', pads.x * .5), ('effects', fx.x), ('room', wet * .62), ('engine', eng)): print(f'{name:8s} rms {20 * np.log10(np.sqrt((bus[:N] ** 2).mean()) + 1e-9):6.1f} dB  peak {20 * np.log10(np.abs(bus[:N]).max()):5.1f}')
mix = band(mix, 26)[:N]; mix = mix + .75 * band(mix, 2600, k=1)                                       # a little daylight on top
fade = np.ones(N); f = int(1.1 * R); fade[-f:] = np.cos(np.linspace(0, np.pi / 2, f)) ** 1.3; mix *= fade[:, None]
def limit(x, ceil=.84, look=.004, rel=.09):
    p = np.abs(x).max(1); w = int(look * R); need = np.minimum(1, ceil / np.maximum(p, 1e-9)); L = np.full(len(need) + 2 * w, 1.); L[w:-w] = need; g = np.lib.stride_tricks.sliding_window_view(L, 2 * w + 1).min(1); out = np.empty_like(g); c = 1.; k = np.exp(-1 / (rel * R)); gl = g.tolist(); o = [0.] * len(gl)
    for i, v in enumerate(gl): c = v if v < c else 1 - (1 - c) * k if 1 - (1 - c) * k < v else v; o[i] = c
    s = np.convolve(np.array(o), np.ones(w) / w, 'same'); return np.clip(x * s[:, None], -ceil, ceil)
gain = float(sys.argv[2]) if len(sys.argv) > 2 else 1.; y = limit(np.tanh(mix * gain * .8) / .8)
with wave.open(OUT, 'wb') as f: f.setnchannels(2); f.setsampwidth(3); f.setframerate(R); q = np.clip(np.round(y * 8388607), -8388608, 8388607).astype('<i4'); f.writeframes(q.view(np.uint8).reshape(-1, 4)[:, :3].tobytes())
print('peak', round(20 * np.log10(np.abs(y).max()), 2))
