// What makes metal look like metal: a clear lacquer that shows the surroundings as sharply as a mirror, metal flakes underneath, and tyres that are rubber.
import { AddEquation, CustomBlending, Matrix4, OneFactor, OneMinusSrcAlphaFactor, Vector2, Vector3, Vector4 } from 'three'
export const SKIN = { uSharp: { value: null }, uSharpOn: { value: 0 }, uSharpAt: { value: new Vector4(0, 1, 1.6, 2048) }, uFloorR: { value: 30 }, uBodyInv: { value: new Matrix4() }, uFlake: { value: 1 }, uSignal: { value: new Vector3() }, uLid: { value: 1e4 } } // uSharpAt: turn, brightness, height the picture was taken from, its width in dots
export const SHARP = /* glsl */`
uniform sampler2D uSharp; uniform float uSharpOn, uFloorR, uLid;
// a low sun behind thin cloud is hundreds of times brighter than the paint: above uLid light is squeezed the way film does, so a blue car stays blue on its sunny side
vec3 lid(vec3 c) { float l = max(c.r, max(c.g, c.b)); return l > uLid ? c * (uLid + (l - uLid) / (1. + (l - uLid) / uLid)) / l : c; } uniform vec4 uSharpAt;
vec4 dots(vec2 uv, float lod) { vec2 n = vec2(uSharpAt.w, uSharpAt.w * .5), p = uv * n - .5, i = floor(p), f = p - i, g = 1. - f, w0 = g * g * g / 6., w1 = (4. - 6. * f * f + 3. * f * f * f) / 6., w3 = f * f * f / 6., a = w0 + w1, b = 1. - a, h0 = (i + w1 / a - .5) / n, h1 = (i + 1.5 + w3 / b) / n;
 return mix(mix(textureLod(uSharp, h1, lod), textureLod(uSharp, vec2(h0.x, h1.y), lod), a.x), mix(textureLod(uSharp, vec2(h1.x, h0.y), lod), textureLod(uSharp, h0, lod), a.x), a.y); }
vec3 pictureAt(vec3 d, float lod) { bool big = lod < -.5; float c = cos(uSharpAt.x), s = sin(uSharpAt.x); d = vec3(d.x * c - d.z * s, d.y, d.x * s + d.z * c); vec2 uv = vec2(atan(d.z, d.x) * .15915494 + .5, asin(clamp(d.y, -1., 1.)) * .31830989 + .5); vec3 t = (big ? dots(uv, 0.) : textureLod(uSharp, uv, max(lod, 0.))).rgb; if (uSharpOn < 1.5) { t = min(pow(t, vec3(2.2)), vec3(.982)); t = t / (1. - t); } else t = min(t, vec3(90.)); return t * uSharpAt.y; }
`
const HEAD = SHARP + /* glsl */`
uniform mat4 uBodyInv;
// the mirror picture in the lacquer. Rays that go down meet the ground under them, darker close to the car: it stands in its own shadow
vec3 mirrorAt(vec3 P, vec3 R, float blur) { float fine = max(length(dFdx(R)), length(dFdy(R))) * uSharpAt.w * .159, lod = clamp(log2(max(fine * .9, 1e-3)), 0., 8.); lod = max(lod, blur); if (lod < .4) lod = -1.; float dark = 1.; if (R.y < 0.) { float t = min(-P.y / min(R.y, -.0001), uFloorR); vec3 Q = P + R * t; vec2 e = abs(Q.xz) - vec2(2.05, .72); float d = length(max(e, 0.)) + min(max(e.x, e.y), 0.); dark = mix(.05, 1., smoothstep(-.12, 1.0, d)); dark = mix(1., dark, smoothstep(uFloorR, uFloorR * .3, t)); R = normalize(Q - vec3(0., uSharpAt.z, 0.)); } vec3 seen = pictureAt(R, lod); return mix(vec3(dot(seen, vec3(.2126, .7152, .0722))), seen, .74) * dark; }
`
// A camera takes the blue out of open shade and the orange out of low sun; without that a white car looks like blue plastic. Sun that only grazes the lacquer is thrown off it
const SHOW = /* glsl */`
{ const vec3 K = vec3(.2126, .7152, .0722);
#if defined( RE_IndirectDiffuse )
irradiance = mix(vec3(dot(irradiance, K)), irradiance, .42);
#endif
#if NUM_DIR_LIGHTS == 1
{ float nl = clamp(dot(geometryNormal, directionalLights[0].direction), 0., 1.); reflectedLight.directDiffuse *= (1. - pow(1. - nl, 5.)) * smoothstep(.02, .20, nl); }
#endif
}
#if defined( USE_ENVMAP ) && defined( RE_IndirectSpecular )
radiance = mix(vec3(dot(radiance, vec3(.2126, .7152, .0722))), radiance, .60);
if (uSharpOn > 0.) { vec3 Vs = normalize(cameraPosition - vWorld); float cut = smoothstep(.16, .05, material.roughness); if (cut > 0.) { vec3 Ns = normalize((vec4(geometryNormal, 0.) * viewMatrix).xyz); radiance = mix(radiance, mirrorAt(vWorld, reflect(-Vs, Ns), max(0., material.roughness - .053) * 26.) * envMapIntensity, cut); }
#ifdef USE_CLEARCOAT
  if (material.clearcoatRoughness < .08) { vec3 Cs = normalize((vec4(geometryClearcoatNormal, 0.) * viewMatrix).xyz); vec3 op = (uBodyInv * vec4(vWorld, 1.)).xyz * 700.; float of = 1. - smoothstep(.35, 1.4, length(fwidth(op))); if (of > 0.) Cs = normalize(Cs + (sin(op.yzx + 1.7 * sin(op.zxy * .61)) + .6 * sin(op.zxy * 1.73 + 1.3 * sin(op.xyz * .83))) * .0011 * of); clearcoatRadiance = mirrorAt(vWorld, reflect(-Vs, Cs), 0.) * envMapIntensity; }
#endif
}
radiance = lid(radiance);
#ifdef USE_CLEARCOAT
clearcoatRadiance = lid(clearcoatRadiance);
#endif
#endif
`
const FLAKE_HEAD = /* glsl */`
uniform float uFlake;
vec3 rnd3(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx) * p.zyx); }
`
// two sizes of flake; as soon as one is smaller than a dot on the screen it melts into plain roughness, so nothing glitters while the car turns
const FLAKE_ROUGH = /* glsl */`#include <roughnessmap_fragment>
vec3 fp = (uBodyInv * vec4(vWorld, 1.)).xyz * 5200.; float fs = length(fwidth(fp)), fa = (1. - smoothstep(.45, 1.5, fs)) * uFlake, fb = (1. - smoothstep(.45, 1.5, fs * .38)) * uFlake; roughnessFactor = mix(roughnessFactor, mix(.36, .28, max(fa, fb)), metalness);`
const FLAKE_NORMAL = /* glsl */`#include <normal_fragment_maps>
{ float nv = clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.); vec3 ra = rnd3(floor(fp + 511.)), rb = rnd3(floor(fp * .38 + 911.)); float glint = 0.; if (metalness > .1) { normal = normalize(normal + (ra - .5) * fa * .16 * metalness + (rb - .5) * fb * .08 * metalness); glint = step(.985, rb.x) * fb * .30 + step(.96, ra.y) * fa * .30; }
  float face = pow(nv, 1.35); diffuseColor.rgb *= mix(1., mix(.34, 1.30, face) * (1. + glint), clamp(metalness * 1.25, 0., 1.)); if (!gl_FrontFacing) diffuseColor.rgb = vec3(.02); }`
