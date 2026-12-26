"""Looks at the finished reel the way a phone plays it: number and pace of pictures, stops, cuts on the beat, sound level.   python qa.py FILE.mp4"""
import sys, subprocess, json, numpy as np
f = sys.argv[1]; run = lambda *a: subprocess.run(a, capture_output=True)
j = json.loads(run('ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f).stdout); v, a = [next(s for s in j['streams'] if s['codec_type'] == k) for k in ('video', 'audio')]
print(f.split('/')[-1], f"{int(j['format']['size']) / 1e6:.1f} MB", v['width'], 'x', v['height'], v['r_frame_rate'], v['nb_frames'], 'pictures', f"video {float(v['duration']):.3f} s, sound {float(a['duration']):.3f} s", v['pix_fmt'], v.get('color_space'), a['sample_rate'])
pts = np.array([float(x) for x in run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time', '-of', 'csv=p=0', f).stdout.decode().replace(',', '').split()]); d = np.diff(np.sort(pts)); print('time between pictures: %.2f to %.2f ms' % (d.min() * 1e3, d.max() * 1e3))
W, H = 135, 240; x = np.frombuffer(run('ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H}:flags=area,format=gray', '-f', 'rawvideo', '-').stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
m = np.abs(np.diff(x, axis=0)); top = np.sort(m.reshape(len(m), -1), 1)[:, -60:].mean(1)                                        # how much the 60 busiest places change from picture to picture
still = top < 1.2; runs, n = [], 0
for i, s in enumerate(list(still) + [False]):
    if s: n += 1
    elif n: runs.append((i - n, n)); n = 0
print('longest rests (picture, length):', sorted(runs, key=lambda r: -r[1])[:6], '| pictures that change:', int((~still).sum()), 'of', len(m))
odd = [i + 1 for i in range(1, len(top) - 1) if top[i] < .25 * min(top[i - 1], top[i + 1]) and min(top[i - 1], top[i + 1]) > 6]; print('single stuck pictures inside a movement:', odd or 'none')
print(' '.join(l.strip() for l in run('ffmpeg', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-vn', '-f', 'null', '-').stderr.decode().split('Summary')[1].splitlines() if 'I:' in l or 'Peak:' in l))
