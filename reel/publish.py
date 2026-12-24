"""Copies only what visitors need into site/, checks it for private details, and adds the hosting settings."""
import os, re, shutil, json, getpass; ME = re.escape(getpass.getuser()[:7].encode()) # the name on this computer
H = os.path.dirname(os.path.abspath(__file__)); P, O = H + '/page', H + '/site'
keep = os.path.join(O, '.vercel'); old = None
if os.path.isdir(keep): old = H + '/.vercel-link'; shutil.rmtree(old, ignore_errors=True); shutil.move(keep, old)
shutil.rmtree(O, ignore_errors=True); shutil.copytree(P, O, ignore=shutil.ignore_patterns('serve.mjs', '.*', '*-raw*'))
if old: shutil.move(old, keep)
tel = re.sub(r'\D', '', open(H + '/contact.txt').read()) if os.path.exists(H + '/contact.txt') else ''; page = open(O + '/index.html', encoding='utf-8').read(); assert page.count('<!-- call -->') == 1 # the maker's number, only on the website and written backwards
open(O + '/index.html', 'w', encoding='utf-8').write(page.replace('<!-- call -->', f'<button class="write" id="call" data-n="{tel[::-1]}">Call me</button>' if tel else ''))
immut = [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]; day = [{'key': 'Cache-Control', 'value': 'public, max-age=86400, stale-while-revalidate=604800'}]
json.dump({'rewrites': [{'source': '/ar/:face(old|new)-:paint([0-9a-f]{1,6}).:kind(usdz|gltf)', 'destination': '/api/ar?face=:face&paint=:paint&kind=:kind'}], 'functions': {'api/ar.mjs': {'includeFiles': 'api/_car/**'}}, 'headers': [{'source': '/fs/(.*)', 'headers': day}, {'source': '/film/([0-9a-f]+)/(.*)', 'headers': immut}, {'source': '/(hdri|fonts)/(.*)', 'headers': immut}, {'source': '/models/(.*)', 'headers': day}, {'source': '/world/(.*)', 'headers': day}, {'source': '/ar/(.*).bin', 'headers': day}, {'source': '/models/(.*).glb', 'headers': [{'key': 'Content-Type', 'value': 'model/gltf-binary'}]}, {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}, open(O + '/vercel.json', 'w'), indent=1)
open(O + '/.vercelignore', 'w').write('.env*\n.gitignore\n.vercel\n')
if any(f.startswith('.env') for f in os.listdir(O)): raise SystemExit('a private .env file is in the site folder')
# every release has its own number behind the names of its scripts, so a visitor who comes while a new one goes online never gets half of each
import hashlib, glob
code = sorted(f for f in glob.glob(O + '/*.js') + glob.glob(O + '/studio/*.js') + [O + '/style.css', O + '/index.html']); mark = hashlib.sha256(b''.join(open(f, 'rb').read() for f in code)).hexdigest()[:8]
for f in code:
    t = open(f, encoding='utf-8').read(); t = re.sub(r"""((?:from ?|import\(?|src=|href=)(["'`]))((?:\./)?(?:studio/)?[\w.-]+\.(?:js|css))\2""", lambda m: f'{m[1]}{m[3]}?r={mark}{m[2]}', t); t = re.sub(r"""(['"])(\./studio/[\w.-]+\.js)\1""", lambda m: f'{m[1]}{m[2]}?r={mark}{m[1]}', t); open(f, 'w', encoding='utf-8').write(t)
bad, size, n = [], 0, 0
for d, _, F in os.walk(O):
    if '.vercel' in d: continue
    for f in F:
        p = os.path.join(d, f); b = open(p, 'rb').read(); size += len(b); n += 1
        for k in (rb'/Users/', rb'/private/', ME, rb'[\w.+-]+@[\w-]+\.(com|in|org|net)', rb'(?i)api[_-]?key', rb'(?i)secret', rb'BEGIN [A-Z ]*KEY', rb'localhost'):
            m = re.search(k, b) if not f.endswith(('.webp', '.woff2', '.hdr', '.glb', '.bin')) else re.search(k, b) if k in (rb'/Users/', ME) else None
            if m: bad.append((os.path.relpath(p, O), b[max(0, m.start() - 30):m.end() + 30]))
print(n, 'files', round(size / 1e6, 1), 'MB'); print('private details:', bad or 'none')