// a tyre: ribs around the wall, a soft sheen, dust near the tread. at: middle of each wheel, seen from the side
const TYRE_HEAD = 'varying vec3 vOwn;\n', TYRE = /* glsl */`#include <normal_fragment_maps>
{ float r = length(vOwn.xy), px = fwidth(r), wall = smoothstep(.285, .298, r) - smoothstep(.306, .312, r), ring = sin(r * 2600.) * .5 + .5; float a = atan(vOwn.y, vOwn.x), rib = smoothstep(.2, .8, sin(a * 150.) * .5 + .5) * (1. - smoothstep(.2, 1., fwidth(a) * 100.)); float fine = 1. - smoothstep(.0006, .0022, px); diffuseColor.rgb *= mix(1., .72 + .5 * ring, fine * .55) * mix(1., .62 + .6 * rib, wall * .8); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.052, .049, .045), smoothstep(.300, .316, r) * .45); roughnessFactor = mix(.62, .82, smoothstep(.29, .316, r)); }`
// Glass: what is behind it gets darker, what it mirrors lies on top at full strength. Plain see-through materials fade the mirror picture too, and then a windscreen looks like foil
export const pane = (m) => Object.assign(m, { transparent: true, depthWrite: false, blending: CustomBlending, blendEquation: AddEquation, blendSrc: OneFactor, blendDst: OneMinusSrcAlphaFactor, blendSrcAlpha: OneFactor, blendDstAlpha: OneMinusSrcAlphaFactor })
const PANE = /* glsl */`#include <colorspace_fragment>
{ float tint = diffuseColor.a, top = max(gl_FragColor.r, max(gl_FragColor.g, gl_FragColor.b)); gl_FragColor.a = tint + (1. - tint) * min(1., top * .92); }`
// Behind the lamp cover: fine upright ribs in the silver fields, small prisms in the red ones, and a light guide that is hottest along its middle
const OPTIC_HEAD = '', OPTIC = (ribs) => /* glsl */`#include <normal_fragment_maps>
{ vec3 bp = (uBodyInv * vec4(vWorld, 1.)).xyz; float s = bp.x + abs(bp.z), w = ${ribs ? '.0046' : '.0030'}, f = 1. - smoothstep(.22, .7, fwidth(s) / w); vec3 up = normalize((viewMatrix * vec4(0., 1., 0., 0.)).xyz), side = normalize(cross(up, normal)); normal = normalize(normal + side * sin(s / w * 6.2832) * ${ribs ? '.62' : '.42'} * f${ribs ? '' : ' + up * sin(bp.y / w * 6.2832) * .42 * f'}); diffuseColor.rgb *= mix(.8, .55 + .5 * abs(sin(s / w * 3.1416)), f); }`
const GUIDE = /* glsl */`#include <emissivemap_fragment>
{ float face = clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.), hot = smoothstep(.2, 3., max(emissive.r, 0.)); totalEmissiveRadiance = emissive.r * mix(vec3(.50, .006, .001), mix(vec3(1., .045, .004), vec3(.72, .15, .006), hot), pow(face, 3.)); }`
// indicators and reversing lamps: the lens itself lights up, on the side that signals. uSignal: left, right, reversing
const SIGNAL = (turn) => /* glsl */`#include <emissivemap_fragment>
{ vec3 bq = (uBodyInv * vec4(vWorld, 1.)).xyz; float on = ${turn ? 'bq.z > 0. ? uSignal.y : uSignal.x' : 'uSignal.z'}, face = clamp(abs(dot(normal, normalize(vViewPosition))), 0., 1.); totalEmissiveRadiance = on * ${turn ? 'mix(vec3(1.1, .20, .0), vec3(1.9, .62, .0), pow(face, 4.))' : 'vec3(1.8, 1.85, 1.95) * (.4 + .6 * face)'}; }`
export const wear = (s, name) => { Object.assign(s.uniforms, SKIN); let f = s.fragmentShader.replace('#include <common>', '#include <common>\n' + HEAD + (name === 'Paint' ? FLAKE_HEAD : name === 'Tyre' ? TYRE_HEAD : /Red|Grey|_Lamp/.test(name) ? OPTIC_HEAD + (/_Lamp/.test(name) ? 'uniform vec3 uSignal;\n' : '') : '')).replace('#include <lights_fragment_maps>', '#include <lights_fragment_maps>\n' + SHOW)
  if (name === 'Pane') f = f.replace('#include <colorspace_fragment>', PANE); if (/Red|Grey|_Lamp/.test(name)) f = f.replace('#include <normal_fragment_maps>', OPTIC(!/Red/.test(name))); if (/_Lamp/.test(name)) f = f.replace('#include <emissivemap_fragment>', SIGNAL(/Turn/.test(name))); if (name === 'Bright_Bar') f = f.replace('#include <emissivemap_fragment>', GUIDE)
  if (name === 'Paint') f = f.replace('#include <roughnessmap_fragment>', FLAKE_ROUGH).replace('#include <normal_fragment_maps>', FLAKE_NORMAL); if (name === 'Tyre') { f = f.replace('#include <normal_fragment_maps>', TYRE); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vOwn;').replace('#include <project_vertex>', '#include <project_vertex>\nvOwn = (modelMatrix * vec4(transformed, 1.)).xyz - vec3(sign(modelMatrix[3].x) * 1.3255, .316, 0.);') } s.fragmentShader = f }
