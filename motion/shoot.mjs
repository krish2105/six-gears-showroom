// node shoot.mjs sheet <out.png> <columns> <scale> beat beat …     a contact sheet
// node shoot.mjs film <out.mp4> <k> <sub> <from> <to>              frames from..to, k times 1080 x 1920
import { createServer } from 'node:http'; import { readFile, writeFile, mkdtemp, readdir } from 'node:fs/promises'; import { extname, join, resolve, sep, dirname, basename } from 'node:path'; import { spawn, execFileSync } from 'node:child_process'; import { tmpdir } from 'node:os'
import { createRequire } from 'node:module'
const root = import.meta.dirname, need = createRequire(import.meta.url), { chromium } = need('playwright-core'), three = root, [mode, out, ...a] = process.argv.slice(2), T = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.jpg': 'image/jpeg', '.json': 'application/json' }, wait = new Map(), tall = true, fps = 30; let ff, next = 0
// DRAFT=folder: a car picture that is not rendered yet is replaced by the nearest one there is, here or in that folder
const near = async (u) => { const n = parseInt(basename(u)); let best = null; for (const d of [join(root, dirname(u)), join(process.env.DRAFT, basename(dirname(u)))]) for (const x of await readdir(d).catch(() => [])) { const e = Math.abs(parseInt(x) - n); if (!best || e < best[0]) best = [e, join(d, x)] } return best && readFile(best[1]) }
const srv = createServer(async (q, r) => {
  if (q.method === 'POST') { const parts = []; for await (const c of q) parts.push(c); const n = +new URL(q.url, 'http://x').search.slice(1); wait.set(n, [Buffer.concat(parts), r]); while (wait.has(next)) { const [b, res] = wait.get(next); wait.delete(next++); if (!ff.stdin.write(b)) res.hold = new Promise((k) => ff.stdin.once('drain', k)); Promise.resolve(res.hold).then(() => res.end('ok')) } return }
  const u = decodeURIComponent(new URL(q.url, 'http://x').pathname), f = u.startsWith('/none/') ? join(three, u.slice(7)) : join(root, u); if (!f.startsWith(root + sep) && !f.startsWith(three + sep)) { r.statusCode = 403; return r.end() }
  try { r.setHeader('content-type', T[extname(f)] ?? 'application/octet-stream'); r.end(await readFile(f)) } catch { const g = process.env.DRAFT && u.startsWith('/frames/') ? await near(u) : null; if (g) return r.end(g); r.statusCode = 404; r.end() }
}).listen(0, '127.0.0.1'); await new Promise((k) => srv.once('listening', k))
const b = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] }); let code = 0
try {
  const p = await b.newPage({ viewport: { width: 1280, height: 720 } }); p.on('pageerror', (e) => { console.error('PAGE', e.message, e.stack?.split('\n')[1]); }); p.on('console', (m) => ['error', 'warning'].includes(m.type()) && console.error(m.text().slice(0, 300))); const k = mode === 'film' ? a[0] : 1
  await p.goto(`http://127.0.0.1:${srv.address().port}/film.html?k=${k}&fps=${fps}`); await p.waitForFunction(() => window.ready, null, { timeout: 20000 })
  if (mode === 'sheet') {
    const [cols, s, ...beats] = a, dir = await mkdtemp(join(tmpdir(), 'sheet-')); let i = 0; for (const x of beats) await writeFile(join(dir, String(i++).padStart(4, '0') + '.png'), Buffer.from(await p.evaluate(([f, s]) => window.still(f, 4, s), [Math.round(+x * fps / 2), +s]), 'base64'))
    execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', join(dir, '%04d.png'), '-vf', `tile=${cols}x${Math.ceil(beats.length / cols)}:padding=6:color=white`, '-frames:v', '1', out])
  } else {
    const [k, sub, from, to] = a.map(Number), t0 = Date.now()
    ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', `${(tall ? 1080 : 1920) * k}x${(tall ? 1920 : 1080) * k}`, '-r', String(fps), '-i', '-', '-vf', 'vflip,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', process.env.PRESET ?? 'fast', '-crf', process.env.CRF ?? '12', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] })
    next = from; await p.evaluate(([a, b, s]) => window.film(a, b, s), [from, to, sub]); ff.stdin.end(); code = await new Promise((r) => ff.once('close', r)); console.log(out.split('/').pop(), to - from, 'frames', ((Date.now() - t0) / 1000).toFixed(0), 's')
  }
} catch (e) { console.error(String(e).slice(0, 600)); code = 1 }
await b.close(); srv.close(); process.exit(code)
