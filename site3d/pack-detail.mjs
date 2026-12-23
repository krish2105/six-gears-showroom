// node pack-detail.mjs     build/detail.npz -> ../reel/page/models/{cabin,bay}.glb (computers) and *-lite.glb (phones). Points carry their soft light as a colour (square root of it)
import { createRequire } from 'node:module'; import { readFileSync, mkdirSync, statSync, writeFileSync } from 'node:fs'; import { npz, meshopt, save } from './lib.mjs'
const need = createRequire(import.meta.url), { Document } = need('@gltf-transform/core'); const { MeshoptSimplifier } = await meshopt()
const SRC = process.argv[2] ?? 'detail', J = JSON.parse(readFileSync(`build/${SRC}.json`)), Z = npz(readFileSync(`build/${SRC}.npz`)), out = '../reel/page/models'; mkdirSync(out, { recursive: true })
const UV = /Seat_|Screen_|Speaker_Mesh/, SHINY = /Piano|Chrome|Satin_Silver|Decor|Screen|Mirror|Paint/, HIDDEN = /Carpet|Felt|Seat_Metal|Vent_Dark|Rubber_Mat|Engine|Alloy|Liner|Headliner/
async function make(file, name, err, bend, glow) {
  const doc = new Document(), buf = doc.createBuffer(), scene = doc.createScene(name), mats = {}; let before = 0, after = 0
  for (const key of J.meshes) {
    const [f, part, mat] = key.split('|'); if (f !== file) continue
    const A = Z[key + '|V'], n = A.length / 11; let I = Z[key + '|I']; before += I.length / 3
    if (!/Screen|Paint/.test(mat)) { const k = []; for (let i = 0; i < I.length; i += 3) { let m = 0; for (let j = 0; j < 3; j++) { const o = I[i + j] * 11 + 6; m = Math.max(m, A[o], A[o + 1], A[o + 2]) } if (m > .0012) k.push(I[i], I[i + 1], I[i + 2]) } I = Uint32Array.from(k) } // places no light ever reaches are never seen
    if (!I.length) continue
    const uv = UV.test(mat), P = new Float32Array(n * 3), S = new Float32Array(n * 6); for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) { P[i * 3 + k] = A[i * 11 + k]; S[i * 6 + k] = A[i * 11 + 3 + k]; S[i * 6 + 3 + k] = Math.sqrt(Math.max(0, A[i * 11 + 6 + k])) } }
    const b = SHINY.test(mat) ? bend * 4 : HIDDEN.test(mat) ? bend * .5 : bend, e = SHINY.test(mat) ? err * .7 : HIDDEN.test(mat) ? err * 1.8 : err, L = glow
    const [K] = MeshoptSimplifier.simplifyWithAttributes(I, P, 3, S, 6, [b, b, b, L, L, L], null, 0, e / MeshoptSimplifier.getScale(P, 3), [])
    after += K.length / 3; if (!K.length) continue
    const used = new Int32Array(n).fill(-1); let c = 0; for (const i of K) if (used[i] < 0) used[i] = c++
    const p2 = new Float32Array(c * 3), n2 = new Float32Array(c * 3), l2 = new Uint8Array(c * 4), u2 = new Float32Array(c * 2)
    for (let i = 0; i < n; i++) if (used[i] >= 0) { const q = used[i], o = i * 11; p2.set([A[o], A[o + 2], -A[o + 1]], q * 3); n2.set([A[o + 3], A[o + 5], -A[o + 4]], q * 3); l2.set([6, 7, 8].map((k) => Math.min(255, Math.round(Math.sqrt(Math.max(0, A[o + k])) * 200))).concat(255), q * 4); u2.set(/Screen/.test(mat) ? [A[o + 9], A[o + 10]] : [A[o + 9] * .5 + .5, A[o + 10] * .5 + .5], q * 2) }
    const acc = (t, a, nrm = false) => doc.createAccessor().setType(t).setArray(a).setNormalized(nrm).setBuffer(buf), prim = doc.createPrimitive().setMaterial(mats[mat] ??= doc.createMaterial(mat)).setIndices(acc('SCALAR', Uint32Array.from(K, (i) => used[i]))).setAttribute('POSITION', acc('VEC3', p2)).setAttribute('NORMAL', acc('VEC3', n2)).setAttribute('COLOR_0', acc('VEC4', l2, true)); if (uv) prim.setAttribute('TEXCOORD_0', acc('VEC2', u2))
    scene.addChild(doc.createNode(`${part}|${mat}`).setMesh(doc.createMesh(`${part}|${mat}`).addPrimitive(prim)))
  }
  await save(doc, `${out}/${name}.glb`, 10); console.log(name.padEnd(12), Math.round(before), '->', Math.round(after), 'triangles', (statSync(`${out}/${name}.glb`).size / 1e6).toFixed(2), 'MB')
}
await Promise.all([make('cabin', 'cabin', .0003, .022, .010), make('cabin', 'cabin-lite', .0011, .012, .008), make('bay', 'bay', .0004, .024, .008), make('bay', 'bay-lite', .0014, .014, .006)])
writeFileSync(`${out}/detail.json`, JSON.stringify({ materials: J.materials, pivots: J.pivots }))
