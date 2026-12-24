// One download for each file, however many ask for it, and up to three tries. (Two requests for the same address at the same time can end badly in Chrome: when one is dropped, the other one fails with it.)
export const MODEL = '?v=6'                                                                    // new shape of the model files: raise this number, so nobody mixes them with an older copy a browser kept
const SIZES = FILE_SIZES; export const sizeOf = (url) => SIZES[new URL(url, document.baseURI).pathname.split('/').slice(-2).join('/')] ?? 0 // the host sends files packed and does not say how big they are: without this the count stood at 50% until the very end
let open = 0; globalThis.carBusy = () => open > 0 // the film's own pictures wait while something for the car is on its way
const stays = (url) => url.includes('/world/')                                                  // the files of the roads stay in memory: going back to a road, or on to its neighbour, asks the network for nothing
const going = new Map(), sleep = (ms) => new Promise((r) => setTimeout(r, ms))
async function once(url, tell, again, priority, q) {
  const stop = new AbortController(); q.cut = () => stop.abort(new Error('not needed any more')); let t; const alive = () => { clearTimeout(t); t = setTimeout(() => stop.abort(new Error('nothing arrived for 20 seconds')), 20000) }; alive()
  try {
    const r = await fetch(url, { signal: stop.signal, cache: again ? 'reload' : 'default', ...(priority ? { priority } : {}) }); if (!r.ok) throw Object.assign(new Error('answer ' + r.status), { final: r.status < 500 && r.status !== 429 })
    const all = r.headers.get('content-encoding') ? 0 : +r.headers.get('content-length'), full = all || sizeOf(url), parts = [], from = r.body.getReader(); let n = 0
    for (;;) { const { done, value } = await from.read(); if (done) break; alive(); parts.push(value); n += value.length; tell(full ? Math.min(.99, n / full) : .5) }
    if (all && n < all) throw new Error('only a part arrived'); return new Blob(parts, { type: r.headers.get('content-type') ?? '' })
  } finally { clearTimeout(t) }
}
export function grab(url, { onProgress, priority, keep, signal } = {}) { // keep: fetched early, stays here until somebody really needs it
  url = new URL(url, document.baseURI).href; let q = going.get(url)
  if (!q) { going.set(url, q = { ears: new Set(), at: 0, users: 0 }); const tell = (v) => { q.at = v; for (const f of q.ears) f(v) }, off = () => { if (going.get(url) === q) going.delete(url) }
    q.file = (async () => { let why; if (!keep) open++; try { for (const ms of [0, 700, 2500]) { if (ms) await sleep(ms); if (q.dead) break; try { const b = await once(url, tell, ms > 0, priority, q); q.done = stays(url); return b } catch (e) { why = e; if (e.final) break } } } finally { if (!keep) open-- } off(); throw Object.assign(new Error(`${new URL(url).pathname} did not arrive: ${why?.message}`), { name: 'Missing' }) })(); q.off = off }
  if (onProgress) { q.ears.add(onProgress); if (q.at) onProgress(q.at) } if (!keep && !stays(url)) q.file.then(q.off, () => {}); q.users++; if (!signal) return q.file
  return new Promise((ok, no) => { q.file.then(ok, no); const drop = () => { no(signal.reason); if (!--q.users && !q.done) { q.dead = true; q.off(); q.cut?.() } }; if (signal.aborted) drop(); else signal.addEventListener('abort', drop, { once: true }) }) // called off: the download stops too, unless somebody else wants it
}
export const facts = async (url, opt) => JSON.parse(await (await grab(url, opt)).text())
export async function through(loader, url, onProgress, signal, priority) { const at = URL.createObjectURL(await grab(url, { onProgress, signal, priority })); try { return await loader.loadAsync(at) } finally { URL.revokeObjectURL(at) } } // any three.js loader, fed from here
// what has to be here before the car can be shown: the light car (a third of the size; computers change to the fine one afterwards), its shadow and the first place. All asked for together, and counted as one
export function early({ base = '', onProgress, priority, whole } = {}) {
  const L = [`models/car${whole ? '' : '-lite'}.glb${MODEL}`, 'models/car.json' + MODEL, 'models/shadow.webp', 'hdri/track-e.hdr?v=1', 'hdri/track.webp?v=2', 'world/tar.webp?v=2'].map((f) => base + f), size = L.map((u) => sizeOf(u) || 9000), got = L.map(() => 0), all = size.reduce((a, b) => a + b); let last = 0
  return Promise.all(L.map((u, i) => grab(u, { keep: true, priority, onProgress: (v) => { got[i] = v * size[i]; const p = got.reduce((a, b) => a + b) / all; if (p > last) onProgress?.(last = p) } })))
}
