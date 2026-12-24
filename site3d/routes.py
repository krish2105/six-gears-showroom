"""routes.py MAPS     the real bends of the real roads: finds the way from one point to another on OpenStreetMap data (one JSON per place in MAPS)
and writes how hard the road bends every 20 metres to drive/routes.js. Map data (c) OpenStreetMap contributors, ODbL."""
import sys, os, json, math, heapq, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); MAPS = sys.argv[1]; STEP = 20.
WAYS = {  # from, to (north, east), hardest bend kept (1 / twice the radius)
    'jln': ((26.8420, 75.8005), (26.9100, 75.8185), .003), 'pinkcity': ((26.9170, 75.8235), (26.9330, 75.8290), .0016), 'amer': ((26.9900, 75.8560), (26.9340, 75.8330), .0040), 'nahargarh': ((26.9600, 75.8480), (26.9400, 75.8140), .0052),
    'statue': ((26.9135, 75.8010), (26.9040, 75.8060), .0050), 'marine': ((18.9270, 72.8215), (18.9560, 72.8130), .0030), 'kartavya': ((28.6143, 77.2030), (28.6129, 77.2290), .0015), 'ladakh': ((34.16, 77.25), (34.22, 77.40), .0050), 'rann': ((23.72, 69.95), (23.98, 70.35), .0020)}
out = {}
for name, (a, b, most) in WAYS.items():
    d = json.load(open(f'{MAPS}/{name}.json')); W = [e for e in d['elements'] if 'geometry' in e and e['tags'].get('highway')]; la = math.cos(math.radians(a[0])); xy = lambda q: (q['lon'] * 111320 * la, q['lat'] * 110540); key = lambda q: (round(q['lat'], 6), round(q['lon'], 6)); G, at = {}, {}
    for w in W:
        g = w['geometry']; one = w['tags'].get('oneway') == 'yes'
        for p, q in zip(g, g[1:]): i, j = key(p), key(q); at[i], at[j] = xy(p), xy(q); l = math.dist(at[i], at[j]); G.setdefault(i, []).append((l, j)); G.setdefault(j, []).append((l * (6 if one else 1), i))   # against the traffic only if nothing else is there
    tips = [(key(w['geometry'][i]), w['id']) for w in W for i in (0, -1)]
    for i, (p, _) in enumerate(tips): # small gaps, where a piece carries another name (a flyover, a crossing)
        for q, _ in tips[:i]:
            l = math.dist(at[p], at[q])
            if 0 < l < 420 and (name == 'jln' or l < 90): G[p].append((l * 4, q)); G[q].append((l * 4, p))
    ends = lambda t: min(at, key=lambda k: math.dist(at[k], (t[1] * 111320 * la, t[0] * 110540)))
    # the largest connected piece near both ends
    seen, comp = {}, 0
    for s in G:
        if s in seen: continue
        st = [s]; seen[s] = comp
        while st:
            u = st.pop()
            for _, v in G[u]:
                if v not in seen: seen[v] = comp; st.append(v)
        comp += 1
    near = lambda t, c: min((math.dist(at[k], (t[1] * 111320 * la, t[0] * 110540)), k) for k in at if seen[k] == c)
    c = min(range(comp), key=lambda c: near(a, c)[0] + near(b, c)[0]) if comp < 400 else seen[ends(a)]; A, B = near(a, c)[1], near(b, c)[1]; D, prev, h = {A: 0}, {}, [(0, A)]
    while h:
        l, u = heapq.heappop(h)
        if u == B: break
        if l > D[u]: continue
        for w_, v in G[u]:
            if l + w_ < D.get(v, 1e12): D[v] = l + w_; prev[v] = u; heapq.heappush(h, (l + w_, v))
    path = [B]
    while path[-1] != A: path.append(prev[path[-1]])
    P = np.array([at[k] for k in path[::-1]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; keep = np.r_[True, np.diff(s) > .05]; P, s = P[keep], s[keep]; n = int(s[-1] / 5); t = np.linspace(0, s[-1], n + 1); Q = np.stack([np.interp(t, s, P[:, i]) for i in (0, 1)], 1); k = np.hanning(15); k /= k.sum(); pad = lambda v: np.r_[2 * v[0] - v[7:0:-1], v, 2 * v[-1] - v[-2:-9:-1]]; Q = np.stack([np.convolve(pad(Q[:, i]), k, 'valid') for i in (0, 1)], 1)
    head = np.unwrap(np.arctan2(*np.diff(Q, axis=0).T[::-1])); bend = np.gradient(head, s[-1] / n) / 2                       # to the left is positive
    v = np.interp(np.arange(0, s[-1] - 2, STEP), t[1:], bend); v = most * np.tanh(v / most); f = np.clip(np.minimum(np.arange(len(v)), np.arange(len(v))[::-1]) / 4, 0, 1); v *= f   # starts and ends straight, so it can begin again
    v = v[:700]
    out[name] = [int(round(q * 1e5)) for q in v]; print(name, f'{s[-1] / 1000:.1f} km', len(v), 'steps, hardest %.4f' % np.abs(v).max(), 'mean %.4f' % np.abs(v).mean(), 'ends off by', [round(near(q, c)[0]) for q in (a, b)], 'm')
open(os.path.join(H, 'drive', 'routes.js'), 'w').write('// How the real roads bend, every 20 metres, in 1/100000 per metre, left is positive. Made by routes.py from map data (c) OpenStreetMap contributors (ODbL)\nexport const ROUTES = {\n' + ',\n'.join(f'  {k}: [{",".join(map(str, v))}]' for k, v in out.items()) + '\n}\n')
