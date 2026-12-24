// node pack-detail.mjs     build/detail.npz -> ../reel/page/models/{cabin,bay}.glb (computers) and *-lite.glb (phones). Points carry their soft light as a colour (square root of it)
import { createRequire } from 'node:module'; import { readFileSync, mkdirSync, statSync, writeFileSync } from 'node:fs'; import { npz, meshopt, save } from './lib.mjs'
const need = createRequire(import.meta.url), { Document } = need('@gltf-transform/core'); const { MeshoptSimplifier } = await meshopt()
const SRC = process.argv[2] ?? 'detail', J = JSON.parse(readFileSync(`build/${SRC}.json`)), Z = npz(readFileSync(`build/${SRC}.npz`)), out = '../reel/page/models'; mkdirSync(out, { recursive: true })
const UV = /Seat_|Screen_|Speaker_Mesh/, SHINY = /Piano|Chrome|Satin_Silver|Decor|Screen|Mirror|Paint/, HIDDEN = /Carpet|Felt|Seat_Metal|Vent_Dark|Rubber_Mat|Engine|Alloy|Liner|Headliner/
// the measured light still carries a little noise: every point takes the average of its neighbours that face the same way, some rounds over
const calm = (A, I, rounds, far = .006, keep = .93, turns = 4, round = false) => { const n = A.length / 11, id = new Int32Array(n), M = new Map(); let c = 0; for (let i = 0; i < n; i++) { const o = i * 11, k = `${Math.round(A[o] * 5e3)},${Math.round(A[o + 1] * 5e3)},${Math.round(A[o + 2] * 5e3)},${round ? '' : [3, 4, 5].map((q) => Math.round(A[o + q] * 3))}`; let j = M.get(k); if (j === undefined) M.set(k, j = c++); id[i] = j }
  const L = new Float32Array(c * 3), N = new Float32Array(c * 3), P = new Float32Array(c * 3), q = new Uint16Array(c); for (let i = 0; i < n; i++) { const j = id[i], o = i * 11; q[j]++; for (let k = 0; k < 3; k++) { L[j * 3 + k] += Math.sqrt(Math.max(0, A[o + 6 + k])); N[j * 3 + k] += A[o + 3 + k]; P[j * 3 + k] = A[o + k] } } for (let j = 0; j < c; j++) { const l = Math.hypot(N[j * 3], N[j * 3 + 1], N[j * 3 + 2]) || 1; for (let k = 0; k < 3; k++) { L[j * 3 + k] /= q[j]; N[j * 3 + k] /= l } }
  const E = []; for (let t = 0; t < I.length; t += 3) for (let e = 0; e < 3; e++) { const a = id[I[t + e]], b = id[I[t + (e + 1) % 3]]; if (a === b) continue; const d = N[a * 3] * N[b * 3] + N[a * 3 + 1] * N[b * 3 + 1] + N[a * 3 + 2] * N[b * 3 + 2]; if (round || d > .8) E.push(a, b, (round ? 1 : ((d - .8) * 5) ** 2) / (1 + (Math.hypot(P[a * 3] - P[b * 3], P[a * 3 + 1] - P[b * 3 + 1], P[a * 3 + 2] - P[b * 3 + 2]) / .02) ** 2)) }
  // points hidden under a trim line saw no light; seen from the side they would leave a ragged dark seam, so they borrow from the points next to them
  for (let g = 0; g < turns; g++) { const B = L.slice(); for (let t = 0; t < E.length; t += 3) { const a = E[t], b = E[t + 1]; if (Math.hypot(P[a * 3] - P[b * 3], P[a * 3 + 1] - P[b * 3 + 1], P[a * 3 + 2] - P[b * 3 + 2]) > far) continue; for (let k = 0; k < 3; k++) { L[a * 3 + k] = Math.max(L[a * 3 + k], B[b * 3 + k] * keep); L[b * 3 + k] = Math.max(L[b * 3 + k], B[a * 3 + k] * keep) } } }
  const e = Float32Array.from(E), S = new Float32Array(c * 3), W = new Float32Array(c); for (let g = 0; g < rounds; g++) { S.fill(0); W.fill(0); for (let t = 0; t < e.length; t += 3) { const a = e[t], b = e[t + 1], w = e[t + 2]; W[a] += w; W[b] += w; for (let k = 0; k < 3; k++) { S[a * 3 + k] += L[b * 3 + k] * w; S[b * 3 + k] += L[a * 3 + k] * w } } for (let j = 0; j < c; j++) if (W[j] > 0) for (let k = 0; k < 3; k++) L[j * 3 + k] = L[j * 3 + k] * .4 + S[j * 3 + k] / W[j] * .6 }
  for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) A[i * 11 + 6 + k] = L[id[i] * 3 + k] ** 2 }
for (const key of J.meshes) if (!/Screen/.test(key)) { const flat = /Piano|Decor/.test(key); calm(Z[key + '|V'], Z[key + '|I'], flat ? 48 : 24, flat ? .05 : .006, flat ? .97 : .93, flat ? 7 : 4, /Silver/.test(key)) } // a thin bright line takes one light all the way round
async function make(file, name, err, bend, glow) {
  const doc = new Document(), buf = doc.createBuffer(), scene = doc.createScene(name), mats = {}; let before = 0, after = 0
  for (const key of J.meshes) {
    const [f, part, mat] = key.split('|'); if (f !== file) continue
    const A = Z[key + '|V'], n = A.length / 11; let I = Z[key + '|I']; before += I.length / 3
    if (!/Screen|Paint|Soft_Cream/.test(mat)) { const k = []; for (let i = 0; i < I.length; i += 3) { let m = 0; for (let j = 0; j < 3; j++) { const o = I[i + j] * 11 + 6; m = Math.max(m, A[o], A[o + 1], A[o + 2]) } if (m > .0012) k.push(I[i], I[i + 1], I[i + 2]) } I = Uint32Array.from(k) } // places no light ever reaches are never seen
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
await Promise.all([make('cabin', 'cabin', .00022, .10, .03), make('cabin', 'cabin-lite', .0009, .03, .012), make('bay', 'bay', .0004, .024, .008), make('bay', 'bay-lite', .0014, .014, .006)])
writeFileSync(`${out}/detail.json`, JSON.stringify({ materials: J.materials, pivots: J.pivots }))
