"""Small pictures for the live page: frames/<set>/*.png -> page/fs, for old browsers that cannot unpack the video (film.py). Every fourth one; every second one in the opening, which plays by itself."""
import os; from multiprocessing import Pool; from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); SETS = ('hero', 'tunnel', 'road', 'show')
def one(a):
    s, n = a; im = Image.open(f'{H}/frames/{s}/{n}').convert('RGB'); b = []
    for d, w, q in (('fs', 768, 50),): o = f'{H}/page/{d}/{s}/{n[:-4]}.webp'; im.resize((w, w * 9 // 16), Image.LANCZOS).save(o, quality=q, method=6); b.append(os.path.getsize(o))
    return b
if __name__ == '__main__':
    todo = []; [os.makedirs(f'{H}/page/{d}/{s}', exist_ok=True) for d in ('fs',) for s in SETS]
    for s in SETS:
        for n in sorted(os.listdir(f'{H}/frames/{s}')) if os.path.isdir(f'{H}/frames/{s}') else []:
            if not n.endswith('.png') or int(n[:4]) % (2 if s == 'hero' and int(n[:4]) < 40 else 4): continue
            o = f'{H}/page/fs/{s}/{n[:-4]}.webp'
            if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f'{H}/frames/{s}/{n}'): todo.append((s, n))
    with Pool(5) as p: b = p.map(one, todo, 6)
    print(len(b), 'pictures,', 'KB each:', [round(sum(v[i] for v in b) / max(1, len(b)) / 1e3) for i in (0,)])
