// The car's pictures. A scene asks with pic(folder, number); what is not there yet is fetched before the frame is drawn for real.
const have = new Map(), want = new Set(), ROOM = 44
const url = (k) => { const [d, i] = k.split('/'); return d === 'page' ? `/frames/${i.replace('-', '/')}.jpg` : `/frames/clean/${d}/${i}.png` }
export function pic(dir, i) { const k = dir + '/' + String(Math.max(0, Math.floor(i + 1e-6))).padStart(4, '0'), p = have.get(k); if (p) { have.delete(k); have.set(k, p); return p } want.add(k); return null }
export function shot(dir, i) { const k = `page/${dir}-${String(Math.max(0, Math.floor(i + 1e-6))).padStart(4, '0')}`, p = have.get(k); if (p) { have.delete(k); have.set(k, p); return p } want.add(k); return null }
export async function need(dry) {
  want.clear(); dry(); if (!want.size) return
  await Promise.all([...want].map(async (k) => { const r = await fetch(url(k)); if (!r.ok) throw Error('no picture ' + k); have.set(k, await createImageBitmap(await r.blob())) }))
  while (have.size > ROOM) { const k = have.keys().next().value; have.get(k).close(); have.delete(k) } want.clear()
}
export const outline = await (await fetch('/src/outline.json')).json(), spots = await (await fetch('/src/spots.json')).json()
