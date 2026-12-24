"""A horn you can hold down, from the CC0 recording "Car Horn" on Wikimedia Commons (two short presses).
The attack and the end are the recording itself; the middle is the recording's own steady part, laid end to end where the waves line up.
python horn.py      -> reel/page/world/horn.wav  (and prints where the held part starts and ends)"""
import numpy as np, subprocess, wave, os, json
H = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(H, '..', 'renders', 'sounds', 'wikimedia-Car_Horn.wav'); r = 32000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(r), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).astype(float); F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / r); F *= np.clip((f - 120) / 120, 0, 1); x = np.fft.irfft(F, len(x)); rng = np.random.default_rng(4); at = lambda s: int(s * r)
att, mid, end = x[at(1.905):at(1.985)], x[at(1.965):at(2.105)], x[at(2.085):at(2.60)]; n, h = at(.050), at(.025); win = np.hanning(2 * h + 1)[:2 * h]; out = np.concatenate([att, np.zeros(at(2.4))]); pos = len(att)
def best(tail, S, lo=0, hi=None):
    """Where in S the wave continues `tail` most closely."""
    k = np.arange(lo, (hi or len(S)) - len(tail)); c = np.array([S[i:i + len(tail)] @ tail / (np.linalg.norm(S[i:i + len(tail)]) + 1e-9) for i in k]); top = np.argsort(c)[-6:]; return int(k[top[rng.integers(len(top))]])
ov = at(.018); ramp = .5 - .5 * np.cos(np.pi * np.arange(ov) / ov)
def join(a, b): a = a.copy(); a[-ov:] = a[-ov:] * (1 - ramp) + b[:ov] * ramp; return np.concatenate([a, b[ov:]])
y = att
while len(y) < at(1.75): k = best(y[-ov:], mid, 0, len(mid) - at(.055)); L = min(len(mid) - k, at(.060 + .05 * rng.random())); y = join(y, mid[k:k + L])
g = np.array([np.sqrt((y[max(0, i - at(.03)):i + at(.03)] ** 2).mean()) for i in range(0, len(y), 64)]); lev = np.median(g[len(g) // 4:]); gain = np.interp(np.arange(len(y)), np.arange(len(g)) * 64, np.where(np.arange(len(g)) * 64 < at(.09), 1., lev / np.maximum(g, lev * .4))); y = y * gain
a = at(.35); b = at(1.2) + best(y[a - ov:a], y[at(1.2):at(1.7)]) + ov; y[b - ov:b] = y[b - ov:b] * (1 - ramp) + y[a - ov:a] * ramp; body = y[:b]; e0 = best(y[a:a + ov], end, 0, at(.05)); tail = end[e0:] * np.concatenate([np.ones(len(end) - e0 - at(.2)), np.linspace(1, 0, at(.2)) ** 2])
z = np.concatenate([body, np.zeros(at(.02)), tail]); z = z / np.abs(z).max() * .92; p = os.path.join(H, '..', 'reel', 'page', 'world', 'horn.wav')
with wave.open(p, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(r); w.writeframes((z * 32767).astype('<i2').tobytes())
mark = dict(from_=round(a / r, 5), to=round(b / r, 5), tail=round((b + at(.02)) / r, 5), end=round(len(z) / r, 5)); print(mark, os.path.getsize(p) // 1000, 'kB'); json.dump(mark, open(os.path.join(H, 'build', 'horn.json'), 'w'))
if __name__ == '__main__':
    seg = z[a:b]; hold = np.tile(seg, 3)[:at(2.0)]; e = [np.sqrt((hold[i:i + 640] ** 2).mean()) for i in range(0, len(hold) - 640, 640)]; print('held level varies by', round(20 * np.log10(max(e) / min(e)), 1), 'dB'); j = np.concatenate([seg[-400:], seg[:400]]); print('step at the loop', round(float(abs(j[400] - j[399])), 3), 'usual step', round(float(np.abs(np.diff(j)).mean()), 3))
