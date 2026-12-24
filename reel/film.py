"""The film for the live page: every picture, packed as H.264 for the visitor's video chip. frames/<set>/*.png -> page/film/<version>/
Two sizes: "lo" (tiny, whole film in seconds) and "hd". A key picture every 8, no pictures that depend on later ones, cut into parts of 16 (hd) and 40 (lo)."""
import os, re, json, subprocess, base64, hashlib, shutil; from concurrent.futures import ThreadPoolExecutor
H = os.path.dirname(os.path.abspath(__file__)); SETS = (('hero', 240), ('tunnel', 480), ('road', 240), ('show', 300)); GOP = 8; TMP = os.environ.get('TMPDIR', '/tmp') + '/film'; os.makedirs(TMP, exist_ok=True)
KIND = {'hd': (1600, 900, 26, 16, 'lanczos'), 'lo': (640, 360, 29, 40, 'area')}
def enc(a):
    k, s = a; w, h, crf, _, fl = KIND[k]; o = f'{TMP}/{k}-{s}.h264'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{H}/frames/{s}/%04d.png', '-vf', f'scale={w}:{h}:flags={fl}:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-profile:v', 'high', '-level', '4.0' if w > 1280 else '3.1', '-bf', '0', '-refs', '2', '-g', str(GOP), '-keyint_min', str(GOP), '-sc_threshold', '0', '-crf', str(crf), '-aq-mode', '3', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'iec61966-2-1', '-color_range', 'tv', '-threads', '3', o], check=True); return o
def units(b):
    """splits the stream into pictures: a list of (key?, [parts]) plus the two setup records"""
    p = [m.start() for m in re.finditer(b'\0\0\1', b)] + [len(b)]; sps = pps = None; out = []
    for i in range(len(p) - 1):
        n = b[p[i] + 3:p[i + 1]].rstrip(b'\0'); t = n[0] & 31
        if t == 7: sps = n
        elif t == 8: pps = n
        elif t in (1, 5):
            if n[1] & 128: out.append((t == 5, [n]))      # the first piece of a new picture
            else: out[-1][1].append(n)
    return sps, pps, out
with ThreadPoolExecutor(4) as ex: files = dict(zip([(k, s) for k in KIND for s, _ in SETS], ex.map(enc, [(k, s) for k in KIND for s, _ in SETS])))
index, blobs, tag = {'n': 1260, 'gop': GOP}, {}, hashlib.sha1()
for k, (w, h, _, seg, _) in KIND.items():
    pics, head = [], None
    for s, n in SETS:
        sps, pps, u = units(open(files[k, s], 'rb').read()); assert len(u) == n, (k, s, len(u)); assert head in (None, (sps, pps)), 'setup differs'; head = (sps, pps)
        for i, (key, _) in enumerate(u): assert key == (i % GOP == 0), (k, s, i)
        pics += [b''.join(len(x).to_bytes(4, 'big') + x for x in v) for _, v in u]
    sps, pps = head; desc = bytes([1, sps[1], sps[2], sps[3], 255, 225]) + len(sps).to_bytes(2, 'big') + sps + bytes([1]) + len(pps).to_bytes(2, 'big') + pps + (bytes([253, 248, 248, 0]) if sps[1] in (100, 110, 122) else b'')
    index[k] = {'w': w, 'h': h, 'seg': seg, 'codec': 'avc1.' + sps[1:4].hex(), 'desc': base64.b64encode(desc).decode(), 'size': [len(x) for x in pics]}
    for j in range(0, len(pics), seg): blobs[f'{k}{j // seg:02d}.bin'] = b''.join(pics[j:j + seg]); tag.update(blobs[f'{k}{j // seg:02d}.bin'])
    print(k, round(sum(map(len, pics)) / 1e6, 2), 'MB,', round(sum(map(len, pics)) / len(pics) / 1e3, 1), 'KB a picture,', index[k]['codec'])
index['v'] = tag.hexdigest()[:8]; shutil.rmtree(H + '/page/film', ignore_errors=True); os.makedirs(f"{H}/page/film/{index['v']}")
for n, b in blobs.items(): open(f"{H}/page/film/{index['v']}/{n}", 'wb').write(b)
json.dump(index, open(H + '/page/film/index.json', 'w'), separators=(',', ':')); print(len(blobs), 'parts, version', index['v'])
