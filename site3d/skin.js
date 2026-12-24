// What makes metal look like metal: a clear lacquer that shows the surroundings as sharply as a mirror, metal flakes underneath, and tyres that are rubber.
import { Matrix4, Vector2, Vector4 } from 'three'
export const SKIN = { uSharp: { value: null }, uSharpOn: { value: 0 }, uSharpAt: { value: new Vector4(0, 1, 1.6, 2048) }, uFloorR: { value: 30 }, uBodyInv: { value: new Matrix4() }, uFlake: { value: 1 } } // uSharpAt: turn, brightness, height the picture was taken from, its width in dots
export const SHARP = /* glsl */`
uniform sampler2D uSharp; uniform float uSharpOn, uFloorR; uniform vec4 uSharpAt;
vec3 pictureAt(vec3 d, float lod) { float c = cos(uSharpAt.x), s = sin(uSharpAt.x); d = vec3(d.x * c - d.z * s, d.y, d.x * s + d.z * c); vec2 uv = vec2(atan(d.z, d.x) * .15915494 + .5, asin(clamp(d.y, -1., 1.)) * .31830989 + .5); vec3 t = textureLod(uSharp, uv, lod).rgb; if (uSharpOn < 1.5) { t = min(pow(t, vec3(2.2)), vec3(.982)); t = t / (1. - t); } else t = min(t, vec3(90.)); return t * uSharpAt.y; }
`
const HEAD = SHARP + /* glsl */`
// the mirror picture in the lacquer. Rays that go down meet the ground under them, darker close to the car: it stands in its own shadow
vec3 mirrorAt(vec3 P, vec3 R, float blur) { float fine = max(length(dFdx(R)), length(dFdy(R))) * uSharpAt.w * .159, lod = clamp(log2(max(fine * .9, 1e-3)), 0., 8.); lod = max(lod, blur); float dark = 1.; if (R.y < 0.) { float t = min(-P.y / min(R.y, -.0001), uFloorR); vec3 Q = P + R * t; vec2 e = abs(Q.xz) - vec2(2.05, .72); float d = length(max(e, 0.)) + min(max(e.x, e.y), 0.); dark = mix(.05, 1., smoothstep(-.12, 1.0, d)); dark = mix(1., dark, smoothstep(uFloorR, uFloorR * .3, t)); R = normalize(Q - vec3(0., uSharpAt.z, 0.)); } return pictureAt(R, lod) * dark; }
`
const SHOW = /* glsl */`
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
if (uSharpOn > 0.) { vec3 Vs = normalize(cameraPosition - vWorld); float cut = smoothstep(.16, .05, material.roughness); if (cut > 0.) { vec3 Ns = normalize((vec4(geometryNormal, 0.) * viewMatrix).xyz); radiance = mix(radiance, mirrorAt(vWorld, reflect(-Vs, Ns), material.roughness * 26.) * envMapIntensity, cut); }
#ifdef USE_CLEARCOAT
  if (material.clearcoatRoughness < .08) { vec3 Cs = normalize((vec4(geometryClearcoatNormal, 0.) * viewMatrix).xyz); clearcoatRadiance = mirrorAt(vWorld, reflect(-Vs, Cs), 0.) * envMapIntensity; }
#endif
}
#endif
`
const FLAKE_HEAD = /* glsl */`
uniform mat4 uBodyInv; uniform float uFlake;
vec3 rnd3(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx) * p.zyx); }
`
// two sizes of flake; as soon as one is smaller than a dot on the screen it melts into plain roughness, so nothing glitters while the car turns
const FLAKE_ROUGH = /* glsl */`#include <roughnessmap_fragment>
vec3 fp = (uBodyInv * vec4(vWorld, 1.)).xyz * 900.; float fs = length(fwidth(fp)), fa = (1. - smoothstep(.45, 1.5, fs)) * uFlake, fb = (1. - smoothstep(.45, 1.5, fs * .38)) * uFlake; roughnessFactor = mix(roughnessFactor, mix(.40, .24, max(fa, fb)), metalness);`
const FLAKE_NORMAL = /* glsl */`#include <normal_fragment_maps>
{ float nv = clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.); vec3 ra = rnd3(floor(fp + 511.)), rb = rnd3(floor(fp * .38 + 911.)); float glint = 0.; if (metalness > .1) { normal = normalize(normal + (ra - .5) * fa * .24 * metalness + (rb - .5) * fb * .15 * metalness); glint = step(.972, rb.x) * fb * .55 + step(.95, ra.y) * fa * .35; }
  float face = pow(nv, 1.35); diffuseColor.rgb *= mix(1., mix(.34, 1.30, face) * (1. + glint), clamp(metalness * 1.25, 0., 1.)); }`
// a tyre: ribs around the wall, a soft sheen, dust near the tread. at: middle of each wheel, seen from the side
const TYRE_HEAD = 'uniform mat4 uBodyInv; varying vec3 vOwn;\n', TYRE = /* glsl */`#include <normal_fragment_maps>
{ float r = length(vOwn.xy), px = fwidth(r), wall = smoothstep(.285, .298, r) - smoothstep(.306, .312, r), ring = sin(r * 2600.) * .5 + .5; float a = atan(vOwn.y, vOwn.x), rib = smoothstep(.2, .8, sin(a * 150.) * .5 + .5) * (1. - smoothstep(.2, 1., fwidth(a) * 100.)); float fine = 1. - smoothstep(.0006, .0022, px); diffuseColor.rgb *= mix(1., .72 + .5 * ring, fine * .55) * mix(1., .62 + .6 * rib, wall * .8); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.052, .049, .045), smoothstep(.300, .316, r) * .45); roughnessFactor = mix(.62, .82, smoothstep(.29, .316, r)); }`
export const wear = (s, name) => { Object.assign(s.uniforms, SKIN); let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + HEAD + (name === 'Paint' ? FLAKE_HEAD : name === 'Tyre' ? TYRE_HEAD : '')).replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n' + SHOW)
  if (name === 'Paint') f = f.replace('#include <roughnessmap_fragment>', FLAKE_ROUGH).replace('#include <normal_fragment_maps>', FLAKE_NORMAL); if (name === 'Tyre') { f = f.replace('#include <normal_fragment_maps>', TYRE); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOwn;').replace('#include <project_vertex>', '#include <project_vertex>\nvOwn = (modelMatrix * vec4(transformed, 1.)).xyz - vec3(sign(modelMatrix[3].x) * 1.3255, .316, 0.);') } s.fragmentShader = f }
