// node pack.mjs     build/car.npz -> ../reel/page/models/car.glb (computers) and car-lite.glb (phones): fewer triangles where neither shape nor reflection changes, then compressed
import { createRequire } from 'node:module'; import { readFileSync, mkdirSync, statSync, writeFileSync } from 'node:fs'; import { npz, meshopt, save } from './lib.mjs'
const need = createRequire(import.meta.url), { Document } = need('@gltf-transform/core'), { MeshoptSimplifier } = await meshopt()
const J = JSON.parse(readFileSync('build/car.json')), out = '../reel/page/models'; mkdirSync(out, { recursive: true })
const Z = npz(readFileSync('build/car.npz')), glossy = /Paint|Glass|Chrome|Black|Clear|Bright|Machined|Tail|Light|Lens|_Lamp/, INNER = /Seat|Dashboard|Roof_Lining|Liner|Inner_Black|Cast|Disc|Bolt|Gap|Satin/
const AO = readFileSync('build/car-ao.bin'), WHERE = JSON.parse(readFileSync('build/car-ao.json'))   // from ao.mjs
const SHARP = /Paint|Chrome|Light_Guide|Bright_Bar|Reflector|Lens|Window_Trim|Machined|Piano_Black|Gloss_Black|Side_Glass|Turn_Lamp|Back_Lamp/ // seen up close and shiny: keep nearly all of it
async function make(name, ratio, err, bend, sharp = 0, age = /^(?!New)/) { // pieces called New… belong to the December 2026 car and travel in a file of their own
  const doc = new Document(), buf = doc.createBuffer(), scene = doc.createScene('car'), mats = {}; let before = 0, after = 0
  for (const key of J.meshes.filter((k) => age.test(k))) {
    const [part, mat] = key.split('|'), A = Z[key + '|V'], I = Z[key + '|I'], n = A.length / 6, P = new Float32Array(n * 3), N = new Float32Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) { P[i * 3 + k] = A[i * 6 + k]; N[i * 3 + k] = A[i * 6 + 3 + k] }
    const g = glossy.test(mat), paint = mat === 'Paint' || /Windscreen|Window_Glass/.test(mat), r = INNER.test(mat) ? ratio * .45 : sharp > .5 && mat === 'Chrome' ? 1 : sharp && SHARP.test(mat) ? sharp : paint ? Math.min(1, ratio * 1.5) : ratio, b = sharp && /Paint|Chrome/.test(mat) ? .06 : paint ? bend : g ? bend * .6 : bend * .2, er = INNER.test(mat) ? err * 4 : sharp && SHARP.test(mat) ? err * .3 : err
    const [J2] = MeshoptSimplifier.simplifyWithAttributes(I, P, 3, N, 3, [b, b, b], null, 3 * Math.floor(I.length * r / 3), er / MeshoptSimplifier.getScale(P, 3), ['Permissive'].filter(() => false)); before += I.length / 3; after += J2.length / 3
    const used = new Int32Array(n).fill(-1); let c = 0; for (const i of J2) if (used[i] < 0) used[i] = c++; const p2 = new Float32Array(c * 3), n2 = new Float32Array(c * 3), w = WHERE[key], c2 = w && new Uint8Array(c * 4); if (w && w[1] !== n) throw new Error('run ao.mjs again: ' + key); for (let i = 0; i < n; i++) if (used[i] >= 0) { for (let k = 0; k < 3; k++) { // Blender is z up, the web is y up
        const s = [0, 2, 1][k], f = k === 2 ? -1 : 1; p2[used[i] * 3 + k] = f * P[i * 3 + s]; n2[used[i] * 3 + k] = f * N[i * 3 + s] } if (c2) c2.set(AO.subarray((w[0] + i) * 4, (w[0] + i) * 4 + 4), used[i] * 4) }
    const m = mats[mat] ??= doc.createMaterial(mat), prim = doc.createPrimitive().setMaterial(m).setIndices(doc.createAccessor().setType('SCALAR').setArray(Uint32Array.from(J2, (i) => used[i])).setBuffer(buf)).setAttribute('POSITION', doc.createAccessor().setType('VEC3').setArray(p2).setBuffer(buf)).setAttribute('NORMAL', doc.createAccessor().setType('VEC3').setArray(n2).setBuffer(buf)); if (c2) prim.setAttribute('COLOR_0', doc.createAccessor().setType('VEC4').setArray(c2).setNormalized(true).setBuffer(buf)); scene.addChild(doc.createNode(key.replace(/^New/, '')).setMesh(doc.createMesh(key.replace(/^New/, '')).addPrimitive(prim)))
  }
  await save(doc, `${out}/${name}.glb`); console.log(name, Math.round(before), '->', Math.round(after), 'triangles', (statSync(`${out}/${name}.glb`).size / 1e6).toFixed(2), 'MB')
}
if (process.argv[2] === 'raw') { await make('car-raw', 1, 0, .02); process.exit() }
// phones: 'bend' 1 keeps the rolled panel edges clean; the number of triangles alone decides where it stops
await Promise.all([make('car', .36, .0004, .02, .84), make('car-lite', .13, .05, 1, .24), make('face', .36, .0004, .02, .84, /^New/), make('face-lite', .13, .05, 1, .30, /^New/)]); writeFileSync(`${out}/car.json`, JSON.stringify({ materials: J.materials, pivots: J.pivots, parts: J.parts }))
