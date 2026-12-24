// One download for each file, however many ask for it, and up to three tries. (Two requests for the same address at the same time can end badly in Chrome: when one is dropped, the other one fails with it.)
const going = new Map(), sleep = (ms) => new Promise((r) => setTimeout(r, ms))
async function once(url, tell, again, priority) {
  const stop = new AbortController(); let t; const alive = () => { clearTimeout(t); t = setTimeout(() => stop.abort(new Error('nothing arrived for 20 seconds')), 20000) }; alive()
  try {
    const r = await fetch(url, { signal: stop.signal, cache: again ? 'reload' : 'default', ...(priority ? { priority } : {}) }); if (!r.ok) throw Object.assign(new Error('answer ' + r.status), { final: r.status < 500 && r.status !== 429 })
    const all = r.headers.get('content-encoding') ? 0 : +r.headers.get('content-length'), parts = [], from = r.body.getReader(); let n = 0
    for (;;) { const { done, value } = await from.read(); if (done) break; alive(); parts.push(value); n += value.length; tell(all ? Math.min(1, n / all) : .5) }
    if (all && n < all) throw new Error('only a part arrived'); return new Blob(parts, { type: r.headers.get('content-type') ?? '' })
  } finally { clearTimeout(t) }
}
export function grab(url, { onProgress, priority, keep } = {}) { // keep: fetched early, stays here until somebody really needs it
  url = new URL(url, document.baseURI).href; let q = going.get(url)
  if (!q) { going.set(url, q = { ears: new Set(), at: 0 }); const tell = (v) => { q.at = v; for (const f of q.ears) f(v) }, off = () => { if (going.get(url) === q) going.delete(url) }
    q.file = (async () => { let why; for (const ms of [0, 700, 2500]) { if (ms) await sleep(ms); try { return await once(url, tell, ms > 0, priority) } catch (e) { why = e; if (e.final) break } } off(); throw Object.assign(new Error(`${new URL(url).pathname} did not arrive: ${why?.message}`), { name: 'Missing' }) })(); q.off = off }
  if (onProgress) { q.ears.add(onProgress); if (q.at) onProgress(q.at) } if (!keep) q.file.then(q.off, () => {}); return q.file
}
export const facts = async (url) => JSON.parse(await (await grab(url)).text())
export async function through(loader, url, onProgress) { const at = URL.createObjectURL(await grab(url, { onProgress })); try { return await loader.loadAsync(at) } finally { URL.revokeObjectURL(at) } } // any three.js loader, fed from here
