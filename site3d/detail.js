// The detailed cabin, engine bay, door edges and boot. Every point brings its own share of soft light, worked out in Blender;
// here it dims the surroundings' light, so corners are dark, seats glow under the windows, and no lamp has to cast a shadow.
import { BACK_HEAD, backBody } from './drive/glsl.js'; import { SHARP, SKIN } from './skin.js'
import { CanvasTexture, Color, DataTexture, DoubleSide, LinearSRGBColorSpace, LinearMipmapLinearFilter, LinearFilter, MeshPhysicalMaterial, MeshStandardMaterial, RepeatWrapping, RGBAFormat, SRGBColorSpace, Vector3, Vector4 } from 'three'
import { drawMain, drawCluster, drawClimate } from './screens.js'

const N = 256
function tile(kind) { // red and green: slope of the surface. blue: how deep. alpha: unused
  const h = new Float32Array(N * N), rnd = (() => { let s = kind === 'pebble' ? 7 : 19; return () => (s = (s * 16807) % 2147483647) / 2147483647 })()
  if (kind === 'pebble') { // leather: small cushions with creases between them
    const G = 22, P = Array.from({ length: G * G }, () => [rnd(), rnd()])
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
      const u = x / N * G, v = y / N * G, i = Math.floor(u), j = Math.floor(v); let a = 9, b = 9
      for (let dj = -1; dj < 2; dj++) for (let di = -1; di < 2; di++) { const p = P[((j + dj + G) % G) * G + (i + di + G) % G], d = Math.hypot(i + di + p[0] - u, j + dj + p[1] - v); if (d < a) { b = a; a = d } else if (d < b) b = d }
      h[y * N + x] = Math.min(1, (b - a) * 2.6) ** .6
    }
  } else { // cloth, carpet, cast metal: fine unevenness
    for (let o = 0, s = 2; o < 4; o++, s *= 2) { const G = N / s, P = Float32Array.from({ length: G * G }, rnd); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = Math.floor(x / s), j = Math.floor(y / s), f = x / s - i, g = y / s - j, q = (a, b) => P[((j + b) % G) * G + (i + a) % G]; h[y * N + x] += ((q(0, 0) * (1 - f) + q(1, 0) * f) * (1 - g) + (q(0, 1) * (1 - f) + q(1, 1) * f) * g) * [.34, .3, .22, .14][o] } }
  }
  const d = new Uint8Array(N * N * 4), at = (x, y) => h[((y + N) % N) * N + (x + N) % N], byte = (v) => Math.max(0, Math.min(255, Math.round(v)))
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) d.set([byte(127.5 + (at(x + 1, y) - at(x - 1, y)) * 190), byte(127.5 + (at(x, y + 1) - at(x, y - 1)) * 190), byte(at(x, y) * 255), 255], (y * N + x) * 4)
  return finish(new DataTexture(d, N, N, RGBAFormat))
}
function holes(r) { const c = document.createElement('canvas'); c.width = c.height = 64; const g = c.getContext('2d'); g.fillStyle = '#fff'; g.fillRect(0, 0, 64, 64); g.fillStyle = '#000'; for (const [x, y] of [[16, 16], [48, 48]]) { g.beginPath(); g.arc(x, y, r, 0, 7); g.fill() } return finish(new CanvasTexture(c)) }
const finish = (t) => { t.wrapS = t.wrapT = RepeatWrapping; t.minFilter = LinearMipmapLinearFilter; t.magFilter = LinearFilter; t.generateMipmaps = true; t.anisotropy = 8; t.needsUpdate = true; return t }

// material: [pattern, size of one tile in metres, strength, deepening of the creases]
const GRAIN = { Seat_Outer: ['pebble', .030, .46, .34], Seat_Centre: ['pebble', .030, .38, .22], Seat_Side: ['pebble', .030, .42, .26], Soft_Black: ['pebble', .021, .46, .34], Soft_Cream: ['pebble', .019, .34, .18], Dash_Grey: ['pebble', .020, .26, .1], Wheel_Leather: ['pebble', .024, .30, .25], Plastic_Black: ['pebble', .016, .16, .1], Plastic_Grey: ['pebble', .016, .16, .1], Engine_Black: ['fuzz', .05, .20, .1], Alloy_Cast: ['fuzz', .045, .42, .25], Carpet: ['fuzz', .030, .9, .7], Felt: ['fuzz', .040, .6, .5], Headliner: ['fuzz', .022, .55, .35], Rubber_Mat: ['fuzz', .02, .25, .2], Decor: ['fuzz', .012, .05, 0], Seal_Rubber: ['fuzz', .02, .12, .1], Belt: ['fuzz', .010, .3, .3] }
const GLOSSY = /Screen|Piano|Chrome|Satin|Paint|Mirror/

