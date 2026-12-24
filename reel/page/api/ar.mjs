// The driveway car in any colour. iPhones: /ar/old-6.usdz (factory colour 6) or /ar/new-2f7d5b.usdz (the visitor's own). Android: the same with .gltf.
// The finished car waits in _car/ with a marked paint; only the numbers of that paint change here. Made by site3d/ar_usd.py.
import { readFile } from 'node:fs/promises'; import { crc32 } from 'node:zlib'
const PAINTS = [[[.78, .785, .785], 0], [[.46, .465, .475], .85], [[.115, .118, .122], .8], [[.0045, .0045, .0055], .25], [[.235, .012, .03], .62], [[.01, .062, .135], .66], [[.04, .15, .44], .6], [[.3, .308, .306], .05]], MARK = [.12345678, .23456789, .34567891], METAL = .45678912
const cars = { old: { usdz: new URL('./_car/old.usdz', import.meta.url), gltf: new URL('./_car/old.gltf', import.meta.url) }, new: { usdz: new URL('./_car/new.usdz', import.meta.url), gltf: new URL('./_car/new.gltf', import.meta.url) } }
const floats = (...v) => { const b = Buffer.alloc(v.length * 4); v.forEach((x, i) => b.writeFloatLE(x, i * 4)); return b }, straight = (c) => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4
const paintOf = (p) => /^[1-8]$/.test(p) ? PAINTS[p - 1] : /^[0-9a-f]{6}$/.test(p) ? [[0, 2, 4].map((i) => straight(parseInt(p.slice(i, i + 2), 16) / 255)), .45] : null
const swap = (b, from, to) => { const at = b.indexOf(from); if (at < 0 || b.indexOf(from, at + 1) >= 0) throw new Error('marked paint not found once'); to.copy(b, at) }
const sums = (b) => { // the zip around the car keeps a check number for its content: work it out again
  for (let p = b.length - 22; p >= 0; p--) if (b.readUInt32LE(p) === 0x06054b50) { let c = b.readUInt32LE(p + 16); for (let n = b.readUInt16LE(p + 10); n--; c += 46 + b.readUInt16LE(c + 28) + b.readUInt16LE(c + 30) + b.readUInt16LE(c + 32)) { const h = b.readUInt32LE(c + 42), at = h + 30 + b.readUInt16LE(h + 26) + b.readUInt16LE(h + 28), s = crc32(b.subarray(at, at + b.readUInt32LE(c + 20))); b.writeUInt32LE(s, c + 16); b.writeUInt32LE(s, h + 14) } return b }
  throw new Error('not a zip') }
export async function make(face, paint, kind) {
  const p = paintOf(paint), f = cars[face]?.[kind]; if (!p || !f) return null; const [color, metal] = p, b = Buffer.from(await readFile(f))
  if (kind === 'usdz') { swap(b, floats(...MARK), floats(...color)); swap(b, floats(METAL), floats(metal * .6)); return { type: 'model/vnd.usdz+zip', body: sums(b) } }
  const j = JSON.parse(b), m = j.materials.find((x) => x.name === 'paint').pbrMetallicRoughness; m.baseColorFactor = [...color, 1]; m.metallicFactor = metal * .6; return { type: 'model/gltf+json', body: Buffer.from(JSON.stringify(j)) }
}
export default async function handler(q, r) {
  const u = new URL(q.url, 'http://x'), g = (k) => q.query?.[k] ?? u.searchParams.get(k) ?? '', a = await make(g('face'), g('paint'), g('kind')).catch((e) => { console.error(e); return undefined })
  if (!a) { r.statusCode = a === null ? 404 : 500; return r.end('No such car') } r.setHeader('content-type', a.type); r.setHeader('content-length', a.body.length); r.setHeader('access-control-allow-origin', '*'); r.setHeader('cache-control', 'public, max-age=86400, s-maxage=2592000'); r.end(q.method === 'HEAD' ? undefined : a.body)
}