export function dress(J, PASS) {
  const U = { // shared by every part: one number changes the whole cabin
    uGain: { value: 1 }, uLift: { value: .8 }, uOpen: { value: 0 }, uUp: { value: new Vector3(0, 1, 0) }, uScreens: { value: 0 }, uLamp: { value: 0 }, uBoot: { value: 0 }, uSeal: { value: 0 }, uSweep: { value: new Vector4(0, 0, 0, 0) }, uSweepColor: { value: new Color(1, .72, .4) }, pebble: { value: null }, fuzz: { value: null }, perf: { value: null }, mesh: { value: null }
  }
  U.pebble.value = tile('pebble'); U.fuzz.value = tile('fuzz'); U.perf.value = holes(9); U.mesh.value = holes(14)
  const screen = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8; return { c, t, draw: (s) => { draw(c.getContext('2d'), w, h, s); t.needsUpdate = true } } }
  const screens = { Screen_Main: screen(1024, 612, drawMain), Screen_Cluster: screen(1280, 500, drawCluster), Screen_Climate: screen(640, 210, drawClimate) }, mats = {}
  function lit(m, name) {
    m.vertexColors = true; m.polygonOffset = true; m.polygonOffsetFactor = 1.5; m.polygonOffsetUnits = 6;                     // hidden parts stay behind the outer skin, even where they nearly touch
    const g = GRAIN[name], dots = name === 'Seat_Centre' ? ['perf', 2 / .0085, .52] : name === 'Speaker_Mesh' ? ['mesh', 2 / .0052, .75] : null, mirror = name === 'Cabin_Mirror'
    m.defines = { ...m.defines, ...(dots ? { USE_UV: '' } : {}) }; m.customProgramCacheKey = () => 'lit-' + (g ? g.join() : '') + (dots ? dots.join() : '') + mirror + /Rubber/.test(name) + (name === 'Paint')
    m.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, U); if (mirror) { Object.assign(s.uniforms, SKIN, { uBack: PASS.uBack, uBackM: PASS.uBackM, uBackOn: PASS.uBackOn, uStill: PASS.uStill, uOwn: PASS.uOwn }); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\n' + SHARP + BACK_HEAD).replace('#include <opaque_fragment>', backBody('vAt', true)) }
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vAt, vDir;').replace('#include <project_vertex>', '#include <project_vertex>\nvAt = (modelMatrix * vec4(transformed, 1.)).xyz; vDir = objectNormal;')
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vAt, vDir; uniform float uGain, uLift, uOpen, uScreens, uLamp, uBoot, uSeal; uniform vec3 uUp, uSweepColor; uniform vec4 uSweep; uniform sampler2D pebble, fuzz, perf, mesh; vec3 skin; float crease = 1.;')
        .replace('#include <color_fragment>', dots ? `{ float d = texture2D(${dots[0]}, vUv * ${dots[1].toFixed(3)}).r; diffuseColor.rgb *= mix(${(1 - dots[2]).toFixed(2)}, 1., d); }` : '')
        .replace('#include <metalnessmap_fragment>', name === 'Paint' ? '#include <metalnessmap_fragment>\ndiffuseColor.rgb = mix(diffuseColor.rgb, vec3(.012), uSeal); metalnessFactor *= 1. - uSeal; roughnessFactor = mix(roughnessFactor, .8, uSeal);' : '#include <metalnessmap_fragment>') // with the doors shut, painted edges lie behind black rubber
        .replace('#include <normal_fragment_maps>', g ? `{ vec3 o = normalize(vDir), a = abs(o); bool X = a.x > a.y && a.x > a.z, Y = !X && a.y > a.z; vec2 q = (X ? vAt.zy : Y ? vAt.xz : vAt.xy) * ${(1 / g[1]).toFixed(3)}; vec3 t = texture2D(${g[0]}, q).rgb; vec2 e = (t.rg - .5) * ${(g[2] * 2).toFixed(3)}; vec3 b = X ? vec3(0., e.y, e.x) : Y ? vec3(e.x, 0., e.y) : vec3(e, 0.); normal = normalize(normal - mat3(viewMatrix) * b); crease = mix(1., .35 + .65 * t.b, ${g[3].toFixed(2)}); }` : '')
        .replace('#include <aomap_fragment>', mirror ? '' : `#include <aomap_fragment>
{ vec3 L = vColor.rgb * 1.275; L *= L; ${/Rubber/.test(name) ? 'L = vec3(dot(L, vec3(.3333)));' : ''} L = pow(L, vec3(uLift)); L = mix(L, vec3(dot(L, vec3(.3333))) * vec3(1.06, 1., .92) + .012, .22) * crease * uGain * (1. + uOpen); // a cream cabin throws light back into its own corners
  vec3 grey = vec3(.2126, .7152, .0722), sky = getIBLIrradiance((viewMatrix * vec4(0., 1., 0., 0.)).xyz), amb = mix(irradiance, sky, .55); amb = mix(vec3(dot(amb, grey)), amb, .38); // half from where the part faces, half from the sky; colours mix on the way in
  reflectedLight.indirectDiffuse = amb * L * BRDF_Lambert(material.diffuseContribution);
  reflectedLight.indirectSpecular = mix(vec3(dot(reflectedLight.indirectSpecular, grey)), reflectedLight.indirectSpecular, .45);
  float o = clamp(pow(max(dot(L, vec3(.3333)), 0.), .62), 0., 1.); reflectedLight.indirectSpecular *= o;
#ifdef USE_CLEARCOAT
  clearcoatSpecularIndirect *= o;
#endif
  vec3 n = normalize((vec4(normal, 0.) * viewMatrix).xyz), glow = vec3(0.);
  if (uScreens > 0.) { vec3 a = vec3(.585, .905, 0.) - vAt, b = vec3(.62, .92, .354) - vAt; glow += uScreens * vec3(.50, .68, 1.) * (.020 * max(0., dot(n, normalize(a)) + .15) * smoothstep(.1, -.3, vAt.x - .585) / (dot(a, a) + .03) + .012 * max(0., dot(n, normalize(b)) + .15) * smoothstep(.1, -.3, vAt.x - .62) / (dot(b, b) + .03)); }
  if (uLamp > 0.) { vec3 a = vec3(.30, 1.37, 0.) - vAt; glow += uLamp * vec3(1., .80, .56) * .16 * max(0., dot(n, normalize(a)) + .12) / (dot(a, a) + .05); }
  if (uBoot > 0.) { vec3 a = vec3(-1.66, .92, .50) - vAt, b = vec3(-1.66, .92, -.50) - vAt; glow += uBoot * vec3(1., .88, .70) * step(vAt.x, -1.30) * (.10 * max(0., dot(n, normalize(a)) + .15) / (dot(a, a) + .05) + .05 * max(0., dot(n, normalize(b)) + .15) / (dot(b, b) + .05)); }
  if (uSweep.w > 0.) { float r = (vAt.x - uSweep.x) * uSweep.y; glow += uSweepColor * uSweep.w * exp(-r * r) * sqrt(L) * (.35 + .65 * max(0., dot(n, normalize(vec3(.35, .8, uSweep.z))))); } // a street lamp passing by
  reflectedLight.indirectDiffuse += glow * material.diffuseContribution * crease; reflectedLight.indirectSpecular += glow * .03 * (1. - roughnessFactor); }`)
    }; return m
  }
  const look = (name, paint) => mats[name] ??= (() => {
    const d = J.materials[name] ?? {}, lin = (c) => new Color().setRGB(...c, LinearSRGBColorSpace)
    if (name === 'Paint') { const m = paint.clone(); m.onBeforeCompile = () => {}; m.clearcoat = .35; m.clearcoatRoughness = .32; m.roughness = .55; return lit(m, name) }
    const deep = d.color && Math.max(...d.color) < .05 && d.metallic < .1 && !/Piano|Screen|Vent/.test(name) ? 1.7 : 1, m = new (d.coat > .05 ? MeshPhysicalMaterial : MeshStandardMaterial)({ color: d.color ? lin(d.color.map((v) => v * deep)) : '#222', metalness: d.metallic ?? 0, roughness: d.rough ?? .5, side: DoubleSide }); if (d.coat > .05) { m.clearcoat = d.coat; m.clearcoatRoughness = .04 }
    if (screens[name]) { m.color.set('#020203'); m.roughness = .22; m.clearcoat = .6; m.emissive = new Color('#ffffff'); m.emissiveMap = screens[name].t; m.emissiveIntensity = 1.05 } else if (name === 'Roof_Lens') { m.emissive = lin([1, .82, .6]); m.emissiveIntensity = 0 } else if (name === 'Switch_Ink') { m.emissive = lin([.9, .93, 1]); m.emissiveIntensity = 0 } else if (name === 'Cabin_Mirror') m.envMapIntensity = .8
    return lit(m, name)
  })()
  const was = {}, dressed = (on) => { // cabin of the December 2026 car: grey piping and stitching
    for (const [k, c] of [['Piping', [.30, .30, .31]], ['Stitch', [.30, .30, .31]]]) { const m = look(k); was[k] ??= m.color.clone(); if (on) m.color.setRGB(...c, LinearSRGBColorSpace); else m.color.copy(was[k]) } }
  return { U, look, mats, screens, dressed, glossy: (n) => GLOSSY.test(n) }
}
